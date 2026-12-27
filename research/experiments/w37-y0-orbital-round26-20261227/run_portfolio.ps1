param([int]$Seconds = 360, [string]$Tag = "p1")
$ErrorActionPreference = "Stop"
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $here
New-Item -ItemType Directory -Force -Path runs, logs | Out-Null
$runs = @(
  @{name="m0_o0_c32_p0_s101"; mode=0; order=0; cap=32; ming=2; pmode=0; seed=101},
  @{name="m0_o1_c32_p0_s202"; mode=0; order=1; cap=32; ming=2; pmode=0; seed=202},
  @{name="m1_o0_c32_p0_s303"; mode=1; order=0; cap=32; ming=2; pmode=0; seed=303},
  @{name="m2_o0_c32_p0_s404"; mode=2; order=0; cap=32; ming=2; pmode=0; seed=404},
  @{name="m3_o0_c32_p0_s505"; mode=3; order=0; cap=32; ming=2; pmode=0; seed=505},
  @{name="m4_o0_c32_p0_s606"; mode=4; order=0; cap=32; ming=2; pmode=0; seed=606},
  @{name="m5_o0_c32_p0_s707"; mode=5; order=0; cap=32; ming=2; pmode=0; seed=707},
  @{name="m6_o0_c48_p1_s808"; mode=6; order=0; cap=48; ming=2; pmode=1; seed=808},
  @{name="m0_o2_c64_p2_s909"; mode=0; order=2; cap=64; ming=2; pmode=2; seed=909},
  @{name="m0_o0_c32_p3_s1010"; mode=0; order=0; cap=32; ming=2; pmode=3; seed=1010}
)
$pids = @()
foreach ($r in $runs) {
  $name = "${Tag}_" + $r.name
  $args = @("--time", "$Seconds", "--seed", "$($r.seed)", "--mode", "$($r.mode)", "--order", "$($r.order)", "--cap", "$($r.cap)", "--ming", "$($r.ming)", "--pmode", "$($r.pmode)", "--out", "runs/$name.json", "--sol", "runs/$name.sol", "--check")
  $p = Start-Process -FilePath "$here\orbital_cover.exe" -ArgumentList $args -WorkingDirectory $here -RedirectStandardOutput "logs/$name.log" -RedirectStandardError "logs/$name.err" -WindowStyle Hidden -PassThru
  $pids += "$name $($p.Id)"
  Write-Output "started $name pid=$($p.Id)"
}
$pids | Set-Content "logs/${Tag}_pids.txt"
