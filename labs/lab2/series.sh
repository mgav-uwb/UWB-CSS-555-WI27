#!/bin/sh
# CSS 555 Lab 2: the capacity series. One to four WebUI instances, the whole series twice.
#   sh series.sh
# Four instances need about 8 GB of memory given to Docker. With less, change "1 2 3 4" to "1 2 3".
for round in 1 2; do
  for n in 1 2 3 4; do
    python3 run-capacity.py --instances $n
    sleep 15
  done
done
# leave one instance running; this short run is not recorded in the series
python3 run-capacity.py --instances 1 --no-warmup --duration 10 --discard > /dev/null
