#!/bin/bash
cd /home/user/gatework
./gate4.sh r585 r585.input.csv 15000000
./gate4.sh r582 r582.input.csv 15000000
./gate4.sh r574 r574.input.csv 30000000
echo "$(date -u +%H:%M:%S) BATCH3 ALL DONE" >> gate-batch.log
