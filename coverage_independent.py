import sys
import runpy

from benchmarks.independent import target

sys.modules[
    "benchmarks.independent.target_instrumented"
] = target

for test in sys.argv[1:]:
    runpy.run_path(test, run_name="__main__")