<#
  提出物のひな形を作る

  使い方（リポジトリ直下で実行）:
    powershell -ExecutionPolicy Bypass -File .\tools\new_submission.ps1 -Type report -Date 2026-11-12
    powershell -ExecutionPolicy Bypass -File .\tools\new_submission.ps1 -Type slides -Date 2026-11-19

  作られるもの:
    submissions/2026-11-12_report/yourname_20261112_Report.qmd
    submissions/2026-11-19_slides/yourname_20261119_Presentation.qmd

  ★ ファイル名の先頭（$Prefix の既定値 'yourname'）を、自分の名前に書き換えて使う
#>
param(
    [Parameter(Mandatory = $true)][ValidateSet('report', 'slides')][string]$Type,
    [string]$Date = (Get-Date -Format 'yyyy-MM-dd'),
    [string]$Prefix = 'yourname'
)
$ErrorActionPreference = 'Stop'
$root = Split-Path $PSScriptRoot -Parent
Set-Location $root

if ($Date -notmatch '^\d{4}-\d{2}-\d{2}$') { throw "日付は YYYY-MM-DD の形で指定してください（例：2026-11-12）" }
$compact = $Date -replace '-', ''
$suffix = if ($Type -eq 'report') { 'Report' } else { 'Presentation' }

$dir  = Join-Path 'submissions' "${Date}_$Type"
$file = Join-Path $dir "${Prefix}_${compact}_$suffix.qmd"
if (Test-Path $file) { throw "既に存在します: $file" }

New-Item -ItemType Directory -Force $dir | Out-Null
$text = [System.IO.File]::ReadAllText((Join-Path $root "templates/$Type.qmd"), [System.Text.Encoding]::UTF8)
$text = $text.Replace('{{DATE}}', $Date)
[System.IO.File]::WriteAllText((Join-Path $root $file), $text, (New-Object System.Text.UTF8Encoding($false)))

Write-Host "作成しました: $file" -ForegroundColor Green
