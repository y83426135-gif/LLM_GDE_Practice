# Experiment Report: Differential Evolution Parameter Study on Rastrigin Function

## 1. Experiment Objective

The purpose of this experiment is to implement a basic Differential Evolution (DE) algorithm and analyze how different parameter settings affect its performance on the 30-dimensional Rastrigin function.

In addition to fixed-parameter DE, this experiment also tests two simple rule-based advisor strategies. These advisors adjust the DE parameters according to recent improvement and population diversity.

The main questions are:

1. How do `F` and `CR` affect DE performance on Rastrigin?
2. Does higher population diversity always lead to better optimization?
3. Can a simple dynamic parameter adjustment strategy improve performance?

## 2. Differential Evolution Algorithm

Differential Evolution is a population-based optimization algorithm. Each individual represents a candidate solution. In each generation, DE generates a trial vector through mutation and crossover, then keeps the better one between the trial vector and the original target vector.

The basic mutation strategy used in this project is:

```text
v = x1 + F * (x2 - x3)
```

where `x1`, `x2`, and `x3` are three randomly selected individuals, and `F` is the mutation factor.

After mutation, binomial crossover is applied. The crossover probability is controlled by `CR`.

Finally, the selection step keeps the better solution:

```text
if f(trial) < f(target):
    target = trial
```

## 3. Benchmark Function

The main benchmark function used in this experiment is the Rastrigin function:

```text
f(x) = 10d + sum(x_i^2 - 10 cos(2πx_i))
```

where `d=30`.

The Rastrigin function is highly multimodal. Although its global minimum is 0, it contains many local minima, making it more difficult than simple unimodal functions such as Sphere.

Before running the Rastrigin experiments, Sphere was used to check whether the DE implementation was basically correct. The algorithm could converge well on Sphere, which suggests that the main DE implementation is valid.

## 4. Experimental Settings

This report describes a follow-up practice experiment with a relaxed evaluation budget. The original task used a much smaller evaluation budget, while this version uses a larger budget to better observe convergence behavior and practice experiment analysis.

The main settings are:

```text
dimension = 30
population size = 100
number of independent runs = 5
maximum generations = 500
search range = [-5.12, 5.12]
```

The tested parameter combinations are:

```text
F=0.3, CR=0.5
F=0.3, CR=0.9
F=0.5, CR=0.5
F=0.5, CR=0.9
F=0.8, CR=0.5
F=0.8, CR=0.9
```

For each setting, the experiment records:

- best fitness history
- population diversity history
- final best fitness over 5 independent runs

## 5. Fixed-Parameter DE Results

The fixed-parameter comparison is shown below.

![Parameter Comparison](results/Parameter_Comparison_of_DE_on_Rastrigin.png)

The final results are:

| Parameter Setting | Mean Final Fitness |     Std |
| ----------------- | -----------------: | ------: |
| `F=0.3, CR=0.5`   |           120.6496 |  2.6303 |
| `F=0.3, CR=0.9`   |           123.0745 | 20.5651 |
| `F=0.5, CR=0.5`   |           147.7921 |  2.9485 |
| `F=0.5, CR=0.9`   |           202.4305 | 10.6128 |
| `F=0.8, CR=0.5`   |           225.8529 | 13.4338 |
| `F=0.8, CR=0.9`   |           315.8889 | 26.2205 |

The best fixed-parameter setting is:

```text
F=0.3, CR=0.5
```

This setting achieves the lowest mean final fitness and the smallest standard deviation.

## 6. Population Diversity Analysis

Population diversity is computed by measuring the average standard deviation of the population over all dimensions and normalizing it by the search range.

The diversity comparison is shown below.

![Diversity Comparison](results/diversity_comparison_rastrigin.png)

The results show that high population diversity does not necessarily lead to better optimization performance.

For example, `F=0.8, CR=0.9` maintains high diversity throughout the optimization process, but it produces the worst final result. This indicates that the search is too aggressive and cannot effectively exploit promising regions.

