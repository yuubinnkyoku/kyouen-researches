param(
  [Parameter(Mandatory=$true)][string]$Tag,
  [Parameter(Mandatory=$true)][string]$Model,
  [string]$Target = '',
  [int]$TimeoutSec = 180
)
# Scratch helper: optionally wait until a local target time, then invoke the
# verbatim tracked round17 runner from this directory.
$ErrorActionPreference = 'Stop'
$base = $PSScriptRoot
if ($Target -ne '') {
  $targetTime = [datetimeoffset]::Parse($Target)
  while ([datetimeoffset]::Now -lt $targetTime) { Start-Sleep -Milliseconds 100 }
}
$runner = Join-Path $base 'run_one.ps1'
$prompt = Join-Path $base 'prompt.txt'
& $runner -Model $Model -Tag $Tag -PromptPath $prompt -TimeoutSec $TimeoutSec
