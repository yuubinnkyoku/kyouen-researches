param(
  [string]$Wave = "1",
  [int]$Limit = 480,
  [int]$Workers = 2
)
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
$py = Join-Path $env:TEMP "ort5\Scripts\python.exe"
if (-not (Test-Path $py)) { throw "venv python missing: $py" }

if ($Wave -eq "1") {
  $jobs = @(
    @{ q=7; k=54; v="spread";      tag="q7_k54_spread" },
    @{ q=7; k=54; v="spread_perp"; tag="q7_k54_spread_perp" },
    @{ q=7; k=53; v="spread";      tag="q7_k53_spread" },
    @{ q=7; k=53; v="spread_perp"; tag="q7_k53_spread_perp" },
    @{ q=7; k=54; v="plain";       tag="q7_k54_plain" },
    @{ q=5; k=28; v="plain";       tag="q5_k28_plain" },
    @{ q=5; k=28; v="spread";      tag="q5_k28_spread" },
    @{ q=5; k=28; v="spread_perp"; tag="q5_k28_spread_perp" }
  )
} else {
  $jobs = @(
    @{ q=7; k=54; v="spread";  tag="w2_q7_k54_spread" },
    @{ q=7; k=53; v="spread";  tag="w2_q7_k53_spread" },
    @{ q=7; k=54; v="plain";   tag="w2_q7_k54_plain" },
    @{ q=5; k=28; v="spread";  tag="w2_q5_k28_spread" }
  )
}

$procs = @()
foreach ($j in $jobs) {
  $args = @("run.py","--q",$j.q,"--k",$j.k,"--variant",$j.v,
            "--limit",$Limit,"--workers",$Workers,
            "--out","res_$($j.tag).json")
  $log = "log_$($j.tag).txt"
  $p = Start-Process -FilePath $py -ArgumentList $args -NoNewWindow -PassThru `
        -RedirectStandardOutput $log -RedirectStandardError "log_$($j.tag).err.txt"
  $procs += $p
  Write-Host "started $($j.tag) pid=$($p.Id)"
}
$procs | Wait-Process
Write-Host "wave $Wave done"
foreach ($j in $jobs) {
  $f = "res_$($j.tag).json"
  if (Test-Path $f) {
    $o = Get-Content $f -Raw | ConvertFrom-Json
    Write-Host ("{0,-22} status={1,-11} wall={2,7} conf={3,9} branch={4,9}" -f `
      $j.tag, $o.status, $o.wall_sec, $o.conflicts, $o.branches)
  } else { Write-Host "$($j.tag) NO RESULT" }
}
