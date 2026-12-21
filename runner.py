import os
import subprocess
import sys
from pathlib import Path
import argparse

ANALISIS = "dynapytHooks.branch_analysis.BranchAnalysis"
OUTPUT_DIR = Path( "traces" )

def run_test( test_path, output_dir ): 
    test_path = Path( test_path )

    # OUTPUT_DIR.mkdir( exist_ok = True )
    output = output_dir / f"{test_path.stem}.json"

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

    try:
        subprocess.run(
            command,
            env=env,
            check=True
        )

    except subprocess.CalledProcessError:
        failed_dir = output_dir / "failed"
        failed_dir.mkdir(exist_ok=True)

        if output.exists():
            output.rename(failed_dir / output.name)

        raise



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
    parser.add_argument(
    "--output-dir",
    type=Path,
    required=True,
    help="Diretório de saída dos traces"
)
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=False)

    for test in args.tests:
        print(f"Executando: {test}", flush=True)
        run_test(test, args.output_dir)

    (args.output_dir / ".complete").touch()
    

    # for test in args.tests:
    #     print( f"Executando: { test }", flush = True )
    #     run_test( test )
        