On the other hand, `F=0.3, CR=0.5` has lower diversity in the later stage but achieves the best final result. This suggests that a stable balance between exploration and exploitation is more important than simply maintaining high diversity.

## 7. Rule Advisor-DE Design

Two rule-based advisors are tested.

### 7.1 Conservative Rule Advisor-DE

The conservative advisor monitors recent improvement and diversity, but its parameter adjustment is very conservative. In most cases, it keeps:

```text
F=0.3, CR=0.5
```

Therefore, it behaves almost the same as the best fixed-parameter DE.

### 7.2 Active Rule Advisor-DE

The active advisor makes stronger adjustments when stagnation is detected.

When recent improvement is close to zero and diversity is not extremely low, it temporarily uses:

```text
F=0.5, CR=0.3
```

This setting is intended to slightly increase the mutation strength while keeping the crossover rate low enough to avoid excessive disruption.

When the search becomes productive again, the algorithm returns to the more stable setting:

```text
F=0.3, CR=0.5
```

## 8. Comparison of DE Variants

The comparison of the three DE variants is shown below.

![DE Variants Comparison](results/comparison_de_variants_rastrigin.png)

The final results are:

| Method                        | Mean Final Fitness |    Std |
| ----------------------------- | -----------------: | -----: |
| Best Fixed DE `F=0.3, CR=0.5` |           120.6496 | 2.6303 |
| Conservative Rule Advisor-DE  |           120.6496 | 2.6303 |
| Active Rule Advisor-DE        |           102.0870 | 9.0323 |

The conservative advisor produces the same result as the best fixed DE, because it almost always keeps the same parameters.

The active rule advisor achieves a lower mean final fitness. Compared with the best fixed-parameter DE, the relative improvement is approximately:

```text
(120.6496 - 102.0870) / 120.6496 ≈ 15.4%
```

However, its standard deviation is larger. This means that the active advisor improves the average performance but also increases the randomness of the results.

## 9. Discussion

The experiments suggest several observations.

First, DE is sensitive to parameter settings. The difference between `F=0.3, CR=0.5` and `F=0.8, CR=0.9` is significant.

Second, larger `F` and larger `CR` do not necessarily improve performance. Although they may increase exploration, they can also make the search too unstable.

Third, population diversity should be interpreted carefully. A high diversity value does not always mean that the algorithm is performing well. It may also mean that the population fails to concentrate around promising regions.

Fourth, simple adaptive control can be useful, but the rule design matters. A too conservative rule may have no effect, while a more active rule can improve the average result but may reduce stability.

## 10. Limitations and Future Work

This project is still a preliminary study. There are several limitations:

1. Only one difficult benchmark function, Rastrigin, is mainly tested.
2. Each experiment uses only 5 independent runs, which is not enough for strong statistical conclusions.
3. The rule advisor is manually designed and still simple.
4. The active advisor improves average performance but increases variance.
5. This version does not include the LLM-based advisor required in the original task. The current advisor strategies are manually designed rule-based variants.

Future work may include:

- testing more benchmark functions such as Ackley, Griewank, Rosenbrock, and Schwefel;
- increasing the number of independent runs;
- comparing with standard adaptive DE variants;
- recording the frequency of each advisor mode;
- designing more systematic rules for balancing exploration and exploitation.

## 11. Conclusion

This experiment implements a basic DE algorithm and studies the influence of `F` and `CR` on the 30-dimensional Rastrigin function.

The best fixed-parameter setting among the tested combinations is `F=0.3, CR=0.5`. The conservative rule advisor behaves almost identically to this fixed setting. The active rule advisor improves the mean final fitness from 120.6496 to 102.0870 by introducing moderate escape attempts during stagnation, but it also increases the standard deviation.

Overall, the experiment shows that dynamic parameter adjustment can be helpful, but only when the adjustment rule is designed carefully.
