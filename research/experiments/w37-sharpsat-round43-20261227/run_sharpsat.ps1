param(
  [string]$Cnf = "",
  [string]$Tag = "run",
  [double]$Decot = 10,
  [double]$Decow = 100,
  [int]$Cs = 1000,
  [int]$TimeoutSec = 1800,
  [string]$PpTech = "",
  [string]$ExeName = "sharpSAT.exe"
)
$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
if (-not $Cnf) { $Cnf = Join-Path (Split-Path -Parent (Split-Path -Parent $root)) "research\experiments\w37-c4-sat-enum-round40-20261227\residual.cnf" }
$bin = Join-Path $root "bin"
$logs = Join-Path $root "logs"
$tmp = Join-Path $root "tmp"
New-Item -ItemType Directory -Force -Path $logs, $tmp | Out-Null
$out = Join-Path $logs "$Tag.out.log"
$err = Join-Path $logs "$Tag.err.log"
$meta = Join-Path $logs "$Tag.meta.json"
$argsList = @("-decot", "$Decot")
if ($Decow -gt 0) { $argsList += @("-decow", "$Decow") }
$argsList += @("-cs", "$Cs", "-tmpdir", $tmp, $Cnf)
$startTime = (Get-Date).ToString("o")
$sw = [Diagnostics.Stopwatch]::StartNew()
if ($PpTech) { $env:SHARPSAT_PP_TECH = $PpTech } else { Remove-Item Env:SHARPSAT_PP_TECH -ErrorAction SilentlyContinue }
$p = Start-Process -FilePath (Join-Path $bin $ExeName) -ArgumentList $argsList -WorkingDirectory $bin -RedirectStandardOutput $out -RedirectStandardError $err -PassThru -WindowStyle Hidden
$exited = $p.WaitForExit($TimeoutSec * 1000)
$elapsed = [math]::Round($sw.Elapsed.TotalSeconds, 2)
$timedOut = $false
if (-not $exited) {
  $timedOut = $true
  & taskkill.exe /PID $p.Id /T /F 2>$null | Out-Null
  $p.WaitForExit(10000) | Out-Null
  $exitCode = $null
} else {
  $exitCode = $p.ExitCode
}
$info = [ordered]@{
  tag = $Tag; exe = $ExeName; pp_tech = $PpTech; cnf = $Cnf; args = $argsList; decot = $Decot; decow = $Decow; cs_mb = $Cs
  timeout_sec = $TimeoutSec; timed_out = $timedOut; exit_code = $exitCode
  elapsed_sec = $elapsed; start = $startTime; end = (Get-Date).ToString("o")
  stdout = $out; stderr = $err; stdout_bytes = (Get-Item $out -ErrorAction SilentlyContinue).Length
}
$info | ConvertTo-Json | Set-Content -Path $meta -Encoding utf8
$info | ConvertTo-Json
