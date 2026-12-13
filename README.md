# test-suite-analyzer

## Quais testes percorrem caminhos equivalentes?

## Qual é o nível de redundância estrutural da suíte de testes?



# Avaliação

## A ferramenta consegue identificar corretamente testes com caminhos de execução equivalentes?

## Suítes com a mesma cobertura de linhas e branches podem apresentar diferentes níveis de redundância estrutural?

## Quais são as limitações da utilização de traces de execução para caracterizar suítes de testes?


### Instrumentação
    python -m dynapyt.instrument.instrument \
        --files example_instrumented.py \
        --analysis dynapytHooks.branch_analysis.BranchAnalysis


## Execução
#### **Automatiza a execução dos testes**.
- python runner.py tests/test_a.py tests/test_b.py tests/test_c.py
#### **Agrupa traces e identifica redundância**
- python analyzer.py


#### exemplo saida:
➜ ✗ ppy runner.py tests/test_a.py tests/test_b.py tests/test_c.py
Executando: tests/test_a.py
Setting coverage for None
Execution trace:  [(1, True)]
Executando: tests/test_b.py
Setting coverage for None
Execution trace:  [(1, True)]
Executando: tests/test_c.py
Setting coverage for None
Execution trace:  [(1, False)]


➜ ✗ ppy analyzer.py                                              
Trace: ((1, True),) 
Tests: ['test_a', 'test_b'] 
Trace: ((1, False),) 
Tests: ['test_c'] 

Grupos estruturalmente redundantes:
((1, True),) ['test_a', 'test_b']

Métricas da suite de testes:
Total de testes: 3
Traces distintos: 2
Grupos redundantes: 1
Testes exedentes: 1
Redundância estrutural: 33.33%