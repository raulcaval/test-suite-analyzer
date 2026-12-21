import sys
import runpy

from benchmarks.independent import target_mutant

sys.modules[
    "benchmarks.independent.target_instrumented"
] = target_mutant

runpy.run_path(sys.argv[1], run_name="__main__")