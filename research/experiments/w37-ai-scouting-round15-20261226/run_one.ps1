param(
  [Parameter(Mandatory=$true)][string]$Model,
  [Parameter(Mandatory=$true)][string]$Tag,
  [Parameter(Mandatory=$true)][string]$PromptPath,
  [int]$TimeoutSec = 220
)
# Sequential single-model runner adapted from tracked round8 run_opencode.ps1.
$ErrorActionPreference = 'Stop'
$base = Split-Path -Parent $MyInvocation.MyCommand.Path
$work = Join-Path $base 'work'
New-Item -ItemType Directory -Force -Path $work | Out-Null
$rawOut = Join-Path $base "$Tag.raw.stdout.jsonl"
$rawErr = Join-Path $base "$Tag.raw.stderr.txt"
$metaPath = Join-Path $base "$Tag.meta.json"
$answerPath = Join-Path $base "$Tag.answer.md"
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
$utf8NoBom = [System.Text.UTF8Encoding]::new($false)
[System.IO.File]::WriteAllText($rawOut, $stdout, $utf8NoBom)
[System.IO.File]::WriteAllText($rawErr, $stderr, $utf8NoBom)
$exitCode = $null
try { $exitCode = $p.ExitCode } catch {}

# Extract only textual answer parts from NDJSON; never extract reasoning/tool data.
$parts = [System.Collections.Generic.List[string]]::new()
$errors = [System.Collections.Generic.List[string]]::new()
$rawLines = 0
foreach ($line in ($stdout -split "`r?`n")) {
  if ([string]::IsNullOrWhiteSpace($line)) { continue }
  $rawLines++
  try { $obj = $line | ConvertFrom-Json -ErrorAction Stop } catch { continue }
  if ($obj.type -eq 'text' -and $null -ne $obj.part -and $null -ne $obj.part.text) {
    $parts.Add([string]$obj.part.text)
  } elseif ($obj.type -eq 'error') {
    $msg = if ($null -ne $obj.error -and $null -ne $obj.error.message) { [string]$obj.error.message } else { $line }
    $errors.Add($msg)
  }
}
$answer = $parts -join "`n`n"
if ($answer.Length -gt 0) { $answer = $answer.TrimEnd() + "`n" }
[System.IO.File]::WriteAllText($answerPath, $answer, $utf8NoBom)
$meta = [ordered]@{
  tag = $Tag
  model = $Model
  prompt_file = (Split-Path -Leaf $PromptPath)
  prompt_sha256 = (Get-FileHash -Algorithm SHA256 -LiteralPath $PromptPath).Hash.ToLowerInvariant()
  prompt_chars = $prompt.Length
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
  raw_lines = $rawLines
  text_events = $parts.Count
  errors = $errors.ToArray()
  answer_file = (Split-Path -Leaf $answerPath)
  answer_chars = $answer.Length
  answer_words = ($answer -split '\s+' | Where-Object { $_ -ne '' }).Count
  raw_stdout = (Split-Path -Leaf $rawOut)
  raw_stderr = (Split-Path -Leaf $rawErr)
}
$json = $meta | ConvertTo-Json -Depth 6
[System.IO.File]::WriteAllText($metaPath, $json + "`n", $utf8NoBom)
$json
