# test-suite-analyzer


python -m dynapyt.instrument.instrument \
    --files example_instrumented.py \
    --analysis dynapytHooks.branch_analysis.BranchAnalysis


 Percentual de redundancia estrutural de uma suite = subitrair a quantidade de caminhos distintos da quantidade total de testes e dividir pelo total (testes). 