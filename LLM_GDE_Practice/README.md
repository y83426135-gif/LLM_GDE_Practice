# Differential Evolution Parameter Study on Rastrigin Function

This project implements a simple Differential Evolution (DE) algorithm in Python and studies the influence of control parameters on the 30-dimensional Rastrigin function. In addition to fixed-parameter DE, two simple rule-based advisor strategies are tested to explore whether dynamic parameter adjustment can improve optimization performance.

## 1. Project Motivation

Differential Evolution is a classical population-based optimization algorithm. Its performance is strongly affected by two important parameters:

- `F`: mutation factor
- `CR`: crossover rate

In this project, I first implemented a basic DE algorithm, then compared different fixed parameter combinations on the Rastrigin function. After that, I introduced simple rule-based advisors that adjust `F` and `CR` according to recent improvement and population diversity.

The goal of this project is not to build a highly optimized DE variant, but to practice algorithm implementation, experimental comparison, and result analysis.

## 2. Project Structure

```text
LLM_GDE_Practice/
|
├── README.md
├── REPORT.md
├── requirements.txt
|
├── src/
│   ├── my_benchmark.py
│   ├── de_baseline.py
│   ├── rule_advisor.py
│   ├── wild_rule_advisor.py
│   └── plot_results.py
|
└── results/
    ├── diversity_comparison_rastrigin.png
    ├── Parameter_Comparison_of_DE_on_Rastrigin.png
    ├── comparison_de_variants_rastrigin.png
    ├── history_baseline_rastrigin_F=0.3_CR=0.5.npy
    ├── history_rule_advisor_rastrigin.npy
    ├── history_wild_rule_advisor_rastrigin.npy
    └── ...
```

## 3. Files Description

### `src/my_benchmark.py`

Defines benchmark functions used in the experiments, including:

- Sphere function
- Rastrigin function

### `src/de_baseline.py`

Runs fixed-parameter DE experiments on the Rastrigin function. Six parameter combinations are compared:

```text
F=0.3, CR=0.5
F=0.3, CR=0.9
F=0.5, CR=0.5
F=0.5, CR=0.9
F=0.8, CR=0.5
F=0.8, CR=0.9
```

The script saves convergence histories and population diversity histories into the `results/` directory.

### `src/rule_advisor.py`

Implements a conservative rule-based advisor. This advisor monitors recent improvement and population diversity, but mostly keeps the parameters at:

```text
F=0.3, CR=0.5
```

Therefore, its behavior is close to the best fixed-parameter DE.

### `src/wild_rule_advisor.py`

Implements a more active rule-based advisor. When stagnation is detected, it temporarily changes the parameters to encourage escape from local stagnation.

For example, under stagnation it may use:

```text
F=0.5, CR=0.3
```

This strategy is designed to increase search activity while avoiding overly aggressive perturbations.

### `src/plot_results.py`

Generates summary figures from saved `.npy` files.

## 4. How to Run

Install the required packages:

```bash
pip install -r requirements.txt
```

Run fixed-parameter DE experiments:

```bash
python .\src\de_baseline.py
```

Run conservative rule advisor:

```bash
python .\src\rule_advisor.py
```

Run active rule advisor:

```bash
python .\src\wild_rule_advisor.py
```

Generate comparison figures:

```bash
python .\src\plot_results.py
```

## 5. Main Results

### Parameter comparison

The fixed-parameter experiments show that DE performance is sensitive to `F` and `CR`.

![Parameter Comparison](results/Parameter_Comparison_of_DE_on_Rastrigin.png)

Among the tested fixed parameter settings, the best result is achieved by:

```text
F=0.3, CR=0.5
```

### Population diversity comparison

The diversity comparison shows that higher population diversity does not always lead to better optimization performance.

![Diversity Comparison](results/diversity_comparison_rastrigin.png)

For example, `F=0.8, CR=0.9` maintains relatively high diversity, but its final fitness is poor. This suggests that excessive exploration may prevent stable convergence.

### Comparison of DE variants

![DE Variants Comparison](results/comparison_de_variants_rastrigin.png)

The conservative rule advisor almost overlaps with the best fixed-parameter DE. In contrast, the active rule advisor achieves a lower final mean fitness, although its standard deviation is larger.

## 6. Final Performance Summary

| Method                        | Mean Final Fitness |    Std |
| ----------------------------- | -----------------: | -----: |
| Best Fixed DE `F=0.3, CR=0.5` |           120.6496 | 2.6303 |
| Conservative Rule Advisor-DE  |           120.6496 | 2.6303 |
| Active Rule Advisor-DE        |           102.0870 | 9.0323 |

The active rule advisor improves the mean final fitness by about 15.4% compared with the best fixed-parameter DE, but it also increases the variance of the results.

## 7. Conclusion

This project shows that parameter selection has a significant influence on DE performance. A smaller mutation factor and moderate crossover rate are more suitable for the current 30-dimensional Rastrigin setting.

The conservative rule advisor does not improve performance because it behaves almost the same as the best fixed-parameter DE. The active rule advisor improves the average performance by triggering moderate escape attempts during stagnation, but this also introduces larger randomness.

Future work may include testing more benchmark functions, increasing the number of independent runs, and designing more systematic adaptive parameter control strategies.
