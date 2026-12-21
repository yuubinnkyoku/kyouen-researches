param([int]$shard, [int]$nshard)
$B="C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches\research\experiments\w35-close-k1-tau-20261201\independent_tau\board.txt"
$lines = Get-Content reps.txt
$i = 0
foreach ($l in $lines) {
  if (($i % $nshard) -eq $shard) {
    $t = $l -split '\s+'
    & .\w35_triple.exe count $B $t[0] $t[1] $t[2]
  }
  $i++
}
