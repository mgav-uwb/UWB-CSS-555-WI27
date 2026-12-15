#!/bin/sh
# CSS 555 Lab 2: the capacity series. One to four WebUI instances, the whole series twice.
#   sh series.sh              sizes 1 2 3 4
#   sh series.sh "1 2 3"      with less than 8 GB of memory given to Docker
#   sh series.sh "1 2 3 4 5"  with 10 GB or more
# Stops at the first run that fails (a container killed for lack of memory, for example):
# fix the cause, delete the bad line from out/usl.csv if there is one, and run it again.
set -e
SIZES=${1:-"1 2 3 4"}
for round in 1 2; do
  for n in $SIZES; do
    python3 run-capacity.py --instances "$n"
    sleep 15
  done
done
# leave one instance running; this short run is not recorded in the series
python3 run-capacity.py --instances 1 --no-warmup --duration 10 --discard > /dev/null
