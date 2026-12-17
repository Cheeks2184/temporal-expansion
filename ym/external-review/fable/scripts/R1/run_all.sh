#!/bin/bash
# R1 experiment batch: four single-threaded streams, logs under work/experiment-logs/.
# Usage: bash run_all.sh   (from this directory)
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
LOG=../../work/experiment-logs
mkdir -p "$LOG"
(
  for n in 2 3; do for s in 1 2 3 4; do python3 experiments.py minim $n $s; done; done
  for s in 1 2 3; do python3 experiments.py minim 4 $s; done
) > "$LOG/R1-minim-small.txt" 2>&1 &
(
  for s in 1 2; do python3 experiments.py minim 5 $s; done
  python3 experiments.py minim 6 1
) > "$LOG/R1-minim-large.txt" 2>&1 &
(
  for f in 0.3 0.6 1.2; do python3 experiments.py flux 3 $f 1; done
  for f in 0.15 0.3 0.6 1.2; do python3 experiments.py flux 4 $f 1; done
  python3 experiments.py flux 5 0.6 1
  for n in 3 4 5 6; do python3 experiments.py vortex $n 1; done
) > "$LOG/R1-flux-vortex.txt" 2>&1 &
(
  for b in 16 64 256 1024; do python3 experiments.py therm 3 $b id 1 1500; done
  for b in 64 256 1024; do python3 experiments.py therm 3 $b haar 1 1500; done
  for b in 64 256; do python3 experiments.py therm 4 $b id 1 600; done
) > "$LOG/R1-therm.txt" 2>&1 &
wait
echo "all streams finished"
