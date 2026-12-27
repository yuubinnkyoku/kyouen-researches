param([int]$Seconds = 240)
$ErrorActionPreference = "Stop"
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $here
New-Item -ItemType Directory -Force -Path runs, logs | Out-Null
$runs = @(
  @{name="m4_o0_c32_p1_s1111"; mode=4; order=0; cap=32; ming=2; pmode=1; seed=1111},
  @{name="m4_o1_c32_p1_s1212"; mode=4; order=1; cap=32; ming=2; pmode=1; seed=1212},
  @{name="m4_o2_c32_p1_s1313"; mode=4; order=2; cap=32; ming=2; pmode=1; seed=1313},
  @{name="m6_o0_c48_p1_s1414"; mode=6; order=0; cap=48; ming=2; pmode=1; seed=1414},
  @{name="m6_o1_c64_p1_s1515"; mode=6; order=1; cap=64; ming=2; pmode=1; seed=1515},
  @{name="m6_o2_c32_p1_s1616"; mode=6; order=2; cap=32; ming=2; pmode=1; seed=1616},
  @{name="m4_o0_c16_p1_s1717"; mode=4; order=0; cap=16; ming=2; pmode=1; seed=1717},
  @{name="m0_o0_c64_p1_s1818"; mode=0; order=0; cap=64; ming=2; pmode=1; seed=1818}
)
$pids = @()
foreach ($r in $runs) {
  $name = "p2_" + $r.name
  $args = @("--time", "$Seconds", "--seed", "$($r.seed)", "--mode", "$($r.mode)", "--order", "$($r.order)", "--cap", "$($r.cap)", "--ming", "$($r.ming)", "--pmode", "$($r.pmode)", "--out", "runs/$name.json", "--sol", "runs/$name.sol", "--check")
  $p = Start-Process -FilePath "$here\orbital_cover_new.exe" -ArgumentList $args -WorkingDirectory $here -RedirectStandardOutput "logs/$name.log" -RedirectStandardError "logs/$name.err" -WindowStyle Hidden -PassThru
  $pids += "$name $($p.Id)"
  Write-Output "started $name pid=$($p.Id)"
}
$pids | Set-Content "logs/p2_pids.txt"
