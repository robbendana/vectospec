# VectoSpec Windows Setup: verifies local tools and optionally registers VectoSpec skills/rules.
# Usage (PowerShell):
#   powershell -ExecutionPolicy Bypass -File ".\tools\setup-windows.ps1"
# Optional flags:
#   -ConfigureClaude       Copy VectoSpec skill to ~/.claude/skills/vectospec and add rule to ~/.claude/CLAUDE.md
#   -ConfigureCodex        Add VectoSpec rule to ~/.codex/AGENTS.md
#   -ConfigureAntigravity  Copy VectoSpec skill to ~/.agents/skills/vectospec
#   -InstallCodex          Install @openai/codex globally via npm if missing
param(
  [switch]$ConfigureClaude,
  [switch]$ConfigureCodex,
  [switch]$ConfigureAntigravity,
  [switch]$InstallCodex
)

$ErrorActionPreference = "Stop"
$VectoSpecRoot = Split-Path -Parent $PSScriptRoot
$EntryFile = Join-Path $VectoSpecRoot "START-HERE.md"
$RuleLine = "When I ask to build, rebuild, plan, continue, or ship a project, read $EntryFile and follow VectoSpec. In any folder that has docs/STATUS.md, read that project's AGENTS.md and docs/STATUS.md first and resume."

function Has($cmd) { [bool](Get-Command $cmd -ErrorAction SilentlyContinue) }
function Refresh-Path { $env:Path = [Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [Environment]::GetEnvironmentVariable("Path","User") }

function Ensure-Tool($id, $cmd, $name) {
  if (Has $cmd) { Write-Host "OK      $name available" -ForegroundColor Green; return }
  if (-not (Has "winget")) { throw "$name ($cmd) is missing and winget is unavailable. Install $name manually and rerun." }
  Write-Host "INSTALL $name ..." -ForegroundColor Yellow
  winget install --id $id -e --accept-source-agreements --accept-package-agreements --silent
  if ($LASTEXITCODE -ne 0) { throw "Installation failed for $name" }
  Refresh-Path
}

Ensure-Tool "Git.Git"               "git"      "Git"
Ensure-Tool "Python.Python.3.12"    "python"   "Python 3"
Ensure-Tool "OpenJS.NodeJS.LTS"     "node"     "Node.js LTS"
Ensure-Tool "Gitleaks.Gitleaks"     "gitleaks" "Gitleaks (secret scanner)"

if ($InstallCodex -and (Has "npm") -and -not (Has "codex")) {
  Write-Host "INSTALL Codex CLI ..." -ForegroundColor Yellow
  npm install -g @openai/codex
  if ($LASTEXITCODE -ne 0) { throw "Codex CLI installation failed" }
  Refresh-Path
}

function Add-RuleLine($targetFile) {
  $dir = Split-Path -Parent $targetFile
  New-Item -ItemType Directory -Force -Path $dir | Out-Null
  if (-not (Test-Path $targetFile) -or -not (Select-String -Path $targetFile -Pattern "START-HERE.md" -SimpleMatch -Quiet)) {
    Add-Content -Path $targetFile -Value "`n$RuleLine"
    Write-Host "OK      Added VectoSpec rule to $targetFile" -ForegroundColor Green
  } else {
    Write-Host "OK      VectoSpec reference already present in $targetFile" -ForegroundColor Green
  }
}

if ($ConfigureClaude) {
  $skillDest = Join-Path $HOME ".claude\skills\vectospec"
  New-Item -ItemType Directory -Force -Path $skillDest | Out-Null
  Copy-Item -Path (Join-Path $VectoSpecRoot "*") -Destination $skillDest -Recurse -Force -Exclude ".git"
  Add-RuleLine (Join-Path $HOME ".claude\CLAUDE.md")
}

if ($ConfigureCodex) {
  Add-RuleLine (Join-Path $HOME ".codex\AGENTS.md")
}

if ($ConfigureAntigravity) {
  $skillDest = Join-Path $HOME ".agents\skills\vectospec"
  New-Item -ItemType Directory -Force -Path $skillDest | Out-Null
  Copy-Item -Path (Join-Path $VectoSpecRoot "*") -Destination $skillDest -Recurse -Force -Exclude ".git"
  Write-Host "OK      Installed VectoSpec skill to $skillDest" -ForegroundColor Green
}

Write-Host "`n--- Local Toolchain Check ---"
foreach ($c in "git","python","node","gitleaks") {
  $v = (& $c --version 2>$null) | Select-Object -First 1
  Write-Host ("OK      {0,-10} {1}" -f $c, $v) -ForegroundColor Green
}
Write-Host "`nVectoSpec is ready at $VectoSpecRoot" -ForegroundColor Cyan
