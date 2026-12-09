<#
.SYNOPSIS
  Memasang skill pandawa-glab ke Claude Code (Windows).

.EXAMPLE
  .\scripts\install.ps1 -Target D:\KCSI\GitLab\sipp          # ke <proyek>\.claude\skills (disarankan)
.EXAMPLE
  .\scripts\install.ps1 -Global -Preset full                # ke %USERPROFILE%\.claude\skills, semua skill
.EXAMPLE
  .\scripts\install.ps1 -Target D:\KCSI\GitLab\sipp -DryRun  # hanya tampilkan yang akan dipasang

.NOTES
  Skill dengan nama yang sama di tujuan akan diganti. Skill lain tidak disentuh.
  Jika muncul error execution policy, jalankan:
    powershell -ExecutionPolicy Bypass -File .\scripts\install.ps1 -Target <folder>
#>
[CmdletBinding()]
param(
  [string]$Target,
  [switch]$Global,
  [ValidateSet('core', 'full')]
  [string]$Preset = 'core',
  [switch]$DryRun
)

$ErrorActionPreference = 'Stop'
$Root = Split-Path -Parent $PSScriptRoot
$SkillsSrc = Join-Path $Root 'skills'

if ($Global) {
  $Dest = Join-Path $HOME '.claude\skills'
} elseif ($Target) {
  if (-not (Test-Path -LiteralPath $Target -PathType Container)) {
    throw "Folder proyek tidak ditemukan: $Target"
  }
  $Dest = Join-Path (Resolve-Path -LiteralPath $Target) '.claude\skills'
} else {
  throw 'Pilih -Target <folder-proyek> atau -Global'
}

if ($Preset -eq 'core') {
  $Skills = Get-Content (Join-Path $Root 'scripts\preset-core.txt') |
    Where-Object { $_.Trim() -and -not $_.TrimStart().StartsWith('#') } |
    ForEach-Object { $_.Trim() }
} else {
  $Skills = Get-ChildItem -LiteralPath $SkillsSrc -Directory |
    Where-Object { Test-Path (Join-Path $_.FullName 'SKILL.md') } |
    ForEach-Object { $_.Name }
}

foreach ($s in $Skills) {
  if (-not (Test-Path (Join-Path $SkillsSrc "$s\SKILL.md"))) { throw "Skill tidak ada di repo: $s" }
}

Write-Host "Tujuan : $Dest"
Write-Host "Profil : $Preset ($($Skills.Count) skill)"
if ($DryRun) {
  $Skills | ForEach-Object { Write-Host "  - $_" }
  Write-Host '(dry-run, tidak ada yang disalin)'
  return
}

New-Item -ItemType Directory -Force -Path $Dest | Out-Null
foreach ($s in $Skills) {
  $to = Join-Path $Dest $s
  if (Test-Path -LiteralPath $to) { Remove-Item -LiteralPath $to -Recurse -Force }
  Copy-Item -LiteralPath (Join-Path $SkillsSrc $s) -Destination $to -Recurse
  Write-Host "  + $s"
}
# File pendamping di root skills\ (SECURITY.md dan laporan audit yang ditautkan skill dengan ..\)
Get-ChildItem -LiteralPath $SkillsSrc -File | ForEach-Object {
  Copy-Item -LiteralPath $_.FullName -Destination (Join-Path $Dest $_.Name) -Force
}

$version = 'unknown'
try { $version = (git -C $Root rev-parse --short HEAD 2>$null) } catch { }
if (-not $version) { $version = 'unknown' }
@(
  "pandawa-glab $version",
  "profil $Preset",
  "dipasang $((Get-Date).ToUniversalTime().ToString('yyyy-MM-ddTHH:mm:ssZ'))"
) | Set-Content -Encoding UTF8 (Join-Path $Dest 'PANDAWA_GLAB_VERSION')

Write-Host 'Selesai. Mulai sesi Claude Code baru di folder proyek.'
if (-not $Global) {
  Write-Host 'Jangan lupa commit folder .claude\skills ke repo proyek agar tim memakai versi yang sama.'
}
