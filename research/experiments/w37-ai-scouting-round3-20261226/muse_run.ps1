param(
  [Parameter(Mandatory=$true)][string]$Label,
  [Parameter(Mandatory=$true)][string]$PromptPath,
  [int]$TimeoutSec = 300,
  [string]$Model = 'opencode/muse-ember-1.1-free#max',
  [string]$Format = 'default',
  [string]$Session = '',
  [switch]$Continue
)
$ErrorActionPreference = 'Stop'
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$prompt = Get-Content -Raw -Encoding UTF8 $PromptPath
$rawOut = Join-Path $here "$Label.raw.txt"
$rawErr = Join-Path $here "$Label.stderr.txt"
$metaPath = Join-Path $here "$Label.meta.json"
$opencode = 'C:\Users\yuubi\AppData\Local\mise\installs\opencode\latest\opencode.exe'
$psi = New-Object System.Diagnostics.ProcessStartInfo
$psi.FileName = $opencode
$psi.WorkingDirectory = $here
$psi.UseShellExecute = $false
$psi.RedirectStandardOutput = $true
$psi.RedirectStandardError = $true
$psi.RedirectStandardInput = $true
$psi.StandardOutputEncoding = [System.Text.Encoding]::UTF8
$psi.StandardErrorEncoding = [System.Text.Encoding]::UTF8
$extra = @()
if ($Session -ne '') { $extra += @('--session', $Session) }
elseif ($Continue) { $extra += @('--continue') }
foreach ($a in (@('run','--standalone','--auto','-m',$Model,'--format',$Format,'--title',$Label) + $extra + @($prompt))) {
  [void]$psi.ArgumentList.Add($a)
}
$p = New-Object System.Diagnostics.Process
$p.StartInfo = $psi
$started = Get-Date
$sw = [System.Diagnostics.Stopwatch]::StartNew()
[void]$p.Start()
$p.StandardInput.Close()
$outTask = $p.StandardOutput.ReadToEndAsync()
$errTask = $p.StandardError.ReadToEndAsync()
$exited = $p.WaitForExit($TimeoutSec * 1000)
$timedOut = $false
if (-not $exited) {
  $timedOut = $true
  try { $p.Kill($true) } catch { try { $p.Kill() } catch {} }
  [void]$p.WaitForExit(15000)
}
$sw.Stop()
try { [System.IO.File]::WriteAllText($rawOut, $outTask.GetAwaiter().GetResult(), (New-Object System.Text.UTF8Encoding($false))) } catch {}
try { [System.IO.File]::WriteAllText($rawErr, $errTask.GetAwaiter().GetResult(), (New-Object System.Text.UTF8Encoding($false))) } catch {}
$meta = [ordered]@{
  label = $Label
  model = $Model
  format = $Format
  session = $Session
  timeout_sec = $TimeoutSec
  timed_out = $timedOut
  exit_code = if ($exited) { $p.ExitCode } else { $null }
  started_local = $started.ToString('o')
  elapsed_sec = [math]::Round($sw.Elapsed.TotalSeconds, 2)
  prompt_path = $PromptPath
  prompt_chars = $prompt.Length
  raw_out = $rawOut
  raw_err = $rawErr
  raw_out_bytes = if (Test-Path $rawOut) { (Get-Item $rawOut).Length } else { 0 }
  raw_err_bytes = if (Test-Path $rawErr) { (Get-Item $rawErr).Length } else { 0 }
}
[System.IO.File]::WriteAllText($metaPath, ($meta | ConvertTo-Json -Depth 5), (New-Object System.Text.UTF8Encoding($false)))
$meta | ConvertTo-Json -Depth 5
