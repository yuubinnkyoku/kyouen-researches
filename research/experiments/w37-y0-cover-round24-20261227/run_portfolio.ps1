param([int]$Seconds = 99)
# Reproduce the round24 bounded 14-process portfolio from scratch/y0-cover-round24.
Set-Location $PSScriptRoot
New-Item -ItemType Directory -Force -Path logs,results | Out-Null
$specs = @(@(0,101),@(0,202),@(1,303),@(1,404),@(2,505),@(2,606),@(3,707),@(3,808),
           @(4,909),@(4,1010),@(5,1111),@(5,1212),@(6,1313),@(6,1414))
$ps = @()
foreach ($s in $specs) {
  $name = "h$($s[0])_s$($s[1])"
  $a = @('--time',"$Seconds",'--seed',"$($s[1])",'--heur',"$($s[0])",'--budget','20000','--out',"results/$name.json")
  $ps += Start-Process -FilePath (Resolve-Path .\solve_cover.exe) -ArgumentList $a -RedirectStandardOutput "logs/$name.log" -PassThru -WindowStyle Hidden
}
$ps | ForEach-Object { $_.WaitForExit() }
python summarize.py
python gen_table.py
python validate_result.py
