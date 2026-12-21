# Test Suite Analyzer

**Caracterização de suítes de testes unitários por meio de análise dinâmica de programas**

Projeto desenvolvido por Raul Anderson da Silva Cavalcanti para a disciplina IN1080 — Tópicos Avançados em Linguagens de Programação 3 (CIn/UFPE, 2026.2).

## Sobre o projeto

O projeto investiga quais informações sobre a diversidade e as relações estruturais entre testes podem ser obtidas a partir dos caminhos de execução observados. A ferramenta utiliza o DynaPyt para instrumentar programas Python, coletar os traces de cada teste e agrupar testes que apresentam a mesma sequência de decisões.

A análise possui caráter exploratório. A equivalência entre traces não implica equivalência funcional ou igualdade na capacidade de detectar defeitos. As métricas obtidas são descritivas e não representam diretamente a qualidade de uma suíte de testes.

## Requisitos

- Python 3 (os experimentos foram executados em Python 3.14);
- [DynaPyt](https://github.com/sola-st/DynaPyt);
- [Coverage.py](https://coverage.readthedocs.io/), utilizado para a comparação de cobertura;
- Shell Bash ou Zsh (para os exemplos de comandos abaixo).

Os casos de teste são scripts Python executados individualmente pelo runner próprio. A integração com pytest não faz parte do escopo desta versão.

A partir da raiz do repositório, crie e ative um ambiente virtual:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install dynapyt coverage
```

Caso o ambiente virtual já exista, basta ativá-lo. Para verificar as versões instaladas:

```bash
python --version
python -m pip show dynapyt coverage
```

## Componentes principais

| Componente | Responsabilidade |
| --- | --- |
| `dynapytHooks/branch_analysis.py` | Captura e serializa os eventos de fluxo de controle. |
| `runner.py` | Executa os testes individualmente e organiza os traces resultantes. |
| `analyzer.py` | Carrega os traces e agrupa os testes por igualdade das sequências de eventos. |
| `metrics.py` | Calcula as métricas descritivas da suíte. |
| `coverage_baseline.py` | Executa as suítes do benchmark 01 sem a instrumentação do DynaPyt. |
| `coverage_independent.py` | Reutiliza os testes do benchmark 02 sobre o programa original. |
| `coverage/coverage_metrics.py` | Extrai a cobertura de linhas e a cobertura de branches dos relatórios JSON. |
| `mutant_probe.py` | Executa um teste sobre a versão modificada do benchmark 02. |

## Organização do repositório

```text
test-suite-analizer/
├── README.md
├── runner.py
├── analyzer.py
├── metrics.py
├── coverage_baseline.py
├── coverage_independent.py
├── mutant_probe.py
├── dynapytHooks/
│   └── branch_analysis.py
├── example/
│   ├── example.py
│   └── example_instrumented.py
├── tests/
│   ├── test_a.py
│   ├── test_b.py
│   └── test_c.py
├── benchmarks/independent/
│   ├── target.py
│   ├── target_instrumented.py
│   ├── target_mutant.py
│   └── tests/
├── traces/
│   └── reproduction_20261220-202706/
└── coverage/
    ├── coverage_metrics.py
    └── reproduction_20261220-202706/
```

As cópias instrumentadas são acompanhadas pelos arquivos `.orig` e `-dynapyt.json` do DynaPyt. A árvore acima destaca os componentes principais e a reprodução registrada; também existem resultados de execuções anteriores no repositório.

## 1. Preparação da execução

Utilize um diretório distinto para cada execução, evitando que traces antigos sejam misturados aos novos resultados. Os comandos restantes pressupõem que as variáveis a seguir foram definidas na mesma sessão do terminal:

```bash
RUN_ID=$(date +%Y%m%d-%H%M%S)
TRACES="traces/reproduction_$RUN_ID"
COVERAGE_OUT="coverage/reproduction_$RUN_ID"

mkdir -p "$COVERAGE_OUT"
```

O próprio runner cria os diretórios de traces. Não crie previamente os diretórios finais passados em `--output-dir`, pois a ferramenta rejeita diretórios já existentes.

## 2. Instrumentação dos programas

Se as cópias instrumentadas já estiverem funcionando no ambiente atual, esta etapa pode ser pulada.

Em um novo checkout ou quando for necessário refazer a instrumentação, recrie as cópias instrumentadas a partir dos arquivos originais. Se houver artefatos de instrumentação anteriores (como arquivos `.orig` e `-dynapyt.json` gerados junto às cópias), não os reutilize inadvertidamente. Faça a regeneração em uma cópia de trabalho limpa, preservando os códigos originais e os resultados de execuções anteriores. Isso é especialmente importante porque os traces incluem caminhos absolutos.

### Benchmark 01 — Condicional simples

```bash
cp example/example.py example/example_instrumented.py

python -m dynapyt.instrument.instrument \
    --files example/example_instrumented.py \
    --analysis dynapytHooks.branch_analysis.BranchAnalysis
```

### Benchmark 02 — Condicionais independentes

```bash
cp benchmarks/independent/target.py \
    benchmarks/independent/target_instrumented.py

python -m dynapyt.instrument.instrument \
    --files benchmarks/independent/target_instrumented.py \
    --analysis dynapytHooks.branch_analysis.BranchAnalysis
```

Não aplique a instrumentação sobre uma cópia já instrumentada sem restaurá-la a partir do código original.

## 3. Benchmark 01 — Condicional simples

O primeiro benchmark utiliza uma função de classificação de valores, com uma decisão condicional. São comparadas três suítes com diferentes organizações estruturais.

### Suíte A

```bash
python runner.py tests/test_a.py tests/test_c.py \
    --output-dir "$TRACES/benchmark01_a" \
    && python analyzer.py --traces-dir "$TRACES/benchmark01_a"
```

### Suíte B

```bash
python runner.py tests/test_a.py tests/test_b.py tests/test_c.py \
    --output-dir "$TRACES/benchmark01_b" \
    && python analyzer.py --traces-dir "$TRACES/benchmark01_b"
```

### Suíte C

```bash
python runner.py tests/test_a.py tests/test_b.py \
    --output-dir "$TRACES/benchmark01_c" \
    && python analyzer.py --traces-dir "$TRACES/benchmark01_c"
```

### Comparação com Coverage.py

Execute as três suítes sobre o código original:

```bash
for suite in A B C; do
    python -m coverage erase &&
    python -m coverage run --branch \
        --source=example.example \
        coverage_baseline.py "$suite" &&
    python -m coverage json \
        -o "$COVERAGE_OUT/benchmark01_$suite.json" &&
    python coverage/coverage_metrics.py \
        "$COVERAGE_OUT/benchmark01_$suite.json" || break
done
```

### Resultados de referência

| Métrica | Suíte A | Suíte B | Suíte C |
| --- | ---: | ---: | ---: |
| Total de testes | 2 | 3 | 2 |
| Traces distintos | 2 | 2 | 1 |
| Grupos estruturalmente redundantes | 0 | 1 | 1 |
| Testes excedentes | 0 | 1 | 1 |
| Line coverage | 100% | 100% | 75% |
| Branch coverage | 100% | 100% | 50% |
| SRR | 0% | 33,33% | 50% |

## 4. Benchmark 02 — Condicionais independentes

O segundo benchmark possui duas decisões condicionais independentes. São comparadas duas suítes de mesmo tamanho, com diferentes distribuições de testes entre os traces.

### Suíte A

```bash
python runner.py \
    benchmarks/independent/tests/test_{tt_a,tt_b,ff_a,ff_b}.py \
    --output-dir "$TRACES/benchmark02_a" \
    && python analyzer.py --traces-dir "$TRACES/benchmark02_a"
```

### Cobertura da suíte A

```bash
python -m coverage erase &&
python -m coverage run --branch \
    --source=benchmarks.independent.target \
    coverage_independent.py \
    benchmarks/independent/tests/test_{tt_a,tt_b,ff_a,ff_b}.py &&
python -m coverage json -o "$COVERAGE_OUT/benchmark02_a.json" &&
python coverage/coverage_metrics.py "$COVERAGE_OUT/benchmark02_a.json"
```

### Suíte B

```bash
python runner.py \
    benchmarks/independent/tests/test_{tt_a,tf,ft,ff_a}.py \
    --output-dir "$TRACES/benchmark02_b" \
    && python analyzer.py --traces-dir "$TRACES/benchmark02_b"
```

### Cobertura da suíte B

```bash
python -m coverage erase &&
python -m coverage run --branch \
    --source=benchmarks.independent.target \
    coverage_independent.py \
    benchmarks/independent/tests/test_{tt_a,tf,ft,ff_a}.py &&
python -m coverage json -o "$COVERAGE_OUT/benchmark02_b.json" &&
python coverage/coverage_metrics.py "$COVERAGE_OUT/benchmark02_b.json"
```

### Resultados de referência

| Métrica | Suíte A | Suíte B |
| --- | ---: | ---: |
| Total de testes | 4 | 4 |
| Traces distintos | 2 | 4 |
| Grupos estruturalmente redundantes | 2 | 0 |
| Testes excedentes | 2 | 0 |
| Line coverage | 100% | 100% |
| Branch coverage | 100% | 100% |
| SRR | 50% | 0% |

As duas suítes possuem o mesmo tamanho e os mesmos valores de cobertura agregada, mas distribuições distintas de testes entre os caminhos observados.

## 5. Experimento de mutação

O arquivo `benchmarks/independent/target_mutant.py` contém uma alteração controlada na expressão de retorno do benchmark 02:

```diff
- return a + b
+ return a * x + b
```

Os testes `test_tt_a` e `test_tt_b` apresentam traces equivalentes no programa original. O objetivo deste experimento é observar se ambos detectam o defeito introduzido.

### Teste TT_A

```bash
python mutant_probe.py benchmarks/independent/tests/test_tt_a.py
echo $?
```

### Teste TT_B

```bash
python mutant_probe.py benchmarks/independent/tests/test_tt_b.py
echo $?
```

| Teste | Código de saída observado | Resultado |
| --- | ---: | --- |
| `test_tt_a` | 0 | Passou |
| `test_tt_b` | 1 | Falhou (`AssertionError`) |

A falha do segundo teste é intencional. O resultado mostra que testes com traces equivalentes no programa original podem diferir quanto à capacidade de detectar um defeito específico.

O procedimento é um contraexemplo controlado, não uma avaliação abrangente de testes de mutação.

## 6. Consultar os resultados

Os traces e os relatórios de cobertura são persistidos nos seguintes diretórios:

```text
traces/reproduction_<RUN_ID>/
├── benchmark01_a/
├── benchmark01_b/
├── benchmark01_c/
├── benchmark02_a/
└── benchmark02_b/

coverage/reproduction_<RUN_ID>/
├── benchmark01_A.json
├── benchmark01_B.json
├── benchmark01_C.json
├── benchmark02_a.json
└── benchmark02_b.json
```

A reprodução registrada em `20261220-202706` está versionada no repositório. Ela reúne 15 arquivos de trace, cinco marcadores `.complete` e cinco relatórios de cobertura, correspondentes às cinco configurações de suítes descritas neste README. Esses arquivos podem ser consultados sem executar novamente os programas instrumentados.

### Consultar a reprodução versionada

A partir da raiz do repositório:

```bash
SAVED_TRACES=traces/reproduction_20261220-202706
SAVED_COVERAGE=coverage/reproduction_20261220-202706

for suite in benchmark01_a benchmark01_b benchmark01_c benchmark02_a benchmark02_b; do
    echo "=== $suite ==="
    python analyzer.py --traces-dir "$SAVED_TRACES/$suite" || break
done

for report in benchmark01_A benchmark01_B benchmark01_C benchmark02_a benchmark02_b; do
    echo "=== $report ==="
    python coverage/coverage_metrics.py "$SAVED_COVERAGE/$report.json" || break
done
```

Os nomes dos relatórios de cobertura do benchmark 01 terminam em A, B e C maiúsculos, enquanto os diretórios dos traces usam letras minúsculas. Para uma nova execução, utilize o `RUN_ID` definido na seção 1 em vez de reutilizar os diretórios versionados.

Cada diretório de uma suíte concluída contém seus traces em JSON e o marcador `.complete`. O analisador utiliza esse marcador para evitar o processamento de uma execução incompleta. O runner utiliza um diretório `failed/` para separar traces de testes que terminaram com falha, quando disponíveis.

Para repetir apenas o agrupamento e o cálculo das métricas:

```bash
python analyzer.py --traces-dir "$TRACES/benchmark02_a"
```

## Métricas

- **Total de testes:** quantidade de testes analisados.
- **Unique Execution Traces (UET):** quantidade de sequências distintas de eventos observados.
- **Grupos estruturalmente redundantes:** grupos com mais de um teste associado ao mesmo trace.
- **Testes excedentes:** diferença entre o total de testes e a quantidade de traces distintos.
- **Structural Redundancy Ratio (SRR):** proporção de testes excedentes pelo critério de igualdade de traces.

Para uma suíte não vazia:

```text
SRR = (Total de testes - UET) / Total de testes
```

O termo redundância é restrito ao critério estrutural adotado e não representa uma recomendação de remoção de testes.

## Limitações e trabalhos futuros

- A análise considera apenas os eventos de fluxo de controle observados nas execuções instrumentadas.
- Os experimentos foram realizados sobre dois programas pequenos e controlados (16 linhas de código original, contando linhas em branco conforme a contagem de linhas dos arquivos). Os resultados não permitem generalizações para suítes de projetos reais.
- A execução individual de scripts não oferece integração geral com frameworks de testes. A integração com pytest e a avaliação em projetos reais são trabalhos futuros.
- Traces que contêm caminhos absolutos devem ser comparados dentro de uma configuração de instrumentação compatível.
- A igualdade entre traces não implica igualdade dos dados manipulados, dos oráculos ou da capacidade de detectar defeitos.
- Os resultados de referência e os artefatos da execução de reprodução estão disponíveis no repositório.


## Referências

- [DynaPyt — repositório e documentação](https://github.com/sola-st/DynaPyt).
- [Coverage.py — documentação](https://coverage.readthedocs.io/).
