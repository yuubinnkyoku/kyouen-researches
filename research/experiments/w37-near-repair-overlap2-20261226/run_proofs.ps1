param([int[]]$Ks = @(14,16,18,20,22,24,26,28,30,32,34,36,38,40), [string]$DratTrim = 'C:\Users\yuubi\AppData\Local\Temp\drat\drat-trim.exe')
# Regenerate bounded-SAT CNFs, CaDiCaL195 DRAT proofs, drat-trim verification logs and SHA256s.
# Outputs go to scratch/near-repair/canonical/proofs_run (gitignored scratch).
$ErrorActionPreference = 'Stop'
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$root = (Resolve-Path (Join-Path $here '..\..\..')).Path
$out = Join-Path $here 'proofs_run'
New-Item -ItemType Directory -Force -Path $out | Out-Null
Set-Location $root
foreach ($k in $Ks) {
    $cnf = Join-Path $out "cnf_o2_K$k.cnf"
    $proof = Join-Path $out "proof_o2_K$k.drat"
    $log = Join-Path $out "log_o2_K${k}_proof.txt"
    $dlog = Join-Path $out "drat_o2_K$k.log"
    $t0 = Get-Date
    python (Join-Path $here 'bounded_sat.py') $k cadical195 --seed o2 --proof $proof --dump-cnf $cnf *> $log
    $pyexit = $LASTEXITCODE
    $elapsed = [math]::Round(((Get-Date) - $t0).TotalSeconds, 1)
    $dr = & $DratTrim $cnf $proof 2>&1
    $dexit = $LASTEXITCODE
    $dr | Set-Content $dlog -Encoding ASCII
    $verified = ($dr -match 's VERIFIED').Count -gt 0
    $rec = [ordered]@{ K=$k; python_exit=$pyexit; wall_s=$elapsed; drat_exit=$dexit; verified=$verified;
        cnf_sha256=(Get-FileHash $cnf -Algorithm SHA256).Hash; proof_sha256=(Get-FileHash $proof -Algorithm SHA256).Hash;
        cnf_bytes=(Get-Item $cnf).Length; proof_bytes=(Get-Item $proof).Length }
    $rec | ConvertTo-Json -Compress | Add-Content (Join-Path $out 'proof_summary.jsonl')
    Write-Output ($rec | ConvertTo-Json -Compress)
}
