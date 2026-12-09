# Independent replay of 8f0efe5

Assignment to GPT-6 Luna at xhigh effort with priority tier requested. Worker report returned 9 December 2026.

R1 OK — both requested checks passed from a temporary archive of **`8f0efe5038cca2b636c425fac3ed0918b619f6b1`**.

Commands, run serially with all four thread limits set to `1`:

~~~sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 python3 -m unittest discover -s tests -v
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 python3 -m experiments.bounded_curvature_source
~~~

The regression suite passed **71 tests** in 1.694 s. The note 222 replay exited 0; at 2048 cells, `delta_R''` was `0.0807012948`, `0.0100884035`, and `0.00126106203` for box sides 8, 16, and 32. The corresponding volume-scaled values were `41.3190629`, `41.3221009`, and `41.3224807`.

Note 221 specifies an analytic argument and has no separate replay command. I did not run the README’s other experiment modules or optional formal, download, and figure checks.

The app slice’s process-limit event count did not increase; its OOM counters remained zero. The wider user-service counters also stayed at their initial values, including four pre-existing OOM kills. I made no repository edits and removed the temporary archive. The shared checkout advanced to `656cd2c` during the run; its existing deletion of `reviews/2026-12-08-primary-fit/explanation.md` remained.
