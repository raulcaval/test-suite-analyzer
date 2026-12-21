import json
from pathlib import Path
from metrics import calculate_metrics
import argparse

"""
Carrega traces de um diretório.
"""
def load_traces( directory ):
    traces = {}

    for path in sorted( Path( directory ).glob( "*.json" ) ):

        with open( path, "r" ) as file:
            events = json.load ( file )

        trace = [ tuple( event ) for event in events ]
        traces [ path.stem ] = trace

    return traces

# traces = {
#     "test_a": [( 1, True )],
#     "test_b": [( 1, True )],
#     "test_c": [( 1, False )]
# }

def equivalent( trace_a, trace_b ):
    return trace_a == trace_b

# print( equivalent( traces["test_a"], traces["test_b"] ) )
# print( equivalent( traces["test_a"], traces["test_c"] ) )

"""
Agrupa testes por caminho de execução (trace) equivalente. 
"""
def group_by_trace ( traces ):
    groups = {}

    for test , trace in traces.items():
        key = tuple( trace )

        if key not in groups:
            groups[ key ] = []
        groups[ key ].append( test )
        
    return groups

"""
Identifica quais grupos de testes possuem caminhos 
de execução equivalentes (traces) e possuem mais de um 
teste no grupo.
"""
def find_redundant_groups( groups ):
    return {
        trace: tests
        for trace, tests in groups.items()
        if len( tests ) > 1
    }


if __name__ == "__main__":

    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--traces-dir",
        default="traces"
    )
    args = parser.parse_args()


    directory = Path( args.traces_dir )

    if not ( directory / ".complete" ).is_file():
        parser.error( "A execução da suíte não foi concluída." )

    traces = load_traces( directory )

    groups = group_by_trace( traces )

    for trace, tests in groups.items():
        print( f"Trace: { trace } ")
        print( f"Tests: { tests } ")

    redundant = find_redundant_groups( groups )

    print("\nGrupos estruturalmente redundantes:")

    for trace, tests in redundant.items():
        print(trace, tests)


    #Metrics
    metrics = calculate_metrics( groups )

    print("\nMétricas da suite de testes:")
    print("Total de testes:", metrics["total_tests"])
    print("Traces distintos:", metrics["unique_traces"])
    print("Grupos redundantes:", metrics["redundant_groups"])
    print("Testes exedentes:", metrics["excess_tests"])

    ratio = metrics["redundancy_ratio"]

    if ratio is not None:
        print(f"Redundância estrutural: {ratio:.2%}" )
    else:
        print("Redundância estrutural: N/A")
