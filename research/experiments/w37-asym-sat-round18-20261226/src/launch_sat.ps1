# Launch parallel randomized PySAT workers (scratch/asym-sat-round18 only).
param([double]$MaxTime = 1500)
$ErrorActionPreference = 'Stop'
$dir = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
$out = Join-Path $dir 'models'
$logs = Join-Path $dir 'logs'
New-Item -ItemType Directory -Force $out, $logs | Out-Null
$py = (Get-Command python).Source
# tag, solver, seed, perm, rndphase, shuffle, pool, cfg
$cfg = @(
  @('g42_pool10080_s1101', 'glucose42', 1101, 1, 1, 1, '10080', ''),
  @('g42_pool1621_s1102',  'glucose42', 1102, 0, 1, 1, '1621', ''),
  @('g4_pool10080_s1103',  'glucose4',  1103, 1, 1, 1, '10080', ''),
  @('c153_pool1621_s1201', 'cadical153',1201, 1, 1, 1, '1621', ''),
  @('c153_pool10080_s1202','cadical153',1202, 1, 1, 1, '10080', ''),
  @('c195_pool1428_s1301', 'cadical195',1301, 0, 1, 1, '1428', ''),
  @('c300_pool10080_s1401','cadical300',1401, 1, 1, 1, '10080', ''),
  @('maplesat_pool1621_s1501','maplesat',1501, 1, 0, 1, '1621', '')
)
$rows = @()
foreach ($c in $cfg) {
  $tag = $c[0]
  $stdout = Join-Path $logs "$tag.stdout.log"
  $stderr = Join-Path $logs "$tag.stderr.log"
  $argl = @('-u', (Join-Path $dir 'src\sat_worker.py'), '--solver', $c[1], '--tag', $tag, '--seed', "$($c[2])", '--perm', "$($c[3])", '--rndphase', "$($c[4])", '--shuffle', "$($c[5])", '--pool', $c[6], '--maxtime', "$MaxTime")
  if ($c[7]) { $argl += @('--cfg', $c[7]) }
  $p = Start-Process -FilePath $py -ArgumentList $argl -WorkingDirectory $dir -WindowStyle Hidden -PassThru -RedirectStandardOutput $stdout -RedirectStandardError $stderr
  $rows += [pscustomobject]@{ tag = $tag; pid = $p.Id; solver = $c[1]; seed = $c[2]; perm = $c[3]; rndphase = $c[4]; shuffle = $c[5]; pool = $c[6]; start = (Get-Date).ToString('o') }
  Write-Output "started $tag pid=$($p.Id)"
}
$rows | ConvertTo-Json | Set-Content -Encoding UTF8 (Join-Path $dir 'out\pids_sat.json')
$rows | Format-Table -AutoSize
