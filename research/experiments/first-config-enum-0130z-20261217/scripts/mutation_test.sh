#!/bin/bash
# Mutation test harness for config_enum.js (高速レーン 0130z kit).
# Baseline: q0=11, s=26 -> NO_CONFIG minSpan5=27 uvFails=0
#                     s=27 -> CONFIG_FOUND minSpan5=27 uvFails=0
# A mutation is KILLED if verdict/minSpan5/uvFails differ from baseline
# on either run, or the run crashes.
set -u
SRC=config_enum.js
run_case() { # $1=file $2=q0 $3=s -> "verdict|minSpan5|uvFails" or CRASH
  local out
  out=$(node "$1" --q0 "$2" --s "$3" 2>/dev/null)
  if [ $? -ne 0 ] || [ -z "$out" ]; then echo CRASH; return; fi
  echo "$out" | jq -r '[.verdict, .minSpan5, .uvFails] | join("|")'
}
BASE26="NO_CONFIG|27|0"; BASE27="CONFIG_FOUND|27|0"
declare -A PATCH
PATCH[M1]='s/if ((q0 \* nx) % d2 !== 0) continue;/if ((q0 * nx) % (d2 + 1) !== 0) continue;/'
PATCH[M2]='s/return gcd(gcd(rx, ry), q0) === 1;/return true;/'
PATCH[M3]='s/if ((q0 \* ny) % d2 !== 0) continue;/if ((q0 * ny) % d2 === 0) continue;/'
PATCH[M4]='s/const d2 = 2 \* det;/const d2 = det;/'
PATCH[M5]='s/return gcd(gcd(rx, ry), q0) === 1;/return gcd(gcd(rx, ry), q0) !== 1;/'
PATCH[M6]='s/const sp = Math.max(maxx - minx, maxy - miny);/const sp = Math.min(maxx - minx, maxy - miny);/'
declare -A DESC; DESC=(
[M1]="nx divisibility filter relaxed (d2 -> d2+1)"
[M2]="denomExact check removed (always true)"
[M3]="ny divisibility filter inverted"
[M4]="circumcenter denominator halved (2*det -> det)"
[M5]="denomExact check inverted"
[M6]="span max(width,height) -> min(width,height)"
)
printf 'id\tmutation\ts26\t\t\ts27\t\t\tverdict\n'
for m in M1 M2 M3 M4 M5 M6; do
  sed "${PATCH[$m]}" "$SRC" > mut_tmp.js
  r26=$(run_case mut_tmp.js 11 26)
  r27=$(run_case mut_tmp.js 11 27)
  if [ "$r26" = "CRASH" ] || [ "$r27" = "CRASH" ]; then st=KILL; why=crash
  elif [ "$r26" != "$BASE26" ]; then st=KILL; why="s26:$r26"
  elif [ "$r27" != "$BASE27" ]; then st=KILL; why="s27:$r27"
  else st=SURVIVE; why="-"; fi
  printf '%s\t%s\t%s\t%s\t%s %s\n' "$m" "${DESC[$m]}" "$r26" "$r27" "$st" "$why"
done
rm -f mut_tmp.js
