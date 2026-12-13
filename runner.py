import os
import subprocess
import sys
from pathlib import Path
import argparse

ANALISIS = "dynapytHooks.branch_analysis.BranchAnalysis"
OUTPUT_DIR = Path( "traces" )

def run_test( test_path ): 
    test_path = Path( test_path )

    OUTPUT_DIR.mkdir( exist_ok = True )
    output = OUTPUT_DIR / f"{ test_path.stem }.json"

    # evita executar traces de execuções anteriores.
    output.unlink(missing_ok=True)

    env = os.environ.copy()
    env["TRACE_OUTPUT"] = str( output.resolve() )

    command = [
        sys.executable,
        "-m",
        "dynapyt.run_analysis",
        "--entry",
        str( test_path ),
        "--analysis",
        ANALISIS
     ]

    subprocess.run(
        command,
        env = env,
        check = True
    )

    if not output.exists():
        raise RuntimeError( f"Trace não gerado: { test_path }" )

    return output

if __name__ == "__main__":

    # tests = [
    #     "tests/test_a.py",
    #     "tests/test_b.py",
    #     "tests/test_c.py",
    #     "tests/test_d.py"
    # ]
    
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "tests",
        nargs="+",
        help="Arquivos de teste que serão analisados"
    )
    args = parser.parse_args()
    for test in args.tests:
        print( f"Executando: { test }", flush = True )
        run_test( test )
        