param(
  [int]$Limit = 420,
  [int]$Workers = 2
)
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
$py = Join-Path $env:TEMP "ort5\Scripts\python.exe"
$jobs = @(
  @{ q=5; k=28; v="aux";   tag="ctl_q5_k28_aux" },
  @{ q=5; k=28; v="aux";   tag="ctl_q5_k28_aux_s1"; seed=1 },
  @{ q=7; k=54; v="aux";   tag="ctl_q7_k54_aux" },
  @{ q=7; k=53; v="aux";   tag="ctl_q7_k53_aux" }
)
$procs = @()
foreach ($j in $jobs) {
  $sd = if ($j.ContainsKey("seed")) { $j.seed } else { 0 }
  $args = @("run.py","--q",$j.q,"--k",$j.k,"--variant",$j.v,
            "--limit",$Limit,"--workers",$Workers,"--seed",$sd,
            "--out","res_$($j.tag).json")
  $p = Start-Process -FilePath $py -ArgumentList $args -NoNewWindow -PassThru `
        -RedirectStandardOutput "log_$($j.tag).txt" -RedirectStandardError "log_$($j.tag).err.txt"
  $procs += $p
  Write-Host "started $($j.tag) pid=$($p.Id)"
}
$procs | Wait-Process
Write-Host "controls done"
foreach ($j in $jobs) {
  $f = "res_$($j.tag).json"
  if (Test-Path $f) {
    $o = Get-Content $f -Raw | ConvertFrom-Json
    Write-Host ("{0,-22} status={1,-11} wall={2,7} conf={3,9} branch={4,9}" -f `
      $j.tag, $o.status, $o.wall_sec, $o.conflicts, $o.branches)
  }
}
