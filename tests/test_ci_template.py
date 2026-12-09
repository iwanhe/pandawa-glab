#!/usr/bin/env python3
"""Uji perilaku script di skills/pandawa-glab/assets/gitlab-ci-pandawa.yml.

Menjalankan before_script + script setiap job di bash, di dalam repo git sementara,
dengan variable CI tiruan dan perintah `sql` palsu (mencatat input, tidak ke DB).

Jalankan: python3 tests/test_ci_template.py
"""
import os
import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "skills/pandawa-glab/assets/gitlab-ci-pandawa.yml"
ZERO = "0" * 40


def load_jobs():
    doc = yaml.safe_load(TEMPLATE.read_text())

    def resolve(name):
        job = dict(doc[name])
        parent = job.pop("extends", None)
        if parent:
            base = resolve(parent)
            base.update(job)
            job = base
        return job

    return doc, resolve


def git(cwd, *args):
    subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True)
    head = subprocess.run(["git", "rev-parse", "--verify", "-q", "HEAD"], cwd=cwd,
                          capture_output=True, text=True)
    return head.stdout.strip()


class CiTemplateTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc, resolve = load_jobs()
        cls.resolve = staticmethod(resolve)

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self.tmp.name) / "repo"
        self.repo.mkdir()
        self.bin = Path(self.tmp.name) / "bin"
        self.bin.mkdir()
        self.sql_log = Path(self.tmp.name) / "sql_calls.log"
        fake_sql = self.bin / "sql"
        fake_sql.write_text(textwrap.dedent(f"""\
            #!/usr/bin/env bash
            echo "CWD=$PWD ARGS=$*" >> "{self.sql_log}"
            cat >> "{self.sql_log}"
            if grep -q FAIL install.sql 2>/dev/null; then echo "ORA-00942: table or view does not exist"; exit 1; fi
            echo "patch ok"
            """))
        fake_sql.chmod(0o755)
        git(self.repo, "init", "-q", "-b", "main")
        git(self.repo, "config", "user.email", "t@example.com")
        git(self.repo, "config", "user.name", "t")
        (self.repo / "README.md").write_text("x\n")
        git(self.repo, "add", ".")
        self.base = git(self.repo, "commit", "-q", "-m", "init")

    def tearDown(self):
        self.tmp.cleanup()

    def add_patch(self, name, sql="select 1 from dual;\n", extra=None):
        d = self.repo / "patches" / name
        d.mkdir(parents=True)
        if sql is not None:
            (d / "install.sql").write_text(sql)
        for fname, content in (extra or {}).items():
            (d / fname).write_text(content)
        git(self.repo, "add", ".")
        return git(self.repo, "commit", "-q", "-m", f"add {name}")

    def run_job(self, name, env):
        job = self.resolve(name)
        lines = list(job.get("before_script", [])) + list(job["script"])
        script = "\n".join(lines)
        full_env = {
            "PATH": f"{self.bin}:{os.environ['PATH']}",
            "HOME": os.environ.get("HOME", "/tmp"),
            "CI_PROJECT_DIR": str(self.repo),
        }
        full_env.update({k: str(v) for k, v in self.doc["variables"].items()})
        full_env.update(env)
        return subprocess.run(["bash", "-c", script], cwd=self.repo, env=full_env,
                              capture_output=True, text=True)

    # --- check_branch_flow ---------------------------------------------------
    def mr_env(self, src, tgt, title):
        return {"CI_MERGE_REQUEST_SOURCE_BRANCH_NAME": src,
                "CI_MERGE_REQUEST_TARGET_BRANCH_NAME": tgt,
                "CI_MERGE_REQUEST_TITLE": title}

    def test_branch_flow_accepts_feature_branch(self):
        r = self.run_job("check_branch_flow", self.mr_env("feat/TASK-12/vendor", "uat", "TASK-12: vendor form"))
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_branch_flow_rejects_env_to_env(self):
        r = self.run_job("check_branch_flow", self.mr_env("dev", "uat", "TASK-12: promote"))
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("branch lingkungan", r.stdout)

    def test_branch_flow_rejects_bad_branch_name(self):
        r = self.run_job("check_branch_flow", self.mr_env("fitur-baru", "dev", "TASK-12: x"))
        self.assertNotEqual(r.returncode, 0)

    def test_branch_flow_rejects_title_without_task_id(self):
        r = self.run_job("check_branch_flow", self.mr_env("feat/TASK-12/x", "dev", "perbaikan form"))
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("ID task", r.stdout)

    def test_branch_flow_release_only_to_main(self):
        r = self.run_job("check_branch_flow", self.mr_env("release/2.3.0", "uat", "REL-230: rilis"))
        self.assertNotEqual(r.returncode, 0)

    # --- validate_patches ----------------------------------------------------
    def test_validate_passes_good_patch(self):
        head = self.add_patch("2026-12-09_1_TASK-12")
        r = self.run_job("validate_patches", {"CI_COMMIT_SHA": head, "CI_COMMIT_BEFORE_SHA": self.base})
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("patches/2026-12-09_1_TASK-12", r.stdout)

    def test_validate_no_patch_changes(self):
        (self.repo / "README.md").write_text("y\n")
        git(self.repo, "add", ".")
        head = git(self.repo, "commit", "-q", "-m", "docs")
        r = self.run_job("validate_patches", {"CI_COMMIT_SHA": head, "CI_COMMIT_BEFORE_SHA": self.base})
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("Tidak ada folder patch", r.stdout)

    def test_validate_rejects_missing_install_and_bad_name(self):
        head = self.add_patch("patch-baru", sql=None, extra={"x.sql": "select 1 from dual;\n"})
        r = self.run_job("validate_patches", {"CI_COMMIT_SHA": head, "CI_COMMIT_BEFORE_SHA": self.base})
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("install.sql tidak ada", r.stdout)
        self.assertIn("nama folder", r.stdout)

    def test_validate_rejects_hardcoded_credentials(self):
        head = self.add_patch("2026-12-09_2_TASK-13", sql="connect apps/secret123@ebsdb\n@x.sql\n")
        r = self.run_job("validate_patches", {"CI_COMMIT_SHA": head, "CI_COMMIT_BEFORE_SHA": self.base})
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("kredensial", r.stdout)

    def test_validate_mr_uses_diff_base(self):
        head = self.add_patch("2026-12-09_3_TASK-14")
        r = self.run_job("validate_patches", {"CI_COMMIT_SHA": head, "CI_MERGE_REQUEST_DIFF_BASE_SHA": self.base})
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("2026-12-09_3_TASK-14", r.stdout)

    # --- deploy --------------------------------------------------------------
    def deploy_env(self, head, before):
        return {"CI_COMMIT_SHA": head, "CI_COMMIT_BEFORE_SHA": before, "CI_ENVIRONMENT_NAME": "uat",
                "DB_USER": "apx_owner", "DB_PASSWORD": "p@ss w0rd", "DB_CONNECT": "uatdb:1521/UATPDB"}

    def test_deploy_runs_patches_in_order(self):
        self.add_patch("2026-12-09_10_TASK-20")
        head = self.add_patch("2026-12-09_2_TASK-19")
        r = self.run_job("deploy_uat", self.deploy_env(head, self.base))
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        calls = self.sql_log.read_text()
        self.assertLess(calls.index("2026-12-09_2_TASK-19"), calls.index("2026-12-09_10_TASK-20"),
                        "seq harus diurutkan numerik (2 sebelum 10)")
        self.assertIn('connect apx_owner/"p@ss w0rd"@uatdb:1521/UATPDB', calls)
        self.assertIn("@install.sql", calls)
        self.assertNotIn("p@ss w0rd", calls.split("ARGS=")[1].split("\n")[0], "password tidak boleh di argv")
        self.assertTrue((self.repo / "deploy-logs/2026-12-09_2_TASK-19_uat.log").exists())

    def test_deploy_stops_on_sql_error(self):
        self.add_patch("2026-12-09_1_TASK-30", sql="FAIL\n")
        head = self.add_patch("2026-12-09_2_TASK-31")
        r = self.run_job("deploy_uat", self.deploy_env(head, self.base))
        self.assertNotEqual(r.returncode, 0, "kegagalan SQL harus menggagalkan job")
        self.assertNotIn("2026-12-09_2_TASK-31", self.sql_log.read_text(), "patch berikutnya tidak boleh jalan")

    def test_deploy_requires_credentials(self):
        head = self.add_patch("2026-12-09_1_TASK-40")
        env = self.deploy_env(head, self.base)
        del env["DB_PASSWORD"]
        r = self.run_job("deploy_uat", env)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("DB_PASSWORD belum diatur", r.stderr)

    def test_deploy_patches_override(self):
        self.add_patch("2026-12-09_1_TASK-50")
        head = self.add_patch("2026-12-09_2_TASK-51")
        env = self.deploy_env(head, self.base)
        env["DEPLOY_PATCHES"] = "2026-12-09_1_TASK-50"
        r = self.run_job("deploy_uat", env)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        calls = self.sql_log.read_text()
        self.assertIn("TASK-50", calls)
        self.assertNotIn("TASK-51", calls)

    def test_deploy_zero_before_sha_uses_previous_commit(self):
        self.add_patch("2026-12-09_1_TASK-60")
        head = self.add_patch("2026-12-09_2_TASK-61")
        r = self.run_job("deploy_uat", self.deploy_env(head, ZERO))
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        calls = self.sql_log.read_text()
        self.assertIn("TASK-61", calls)
        self.assertNotIn("TASK-60", calls)


if __name__ == "__main__":
    unittest.main(verbosity=1)
