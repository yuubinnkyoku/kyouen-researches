# Launch parallel PySAT enumerators for round14 (scratch only).
param([double]$MaxTime = 780)
$ErrorActionPreference = 'Stop'
$dir = Split-Path -Parent $MyInvocation.MyCommand.Path
$out = Join-Path $dir 'models'
New-Item -ItemType Directory -Force $out | Out-Null
$py = (Get-Command python).Source
# tag, solver, seed, perm, rndphase, shuffle
$cfg = @(
  @('c195_base0',      'cadical195',   0,   0, 0, 0),
  @('c195_p101',       'cadical195',   101, 1, 1, 1),
  @('c195_p102',       'cadical195',   102, 1, 1, 1),
  @('c195_ph201',      'cadical195',   201, 0, 1, 1),
  @('c195_p301',       'cadical195',   301, 1, 0, 1),
  @('c300_p401',       'cadical300',   401, 1, 1, 1),
  @('c300_base402',    'cadical300',   402, 0, 0, 0),
  @('c153_p501',       'cadical153',   501, 1, 1, 1),
  @('g42_p601',        'glucose42',    601, 1, 1, 1),
  @('g42_ph602',       'glucose42',    602, 0, 1, 1),
  @('g4_p701',         'glucose4',     701, 1, 1, 1),
  @('maplechrono_p801','maplechrono',  801, 1, 1, 1),
  @('maplesat_p803',   'maplesat',     803, 1, 1, 1),
  @('lingeling_p901',  'lingeling',    901, 1, 1, 1)
)
$rows = @()
foreach ($c in $cfg) {
  $tag = $c[0]
  $stdout = Join-Path $out "$tag.stdout.log"
  $stderr = Join-Path $out "$tag.stderr.log"
  $argl = @('-u', (Join-Path $dir 'worker.py'), '--solver', $c[1], '--tag', $tag, '--seed', "$($c[2])", '--perm', "$($c[3])", '--rndphase', "$($c[4])", '--shuffle', "$($c[5])", '--maxtime', "$MaxTime")
  $p = Start-Process -FilePath $py -ArgumentList $argl -WorkingDirectory $dir -WindowStyle Hidden -PassThru -RedirectStandardOutput $stdout -RedirectStandardError $stderr
  $rows += [pscustomobject]@{ tag = $tag; pid = $p.Id; solver = $c[1]; seed = $c[2]; perm = $c[3]; rndphase = $c[4]; shuffle = $c[5]; start = (Get-Date).ToString('o') }
}
$rows | ConvertTo-Json | Set-Content -Encoding UTF8 (Join-Path $dir 'pids.json')
$rows | Format-Table -AutoSize
