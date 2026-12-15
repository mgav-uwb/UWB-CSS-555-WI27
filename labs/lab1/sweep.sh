#!/bin/sh
# CSS 555 Lab 1: three sweeps of the load levels, with a pause after each run so that an
# overloaded run's backlog drains before the next one starts.
#   sh sweep.sh
python3 run-test.py --rate 0 --duration 30
for n in 1 2 3; do
  for r in 10 20 30 40 50 60 70 80 90; do
    python3 run-test.py --rate $r --duration 60 --label sweep$n
    sleep 20
  done
done
