param(
  [Parameter(Mandatory=$true)][string]$Model,
  [Parameter(Mandatory=$true)][string]$Tag,
  [Parameter(Mandatory=$true)][string]$PromptPath,
  [int]$TimeoutSec = 220
)
$ErrorActionPreference = 'Stop'
$base = Split-Path -Parent $MyInvocation.MyCommand.Path
$work = Join-Path $base 'work'
New-Item -ItemType Directory -Force -Path $work | Out-Null
$rawOut = Join-Path $base "$Tag.raw.stdout"
$rawErr = Join-Path $base "$Tag.raw.stderr"
$metaPath = Join-Path $base "$Tag.meta.json"
$prompt = Get-Content -Raw -Encoding UTF8 -LiteralPath $PromptPath
$argLine = "run --standalone --auto -m `"$Model`" --format json"
$started = Get-Date
$psi = New-Object System.Diagnostics.ProcessStartInfo
$psi.FileName = 'C:\Users\yuubi\AppData\Local\mise\installs\opencode\latest\opencode.exe'
$psi.WorkingDirectory = $work
$psi.UseShellExecute = $false
$psi.RedirectStandardOutput = $true
$psi.RedirectStandardError = $true
$psi.RedirectStandardInput = $true
$psi.CreateNoWindow = $true
$psi.StandardOutputEncoding = [System.Text.Encoding]::UTF8
$psi.StandardErrorEncoding = [System.Text.Encoding]::UTF8
$psi.Arguments = $argLine
$p = New-Object System.Diagnostics.Process
$p.StartInfo = $psi
$null = $p.Start()
$outTask = $p.StandardOutput.ReadToEndAsync()
$errTask = $p.StandardError.ReadToEndAsync()
try {
  $p.StandardInput.Write($prompt)
  $p.StandardInput.Close()
} catch {}
$exited = $p.WaitForExit($TimeoutSec * 1000)
$timedOut = $false
if (-not $exited) {
  $timedOut = $true
  try { & taskkill.exe /PID $p.Id /T /F | Out-Null } catch {}
  try { if (-not $p.HasExited) { $p.Kill() } } catch {}
}
try { $null = $p.WaitForExit(10000) } catch {}
$stdout = ''
$stderr = ''
try { $stdout = $outTask.GetAwaiter().GetResult() } catch {}
try { $stderr = $errTask.GetAwaiter().GetResult() } catch {}
$ended = Get-Date
[System.IO.File]::WriteAllText($rawOut, $stdout, [System.Text.UTF8Encoding]::new($false))
[System.IO.File]::WriteAllText($rawErr, $stderr, [System.Text.UTF8Encoding]::new($false))
$exitCode = $null
try { $exitCode = $p.ExitCode } catch {}
$meta = [ordered]@{
  tag = $Tag
  model = $Model
  prompt_file = (Split-Path -Leaf $PromptPath)
  prompt_chars = $prompt.Length
  prompt_words = ($prompt -split '\s+' | Where-Object { $_ -ne '' }).Count
  command = "opencode $argLine <prompt via stdin>"
  cwd = $work
  timeout_sec = $TimeoutSec
  timed_out = $timedOut
  exit_code = $exitCode
  started = $started.ToString('o')
  ended = $ended.ToString('o')
  wall_sec = [math]::Round(($ended - $started).TotalSeconds, 2)
  stdout_bytes = [System.IO.File]::ReadAllBytes($rawOut).Length
  stderr_bytes = [System.IO.File]::ReadAllBytes($rawErr).Length
  raw_stdout = (Split-Path -Leaf $rawOut)
  raw_stderr = (Split-Path -Leaf $rawErr)
}
$meta | ConvertTo-Json -Depth 5 | Set-Content -Encoding UTF8 -LiteralPath $metaPath
$meta | ConvertTo-Json -Depth 5
