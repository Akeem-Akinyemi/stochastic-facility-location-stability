# Stability of Scenario-Based Stochastic Facility Location: Baseline Computational Investigation

**Author:** Akeem Alabi Akinyemi

**Date:** December 2026

**Research repository:** [stochastic-facility-location-stability](https://github.com/Akeem-Akinyemi/stochastic-facility-location-stability)

**Research status:** Baseline computational investigation completed.

The original experimental design is preserved under the Git tag `protocol-v1`, while the completed baseline investigation and associated exploratory analyses are preserved under `baseline-v1`.

This report documents the mathematical formulation, computational methodology, experimental results, statistical analyses, numerical verification and limitations of the investigation.

The numerical results are supported by the saved experimental records and the validated tables in [report_tables.md](report_tables.md). The reporting implementation was introduced in commit `57b8ee73`.

Alternative scenario-generation and decision-stabilization methods remain subjects of subsequent research.


---

## 1. Summary

Scenario-based stochastic optimization approximates uncertain problem parameters using a finite collection of scenarios. In facility location problems, where the first-stage decisions determine which facilities to open, changes in the sampled scenarios can lead to different facility configurations. However, differences between selected configurations do not necessarily imply substantial differences in their expected economic performance.

This investigation examines the relationship between scenario sample size, structural decision stability, economic performance and the reliability of sampled objective values in a two-stage capacitated stochastic facility location problem.

### 1.1 Mathematical and computational approach

The facility location problem is formulated as a two-stage stochastic mixed-integer linear program. Facility-opening decisions are made before demand is realized, while demand allocation and unmet-demand decisions are determined subsequently for each demand realization.

The expected recourse cost is approximated using sample average approximation (SAA).

Demand uncertainty is represented by a spatially correlated multivariate lognormal distribution, allowing demand levels to vary across geographical zones while accounting for dependence between neighboring locations.

The computational investigation considers three synthetic city instances, each containing 12 candidate facility locations and 40 demand zones.

The experimental design comprises:

- Three synthetic city instances.
- Scenario sample sizes ranging from 10 to 200.
- Fifty independently generated training samples per experimental setting.
- Eleven city-size combinations.
- A total of 550 stochastic mixed-integer optimization runs.
- Independent final evaluation samples containing 10,000 demand scenarios per city.

All 550 optimization runs completed successfully with solver status 0, indicating optimal termination within the specified solver tolerances.

Reference configurations were constructed through enumeration-based screening and subsequent evaluation of the retained candidates on a larger reference sample.

The resulting configurations were compared with deterministic mean-demand and greedy capacity-based benchmarks.

### 1.2 Principal findings

#### Structural decision stability improves with scenario sample size

The proportion of training repetitions selecting the reference configuration increases with scenario sample size in all three cities.

| City seed | Reference selection at $N=10$ | Reference selection at $N=100$ | Reference selection at $N=200$ |
|---:|---:|---:|---:|
| 2024 | 18% | 56% | 80% |
| 2025 | 34% | 66% | — |
| 2026 | 26% | 98% | — |

The number of distinct selected configurations and the mean Hamming distance from the reference configuration also decrease or remain unchanged as the scenario sample size increases.

However, the rate of improvement differs substantially between the three instances. Even at $N=200$, one-fifth of the training repetitions in city 2024 select a configuration other than the reference.

Increasing the scenario sample size therefore improves structural decision stability without necessarily eliminating variation in facility-opening decisions.

#### Economic stability can emerge before structural stability

The central finding of the investigation is that structural decision stability and economic stability are distinct properties.

Different training samples can produce different facility configurations whose estimated expected costs are nevertheless very similar.

In city 2025, at $N=100$, 17 of the 50 training repetitions select a configuration other than the reference. The estimated expected cost difference between the two selected configurations is approximately 0.249 cost units, corresponding to only 0.0043% of the reference cost.

The paired 95% confidence interval for the cost difference is approximately $[-1.70,\,2.20]$ cost units.

Although this comparison does not establish formal economic equivalence, it illustrates how substantial variation in facility-opening decisions can coexist with very small estimated economic differences.

The mean relative excess cost over the reference configuration decreases across the investigated scenario counts in all three cities.

| City seed | Mean relative excess at $N=10$ | Mean relative excess at largest investigated $N$ |
|---:|---:|---:|
| 2024 | 1.063% | 0.159% |
| 2025 | 2.054% | 0.0015% |
| 2026 | 2.742% | 0.036% |

These findings demonstrate the importance of examining the economic consequences of structural instability rather than assessing solution reliability solely through the consistency of facility-opening decisions.

#### Small scenario samples produce optimistic objective estimates

The optimal objective value obtained from a sampled optimization problem can underestimate the expected total cost of its selected facility configuration.

At $N=10$, the observed mean differences between independently evaluated realized costs and optimal training objective values are positive in all three cities.

Expressed as percentages of the corresponding reference costs, these mean optimism gaps are approximately:

| City seed | Mean optimism gap at $N=10$ |
|---:|---:|
| 2024 | 5.00% |
| 2025 | 3.61% |
| 2026 | 4.84% |

The corresponding bootstrap confidence intervals exclude zero in all three cities.

The mean optimism gaps generally decrease as the scenario sample size increases, although the observed reductions are not strictly monotonic.

The standard deviation of the optimal training objective also decreases with scenario sample size. Its observed behavior is broadly consistent with inverse square-root scaling, without establishing a formal convergence rate.

These results emphasize the importance of independent out-of-sample evaluation when assessing the quality of scenario-based optimization solutions.

#### Favorable typical performance can coexist with unfavorable outcomes

The observed median relative excess cost remained below the pre-specified threshold of 2% at every experimental setting. However, for city 2026 at $N=10$, the bootstrap confidence interval for the median extended above 2% (see Section 10.3). The observed medians therefore support the descriptive hypothesis, although the available evidence does not establish that the underlying median lies below 2% at every setting.

Nevertheless, small scenario samples occasionally produce configurations with substantially higher estimated expected costs.

At $N=10$, the empirical upper-tail performance is as follows.

| City seed | 95th percentile of relative excess | Maximum observed relative excess |
|---:|---:|---:|
| 2024 | 1.39% | 8.11% |
| 2025 | 7.43% | 9.34% |
| 2026 | 6.32% | 6.97% |

These results show that favorable mean or median economic performance alone does not fully characterize the reliability of a scenario-generation procedure.

The possibility of selecting relatively expensive configurations remains relevant, particularly when facility-opening decisions involve substantial investment or are difficult to reverse.

#### Explicit representation of demand uncertainty provides economic benefits

The reference configurations obtained through scenario-based stochastic optimization have lower estimated expected total costs than both the mean-demand and greedy benchmark configurations in all three cities.

| City seed | Mean-demand benchmark excess | Greedy benchmark excess |
|---:|---:|---:|
| 2024 | 10.43% | 17.25% |
| 2025 | 10.11% | 23.30% |
| 2026 | 6.32% | 13.74% |

The average estimated realized cost of the scenario-based configurations is also lower than the estimated cost of either benchmark at every investigated scenario count.

These comparisons provide evidence of the economic benefits of explicitly representing demand uncertainty in the investigated facility location instances.

They do not establish that every individual scenario-based configuration outperforms the benchmarks or that the reference configurations are globally optimal.

### 1.3 Research contribution

The contribution of this investigation is a systematic computational examination of the effects of finite scenario samples on stochastic facility location decisions.

The analysis distinguishes three related but different aspects of solution reliability:

- **Structural decision stability:** the consistency of selected facility configurations across independently generated training samples.
- **Economic stability:** the variation in the estimated expected total costs of the selected configurations.
- **Objective-value reliability:** the agreement between the optimal training objective and independently estimated expected total cost.

By examining these properties jointly, the investigation identifies circumstances in which facility-opening decisions remain variable even though their estimated economic performance is already relatively stable.

It also demonstrates why the assessment of scenario-based optimization methods should extend beyond optimal training objective values and average out-of-sample costs.

The computational framework developed for the investigation combines mathematical optimization, controlled demand generation, repeated computational experiments, independent evaluation, statistical analysis and automated numerical verification.

The original experimental design was preserved through version control before the main experiments. Subsequent methodological additions and deviations are documented separately.

The completed baseline investigation is preserved under the Git tag `baseline-v1`. The numerical tables supporting this report are generated from the saved experimental results using a validated reporting implementation.

### 1.4 Scope and limitations

The findings are conditional on the three synthetic facility location instances, the specified spatially correlated demand model and the investigated scenario sample sizes.

The reference configurations are the best configurations identified through the implemented screening and refinement procedure. They are not certified global optima of the underlying expected-cost problems.

The statistical summaries are based on 50 training repetitions per experimental setting and finite final evaluation samples.

The additional paired comparison selection, reference-selection trend tests, adjacent proportion comparisons and optimism-gap comparison were introduced after the main results had been examined. Their findings are therefore interpreted as exploratory.

The investigation does not establish universal convergence rates, general scenario sample size requirements or the superiority of a particular scenario-generation method across arbitrary stochastic facility location problems.

### 1.5 Direction of subsequent research

The completed investigation establishes a documented baseline for examining alternative scenario-generation and decision-stabilization methods.

Subsequent research will investigate whether alternative sampling procedures, scenario reduction, consensus-based decisions, regularization and risk-averse optimization can improve solution reliability at comparable computational effort.

Particular attention will be given to the relationship between structural decision stability, expected-cost performance and unfavorable economic outcomes.

The objective is to determine not only whether more consistent facility configurations can be obtained, but also whether that consistency is economically valuable and what computational or economic trade-offs it introduces.

The effectiveness of these proposed methods remains to be investigated.

---

## 2. Motivation and objectives

Facility location under uncertain demand involves deciding which facilities to open before demand at individual locations is known. In a two-stage stochastic programming formulation, facility-opening decisions are made in the first stage, while demand allocation takes place in the second stage after uncertainty is resolved. The objective is to minimize the sum of facility-opening costs and expected operating costs.

When the expectation cannot be evaluated directly, sample average approximation (SAA) provides a means of approximating it using a finite sample of demand scenarios. The resulting optimization problem depends on the sampled scenarios, and different samples drawn from the same distribution may produce different facility configurations and objective values.

This dependence is particularly relevant to facility location because the first-stage decisions are discrete. Small changes in the estimated costs of competing configurations may change which facilities are selected, even when those configurations have similar expected costs. Variability in facility selection, therefore, does not necessarily imply substantial variability in economic performance.

Increasing the number of scenarios generally improves the estimation of expected costs for a fixed facility configuration. However, it also increases the size of the optimization problem. Understanding how decision stability and solution quality change with scenario sample size is important when assessing whether the additional computational effort is justified.

The baseline investigation addresses four questions:

1. How does scenario sample size affect the frequency of selecting the reference configuration, the number of distinct configurations obtained and their distance from the reference plan?

2. To what extent do differences in facility selection translate into differences in estimated out-of-sample costs?

3. How does the discrepancy between the objective value obtained from the training sample and the cost estimated on an independent evaluation sample change as the number of training scenarios increases?

4. How consistent are these observations across different synthetic city instances, and how do the resulting solutions compare with deterministic mean-demand and greedy benchmark plans?

A central distinction in this investigation is between structural and economic stability. Structural stability concerns the reproducibility of facility-opening decisions across independently generated training samples. Economic stability concerns the variability and quality of the corresponding out-of-sample costs. A facility configuration may be sensitive to the choice of training scenarios without being substantially inferior in economic terms. Examining both aspects makes it possible to assess whether changes in facility selection have meaningful cost implications.

The broader objective of the project is to investigate whether alternative scenario-generation and decision-stabilization methods can improve solution reliability without imposing excessive economic or computational costs. Before assessing these methods, it is necessary to understand the behaviour of the conventional SAA formulation under repeated sampling. The present investigation establishes that computational baseline.
---

## 3. Mathematical problem formulation

The problem considered in this study is a capacitated facility location problem under uncertain demand. A set of candidate facility locations and demand zones is given. The decision maker must determine which facilities to open before demand is realized. Once demand becomes known, it is allocated to the open facilities, subject to their available capacities. Unmet demand incurs a penalty.

The problem is formulated as a two-stage stochastic mixed-integer linear program.

### 3.1 Sets, parameters and decision variables

Let $I$ denote the set of candidate facility locations and $J$ the set of demand zones.

| Notation | Description |
|---|---|
| $I$ | Set of candidate facility locations |
| $J$ | Set of demand zones |
| $f_i$ | Fixed cost of opening facility $i$ |
| $K_i$ | Capacity of facility $i$ |
| $c_{ij}$ | Cost of serving one unit of demand from facility $i$ to zone $j$ |
| $\pi$ | Penalty per unit of unmet demand |
| $D_j$ | Random demand in zone $j$ |
| $\boldsymbol{D}$ | Random demand vector $(D_j)_{j\in J}$ |
| $\boldsymbol{d}$ | A realization of the demand vector |
| $N$ | Number of sampled demand scenarios |

The first-stage decision variable is defined as


```math
y_i =
\begin{cases}
1, & \text{if facility } i \text{ is opened},\\
0, & \text{otherwise}.
\end{cases}
```


The first-stage decision vector is therefore


```math
\boldsymbol{y}\in\{0,1\}^{|I|}.
```


For a given realization of demand, the second-stage decision variables are

- $x_{ij}\geq 0$: quantity of demand in zone $j$ served by facility $i$;
- $u_j\geq 0$: quantity of unmet demand in zone $j$.

The facility-opening decisions are made before demand is observed, whereas the allocation and unmet-demand decisions depend on the realized demand.

### 3.2 Second-stage recourse problem

For a fixed facility configuration $\boldsymbol{y}$ and a demand realization $\boldsymbol{d}$, the minimum operating cost is defined by the recourse function


```math
Q(\boldsymbol{y},\boldsymbol{d})
=
\min_{\boldsymbol{x},\boldsymbol{u}}
\left\{
\sum_{i\in I}\sum_{j\in J}c_{ij}x_{ij}
+
\pi\sum_{j\in J}u_j
\right\},
```


subject to


```math
\sum_{i\in I}x_{ij}+u_j=d_j,
\qquad j\in J,
```



```math
\sum_{j\in J}x_{ij}\leq K_i y_i,
\qquad i\in I,
```



```math
x_{ij}\geq 0,
\qquad i\in I,\ j\in J,
```



```math
u_j\geq 0,
\qquad j\in J.
```


The demand-balance constraints require every unit of realized demand to be either served by a facility or recorded as unmet demand.

The capacity constraints limit the total quantity served by each facility. If $y_i=0$, the available capacity of facility $i$ is zero, preventing demand from being allocated to that facility.

The recourse function accounts for transportation costs associated with served demand and penalty costs associated with unmet demand.

### 3.3 Original stochastic optimization problem

The objective of the original stochastic problem is to minimize the sum of facility-opening costs and expected second-stage operating costs:


```math
\min_{\boldsymbol{y}\in\{0,1\}^{|I|}}
F(\boldsymbol{y}),
```


where


```math
F(\boldsymbol{y})
=
\sum_{i\in I}f_i y_i
+
\mathbb{E}_{\boldsymbol{D}}
\left[Q(\boldsymbol{y},\boldsymbol{D})\right].
```


The first term is deterministic once the facility configuration has been selected. The second term accounts for the operating costs arising under different demand realizations.

Although the demand distribution is known in the synthetic instances considered here, evaluating the expected recourse cost directly is generally difficult. The recourse cost depends on the joint realization of demand across all zones and on the capacity restrictions imposed by the selected facility configuration.

The expectation is therefore approximated using sampled demand scenarios.

### 3.4 Sample-average approximation

Let


```math
\boldsymbol{d}^{(1)},\ldots,\boldsymbol{d}^{(N)}
```


be independent realizations drawn from the specified joint demand distribution.

The expected recourse cost is approximated by


```math
\mathbb{E}_{\boldsymbol{D}}
\left[Q(\boldsymbol{y},\boldsymbol{D})\right]
\approx
\frac{1}{N}
\sum_{s=1}^{N}
Q(\boldsymbol{y},\boldsymbol{d}^{(s)}).
```


The resulting sample-average approximation (SAA) problem is


```math
\min_{\boldsymbol{y}\in\{0,1\}^{|I|}}
\widehat{F}_N(\boldsymbol{y}),
```


where


```math
\widehat{F}_N(\boldsymbol{y})
=
\sum_{i\in I}f_i y_i
+
\frac{1}{N}
\sum_{s=1}^{N}
Q(\boldsymbol{y},\boldsymbol{d}^{(s)}).
```


Each sampled scenario receives equal weight $1/N$. The facility configuration is common to all scenarios, while each scenario has its own second-stage allocation and unmet-demand decisions.

For a given training sample, let


```math
\widehat{\boldsymbol{y}}_N
\in
\mathop{\mathrm{arg\,min}}\limits_{\boldsymbol{y}\in\{0,1\}^{|I|}}
\widehat{F}_N(\boldsymbol{y})
```


denote an optimal facility configuration, and let


```math
\widehat{v}_N
=
\widehat{F}_N(\widehat{\boldsymbol{y}}_N)
```


denote the corresponding optimal objective value.

Both the selected configuration and its objective value depend on the sampled scenarios. Their variation across independently generated training samples is the subject of the computational investigation.

### 3.5 Deterministic equivalent formulation

Let $S=\{1,\ldots,N\}$ be the set of sampled scenarios, and let $d_{js}$ denote the demand in zone $j$ under scenario $s$.

Introducing scenario-specific second-stage variables $x_{ijs}$ and $u_{js}$ gives the deterministic equivalent of the SAA problem:


```math
\min_{\boldsymbol{y},\boldsymbol{x},\boldsymbol{u}}
\left\{
\sum_{i\in I}f_i y_i
+
\frac{1}{N}
\sum_{s\in S}
\left(
\sum_{i\in I}\sum_{j\in J}c_{ij}x_{ijs}
+
\pi\sum_{j\in J}u_{js}
\right)
\right\}
```


subject to


```math
\sum_{i\in I}x_{ijs}+u_{js}=d_{js},
\qquad j\in J,\ s\in S,
```



```math
\sum_{j\in J}x_{ijs}\leq K_i y_i,
\qquad i\in I,\ s\in S,
```



```math
y_i\in\{0,1\},
\qquad i\in I,
```



```math
x_{ijs}\geq 0,
\qquad i\in I,\ j\in J,\ s\in S,
```



```math
u_{js}\geq 0,
\qquad j\in J,\ s\in S.
```


The facility-opening cost is incurred once, while the operating costs are averaged across the sampled scenarios.

The absence of a scenario index on $y_i$ ensures that the same facility configuration is used in every scenario. This enforces the nonanticipativity of the first-stage decisions.

### 3.6 Relatively complete recourse

The inclusion of unmet-demand variables ensures that the model has relatively complete recourse.

For any first-stage configuration $\boldsymbol{y}\in\{0,1\}^{|I|}$ and any nonnegative demand realization $\boldsymbol{d}$, consider the second-stage solution


```math
x_{ij}=0,
\qquad i\in I,\ j\in J,
```



```math
u_j=d_j,
\qquad j\in J.
```


The demand-balance constraints are satisfied because


```math
\sum_{i\in I}x_{ij}+u_j=d_j.
```


The capacity constraints are also satisfied because


```math
\sum_{j\in J}x_{ij}=0\leq K_i y_i.
```


Since demand is nonnegative, the nonnegativity constraints hold as well.

Thus, a feasible second-stage solution exists for every feasible first-stage configuration and every demand realization in the support of the demand distribution. Insufficient facility capacity does not make the problem infeasible; it results in unmet demand and the associated penalty cost.

Given the nonnegative transportation and penalty costs used in this study, the feasible solution above also provides the bound


```math
0\leq Q(\boldsymbol{y},\boldsymbol{d})
\leq
\pi\sum_{j\in J}d_j.
```


Taking expectations gives


```math
0\leq
\mathbb{E}_{\boldsymbol{D}}
\left[Q(\boldsymbol{y},\boldsymbol{D})\right]
\leq
\pi\sum_{j\in J}\mathbb{E}[D_j]
<\infty.
```


The final inequality follows from the finite means of the lognormal demand variables. Hence, the expected recourse cost is finite for every facility configuration.

### 3.7 Model dimensions and computational structure

Let $m=|I|$ and $n=|J|$.

For $N$ demand scenarios, the deterministic equivalent contains:

- $m$ binary facility-opening variables;
- $mnN$ continuous allocation variables;
- $nN$ continuous unmet-demand variables;
- $nN$ demand-balance constraints;
- $mN$ facility-capacity constraints.

The total number of decision variables is


```math
m+(mn+n)N,
```


and the number of linear constraints, excluding variable bounds and integrality restrictions, is


```math
(m+n)N.
```


For the instances considered in this study, $m=12$ and $n=40$. Consequently, the model contains


```math
12+520N
```


decision variables and


```math
52N
```


linear constraints.

| Number of scenarios | Binary variables | Continuous variables | Total variables | Linear constraints |
|---:|---:|---:|---:|---:|
| 10 | 12 | 5,200 | 5,212 | 520 |
| 20 | 12 | 10,400 | 10,412 | 1,040 |
| 50 | 12 | 26,000 | 26,012 | 2,600 |
| 100 | 12 | 52,000 | 52,012 | 5,200 |
| 200 | 12 | 104,000 | 104,012 | 10,400 |

Increasing the number of scenarios leaves the number of binary variables unchanged but increases the number of continuous variables and constraints linearly. This growth motivates the use of sparse constraint matrices in the computational implementation. Linear growth in model dimensions, however, does not imply linear growth in solution time.

For a fixed facility configuration, the second-stage problems are separable across scenarios. Consequently, the cost of a selected configuration can be evaluated on additional demand scenarios without solving another mixed-integer facility location problem.

This separation between optimization and evaluation is used throughout the experimental framework: facility configurations are selected using training scenarios and subsequently evaluated on a separate, substantially larger demand sample.

The deterministic equivalent is implemented in Python using sparse constraint matrices and solved with HiGHS through SciPy. Additional formulation details and small-instance verification examples are provided in [model_notes.md](model_notes.md).
---

## 4. Synthetic cities and demand model

The computational investigation uses synthetic city instances to study the effects of scenario sampling under a controlled demand distribution. Unlike an empirical setting, where the underlying distribution is generally unknown, this construction allows training and evaluation scenarios to be generated from the same specified probability model.

The city generator determines the geographical layout, facility capacities, opening costs, transportation costs and mean demand at each zone. The demand model then introduces uncertainty around these mean demand values.

### 4.1 Geographical structure

Each city consists of 12 candidate facility locations and 40 demand zones distributed within a square of side length 10 km.

Let


```math
\boldsymbol{a}_i\in[0,10]^2,
\qquad i\in I,
```


denote the coordinates of candidate facility $i$, and let


```math
\boldsymbol{b}_j\in[0,10]^2,
\qquad j\in J,
```


denote the coordinates of demand zone $j$.

The coordinates are sampled uniformly within the square. Its geographical centre is


```math
\boldsymbol{o}=(5,5).
```


Distances between facilities and demand zones are measured using the Euclidean norm:


```math
r_{ij}
=
\|\boldsymbol{a}_i-\boldsymbol{b}_j\|_2.
```


The geographical layout remains fixed across all optimization runs belonging to the same city. Consequently, changes in the selected facility configuration within a city arise from changes in the sampled demand scenarios rather than changes in the underlying geographical or economic parameters.

### 4.2 Spatial distribution of mean demand

The mean demand at zone $j$ is denoted by


```math
m_j=\mathbb{E}[D_j].
```


Mean demand is generated according to


```math
m_j
=
5+20\exp\left(
-\frac{\|\boldsymbol{b}_j-\boldsymbol{o}\|_2}{10/3}
\right).
```


This specification produces higher mean demand near the city centre and lower mean demand towards the outskirts.

At the centre, the mean demand is


```math
m_j=5+20=25.
```


As the distance from the centre increases, the exponential component decreases.

The resulting spatial variation in mean demand introduces a geographical structure into the facility location problem. Central locations may provide access to areas of higher demand, although their opening costs may also be higher.

The demand values are expressed in synthetic demand units rather than calibrated quantities from an actual city.

### 4.3 Facility capacities and opening costs

Facility capacities are obtained by rounding uniform random draws between 80 and 160:


```math
K_i=\mathrm{round}(V_i),
\qquad
V_i\sim\mathcal{U}(80,160).
```


The opening cost of facility $i$ depends on its capacity and geographical location.

Define the location-dependent land factor as


```math
\ell_i
=
1+0.5\exp\left(
-\frac{\|\boldsymbol{a}_i-\boldsymbol{o}\|_2}{10/3}
\right).
```


The opening cost is then generated as


```math
f_i
=
\mathrm{round}
\left[
(300+3K_i)\ell_i+\varepsilon_i
\right],
```


where


```math
\varepsilon_i\sim\mathcal{U}(-50,50).
```


The capacity-dependent component reflects the assumption that larger facilities are generally more expensive to establish. The land factor increases the opening cost of facilities located near the city centre, while the random component introduces additional variation between candidate sites.

This construction creates a trade-off between opening costs, available capacity and proximity to demand zones. A centrally located facility may reduce transportation costs but incur a higher fixed opening cost.

### 4.4 Transportation costs and unmet-demand penalty

The unit transportation cost between facility $i$ and demand zone $j$ is proportional to their Euclidean distance:


```math
c_{ij}
=
2\|\boldsymbol{a}_i-\boldsymbol{b}_j\|_2.
```


The transportation cost coefficient is therefore 2 cost units per unit of demand per kilometre.

The penalty for each unit of unmet demand is fixed at


```math
\pi=40.
```


The maximum possible distance between two points in the city is the length of the diagonal of the square:


```math
r_{\max}
=
\sqrt{10^2+10^2}
=
10\sqrt{2}.
```


Consequently,


```math
c_{ij}
\leq
20\sqrt{2}
\approx 28.28
<
40=\pi.
```


Serving a unit of demand is therefore less expensive than leaving it unmet whenever suitable unused facility capacity is available.

This does not imply that all facilities should be opened or that all demand will be served in every scenario. Additional facilities incur fixed opening costs, and the total demand in a scenario may exceed the capacity of the selected facilities.

The optimization model must balance these competing costs when determining the facility configuration.

All monetary quantities are expressed in synthetic cost units.

### 4.5 Lognormal demand distribution

Demand in each zone is modelled using a lognormal distribution. This ensures positive demand values while allowing for asymmetric fluctuations and occasional high-demand realizations.

For zone $j$, let


```math
D_j=\exp(\mu_j+\sigma Z_j),
```


where $Z_j$ is marginally standard normal.

The parameters $\mu_j$ and $\sigma$ are chosen so that the mean demand equals the value specified by the city generator and the coefficient of variation is constant across all zones.

For a lognormal random variable,


```math
\mathbb{E}[D_j]
=
\exp\left(\mu_j+\frac{\sigma^2}{2}\right),
```


and


```math
\mathrm{Var}(D_j)
=
\left(\exp(\sigma^2)-1\right)
\exp(2\mu_j+\sigma^2).
```


The coefficient of variation is defined as


```math
\mathrm{CV}
=
\frac{\sqrt{\mathrm{Var}(D_j)}}
{\mathbb{E}[D_j]}.
```


Substituting the lognormal moments gives


```math
\mathrm{CV}^2
=
\exp(\sigma^2)-1.
```


The lognormal variance parameter is therefore


```math
\sigma^2
=
\log(1+\mathrm{CV}^2).
```


To obtain the required mean $m_j$, the location parameter is set to


```math
\mu_j
=
\log(m_j)-\frac{\sigma^2}{2}.
```


The coefficient of variation is fixed at


```math
\mathrm{CV}=0.4.
```


Hence,


```math
\sigma^2=\log(1.16),
```


and


```math
\sigma=\sqrt{\log(1.16)}
\approx 0.3853.
```


Under this parameterization,


```math
\mathbb{E}[D_j]=m_j
```


and


```math
\mathrm{SD}(D_j)=0.4m_j.
```


Zones with higher mean demand therefore also have greater absolute demand variability, while their relative variability remains the same.

### 4.6 Spatial dependence between demand zones

Demand fluctuations are not assumed to be independent across zones. Nearby zones may experience similar demand conditions, resulting in simultaneous increases or decreases in demand.

Spatial dependence is introduced through the underlying Gaussian random vector


```math
\boldsymbol{Z}
=
(Z_1,\ldots,Z_{|J|})^\top
\sim
\mathcal{N}(\boldsymbol{0},R),
```


where $R$ is the correlation matrix.

Let


```math
h_{jk}
=
\|\boldsymbol{b}_j-\boldsymbol{b}_k\|_2
```


denote the distance between demand zones $j$ and $k$.

The correlation matrix is defined using an exponential spatial correlation function:


```math
R_{jk}
=
\exp\left(-\frac{h_{jk}}{\lambda}\right),
```


where $\lambda$ is the spatial correlation length.

The correlation length is fixed at


```math
\lambda=3\text{ km}.
```


The correlation decreases with distance. At a separation of 3 km, for example,


```math
R_{jk}
=
\exp(-1)
\approx 0.368.
```


At a separation of 6 km,


```math
R_{jk}
=
\exp(-2)
\approx 0.135.
```


An important distinction is that $R$ describes the correlation of the underlying Gaussian variables and, equivalently, the correlation of log-demand:


```math
\mathrm{Corr}(\log D_j,\log D_k)
=
R_{jk}.
```


The correlation between the demand variables themselves is not exactly equal to $R_{jk}$ because of the nonlinear exponential transformation.

For the specified lognormal model,


```math
\mathrm{Cov}(D_j,D_k)
=
m_jm_k
\left[
\exp(\sigma^2R_{jk})-1
\right].
```


Since


```math
\mathrm{SD}(D_j)=m_j\mathrm{CV},
```


the demand correlation is


```math
\mathrm{Corr}(D_j,D_k)
=
\frac{\exp(\sigma^2R_{jk})-1}
{\exp(\sigma^2)-1}.
```


At a separation of 3 km, the correlation between the underlying Gaussian variables is approximately 0.368, while the corresponding correlation between the demand variables is approximately 0.351.

This distinction is relevant when interpreting the dependence structure of the generated scenarios.

### 4.7 Generation of demand scenarios

Demand scenarios are generated using the Cholesky factorization of the spatial correlation matrix.

For the ideal correlation model, let


```math
R=LL^\top,
```


where $L$ is a lower triangular matrix.

Generate a vector of independent standard normal random variables,


```math
\boldsymbol{\xi}
\sim
\mathcal{N}(\boldsymbol{0},I_{|J|}),
```


where $I_{|J|}$ denotes the identity matrix of dimension $|J|$.

The transformation


```math
\boldsymbol{Z}=L\boldsymbol{\xi}
```


produces a Gaussian vector with the required covariance structure, since


```math
\mathbb{E}[\boldsymbol{Z}]
=
\boldsymbol{0}
```


and


```math
\mathrm{Cov}(\boldsymbol{Z})
=
L I_{|J|}L^\top
=
R.
```


The corresponding demand vector is obtained by applying the lognormal transformation componentwise:


```math
D_j=\exp(\mu_j+\sigma Z_j),
\qquad j\in J.
```


A demand scenario is therefore a complete realization of demand across all 40 zones:


```math
\boldsymbol{d}^{(s)}
=
(d_{1s},\ldots,d_{|J|s})^\top.
```


Repeating this procedure $N$ times produces the scenario sample used in the SAA formulation.

The scenarios are generated independently of one another, while demand values within each scenario retain their spatial dependence.

In the implementation, a small diagonal perturbation is added before computing the Cholesky factorization:


```math
R_{\varepsilon}
=
R+10^{-8}I_{|J|}.
```


This is a numerical safeguard against factorization difficulties. It increases the diagonal entries by $10^{-8}$ and therefore introduces a negligible perturbation to the intended marginal moments and correlation structure. The analytical expressions in this section refer to the unperturbed model.

The demand-generation procedure is implemented in `src/demand.py`.

### 4.8 Aggregate demand variability

Spatial dependence affects not only the relationship between individual demand zones but also the variability of total demand.

Define the total demand in the city as


```math
T=\sum_{j\in J}D_j.
```


Its expected value is


```math
\mathbb{E}[T]
=
\sum_{j\in J}m_j.
```


Its variance is


```math
\mathrm{Var}(T)
=
\sum_{j\in J}\mathrm{Var}(D_j)
+
2\sum_{j<k}\mathrm{Cov}(D_j,D_k).
```


Using the covariance expression for the lognormal model gives


```math
\mathrm{Var}(T)
=
\sum_{j\in J}\sum_{k\in J}
m_jm_k
\left[
\exp(\sigma^2R_{jk})-1
\right].
```


The standard deviation of total demand is therefore


```math
\mathrm{SD}(T)
=
\sqrt{
\sum_{j\in J}\sum_{k\in J}
m_jm_k
\left[
\exp(\sigma^2R_{jk})-1
\right]
}.
```


If demand were independent across zones, the covariance terms for distinct zones would vanish. The standard deviation of total demand would then reduce to


```math
\mathrm{SD}_{\mathrm{ind}}(T)
=
\mathrm{CV}
\sqrt{\sum_{j\in J}m_j^2}.
```


For city 2024, the demand-model verification produced the following results:

| Demand model or calculation | Standard deviation of total demand |
|---|---:|
| Spatially correlated demand, simulation | 108.0 |
| Spatially correlated demand, analytical calculation | 108.0 |
| Independent demand, analytical calculation | 32.1 |

The simulated and analytical standard deviations agree to the reported precision. The standard deviation under spatial dependence is approximately 3.36 times that obtained under independence.

The difference arises from the positive covariance terms between demand zones. When demand increases simultaneously across several zones, the resulting fluctuations in total demand are greater than they would be under independence.

This is relevant to capacitated facility location because aggregate demand variability influences the likelihood that the capacity of a selected facility configuration will be insufficient.

The comparison above verifies an important property of the demand generator. It is not a comparison of the optimization performance of independent and spatially correlated scenario-generation methods; that investigation remains outside the scope of the present report.

### 4.9 City instances and parameter selection

Three synthetic city instances are used in the reported investigation. Each is generated using the same construction procedure but a different random seed.

| City seed | Role | Number of training scenarios |
|---:|---|---|
| 2024 | Main investigation | 10, 20, 50, 100, 200 |
| 2025 | Robustness investigation | 10, 50, 100 |
| 2026 | Robustness investigation | 10, 50, 100 |

A separate pilot city, generated with seed 1, was used for initial calibration and computational checks. The pilot solution opened four facilities and had approximately 2.4% unmet demand.

These results satisfied the recorded pilot acceptance criteria of opening between three and eight facilities and maintaining unmet demand below approximately 5%. The timing of the original acceptance criteria is documented retrospectively and cannot be independently established from the repository history.

The city and demand parameters were subsequently fixed in the version-controlled experimental protocol before the main computational investigation.

The common parameters are summarized below.

| Parameter | Value |
|---|---:|
| Geographical area | 10 km × 10 km |
| Number of candidate facilities | 12 |
| Number of demand zones | 40 |
| Facility capacity range | 80–160 |
| Transportation cost coefficient | 2 |
| Unmet-demand penalty | 40 |
| Marginal demand distribution | Lognormal |
| Demand coefficient of variation | 0.4 |
| Log-demand correlation length | 3 km |
| Cholesky diagonal perturbation | $10^{-8}$ |

The use of three city instances allows the observed relationships between scenario sample size, facility-selection stability and out-of-sample cost to be examined under different geographical and economic configurations.

However, these instances share the same underlying construction and demand model. The robustness investigation therefore assesses sensitivity to different realizations of the synthetic city generator rather than establishing generality across arbitrary facility location problems.

The city-generation and demand-generation procedures are implemented in `src/city.py` and `src/demand.py`, respectively. The fixed experimental settings are documented in [protocol.md](protocol.md).

---

## 5. Experimental design

The experiments are designed to investigate how the number and realization of sampled demand scenarios affect facility-selection decisions, objective-value estimates and out-of-sample performance.

Within each city, the geographical layout, facility capacities, opening costs, transportation costs and underlying demand distribution remain fixed. The factors varied across optimization runs are the number of training scenarios and the particular demand realizations included in the training sample.

This design isolates the effects of sampling variability under a specified demand distribution.

### 5.1 Experimental protocol

The experimental design was documented and frozen on 14 November 2026 under the Git tag `protocol-v1`, before the main-city experiments were conducted.

The protocol specifies:

- The city-generation and demand-generation parameters.
- The city instances and scenario sample sizes.
- The number of independent training repetitions.
- The construction of reference and benchmark plans.
- The separation of training, development, reference and final evaluation samples.
- The solver settings and treatment of unsuccessful runs.
- The performance metrics and statistical reporting procedures.
- The research hypotheses.

Fixing these elements before conducting the main experiments reduces the opportunity to adjust the experimental design in response to observed results.

The protocol is preserved in the repository's version history. It constitutes a version-controlled experimental design rather than an externally registered research protocol.

Subsequent implementation changes, computational deviations and additional exploratory analyses are documented in [deviations.md](deviations.md).

### 5.2 Scenario sample sizes and repetitions

The main investigation is conducted using city 2024, with five scenario sample sizes:


```math
N\in\{10,20,50,100,200\}.
```


For each value of $N$, 50 independently generated training samples are used. Each training sample defines a separate SAA problem.

Two additional cities, generated using seeds 2025 and 2026, are investigated at three common scenario sample sizes:


```math
N\in\{10,50,100\}.
```


Each scenario count again uses 50 independent training repetitions.

The complete experimental design is summarized below.

| City seed | Scenario sample sizes | Repetitions per size | Optimization runs |
|---:|---|---:|---:|
| 2024 | 10, 20, 50, 100, 200 | 50 | 250 |
| 2025 | 10, 50, 100 | 50 | 150 |
| 2026 | 10, 50, 100 | 50 | 150 |
| **Total** | **11 city-size combinations** | | **550** |

The main city provides a more detailed examination of the relationship between scenario sample size and solution stability. The additional cities allow the observed relationships to be examined under different realizations of the synthetic city generator.

The common scenario counts of 10, 50 and 100 provide a consistent basis for comparisons across all three cities.

Using multiple training repetitions at each scenario count is essential because the solution of a single sampled problem cannot establish the extent of sampling variability. Repeated optimization makes it possible to examine the distribution of selected configurations and objective values rather than relying on an individual realization.

### 5.3 Independent training samples

Let $c$ denote the city seed, $N$ the number of training scenarios and $r$ the repetition index.

The training sample associated with a particular experimental run is denoted by


```math
\mathcal{D}_{c,N,r}
=
\left\{
\boldsymbol{d}_{c,N,r}^{(1)},
\ldots,
\boldsymbol{d}_{c,N,r}^{(N)}
\right\}.
```


Each demand vector is generated from the joint demand distribution described in Section 4.

The random number generator for each training sample is initialized using

`numpy.random.default_rng([city_seed, N, rep, 1])`.

The seed depends only on the city identifier, scenario sample size and repetition index, together with a fixed final component.

This construction provides a reproducible mapping between each experimental run and its training sample. It also ensures that the sample assigned to a run does not depend on the order in which the experiments are executed or on the number of parallel worker processes.

Training samples are generated separately for different scenario counts and repetitions. In particular, the training sample at $N=10$ is not constructed by taking the first 10 scenarios of the corresponding sample at $N=100$.

The experiments therefore examine independently generated samples at each scenario count rather than the progressive enlargement of a single sample.

The independence of the training streams relies on NumPy's random number generator and seed-sequence construction.

### 5.4 Optimization of each training sample

For each training sample $\mathcal{D}_{c,N,r}$, the deterministic equivalent formulation in Section 3.5 is constructed and solved.

Let


```math
\widehat{F}_{c,N,r}(\boldsymbol{y})
=
\sum_{i\in I}f_i y_i
+
\frac{1}{N}
\sum_{s=1}^{N}
Q\left(
\boldsymbol{y},
\boldsymbol{d}_{c,N,r}^{(s)}
\right)
```


denote the SAA objective associated with that training sample. The city-specific model parameters and recourse function are implicit in this notation.

The selected facility configuration is denoted by


```math
\widehat{\boldsymbol{y}}_{c,N,r}
\in
\mathop{\mathrm{arg\,min}}\limits_{\boldsymbol{y}\in\{0,1\}^{|I|}}
\widehat{F}_{c,N,r}(\boldsymbol{y}).
```


The corresponding optimal SAA objective value is


```math
\widehat{v}_{c,N,r}
=
\widehat{F}_{c,N,r}
\left(
\widehat{\boldsymbol{y}}_{c,N,r}
\right).
```


In the computational implementation, these quantities are obtained subject to the solver's numerical and optimality tolerances.

The selected configuration and its objective value are recorded before out-of-sample evaluation.

The SAA objective value is referred to as the promised cost throughout this report. It represents the total cost estimated using the same demand scenarios on which the facility configuration was optimized.

Because both the selected configuration and its objective value depend on the training sample, they may vary across repetitions even when the underlying city and scenario sample size remain unchanged.

### 5.5 Separation of data sets

Four types of demand samples are used, each with a distinct purpose.

| Data set | Random seed or construction | Number of scenarios | Purpose |
|---|---|---:|---|
| Training sample | `[city_seed, N, rep, 1]` | $N$ | Selection of facility configurations |
| Development sample | 101 | 1,000 | Implementation checks and debugging |
| Reference sample | 303 | 5,000 | Construction of the large-sample reference plan |
| Final evaluation sample | 202 | 10,000 | Estimation of reported out-of-sample costs |

The training samples are used exclusively to construct and solve the individual SAA problems.

The development sample is used during implementation and verification. It provides a separate set of demand realizations for checking the evaluation procedure without accessing the final evaluation sample.

The reference sample is used to construct a large-sample reference plan for each city. The procedure for constructing this plan is described in Section 6.

The final evaluation sample is used to estimate the out-of-sample costs of the selected facility configurations, reference plan and benchmark plans.

The final evaluation scenarios are not used to select facility configurations, tune model parameters or debug the implementation.

The development, reference and final evaluation samples use the same respective random seeds across cities. However, the city-specific demand parameters and spatial correlation matrices differ, producing different demand realizations for each city.

As a result, the three cities should not be treated as statistically independent replications of the entire investigation merely because their geographical layouts differ. The principal comparisons are conducted within each city, with the cross-city analysis used to examine the consistency of the observed patterns.

### 5.6 Common out-of-sample evaluation

For each city, a single final evaluation sample containing


```math
M=10{,}000
```


demand scenarios is generated independently of the training and reference samples.

Let


```math
\mathcal{E}_c
=
\left\{
\widetilde{\boldsymbol{d}}_c^{(1)},
\ldots,
\widetilde{\boldsymbol{d}}_c^{(M)}
\right\}
```


denote this sample.

For a fixed facility configuration $\boldsymbol{y}$, its out-of-sample cost is estimated by


```math
\widetilde{F}_c(\boldsymbol{y})
=
\sum_{i\in I}f_i y_i
+
\frac{1}{M}
\sum_{s=1}^{M}
Q\left(
\boldsymbol{y},
\widetilde{\boldsymbol{d}}_c^{(s)}
\right).
```


Every facility configuration belonging to the same city is evaluated on the same final demand scenarios.

This includes:

- All configurations selected by the training experiments.
- The large-sample reference configuration.
- The deterministic mean-demand configuration.
- The greedy benchmark configuration.

Using common evaluation scenarios ensures that differences between estimated costs are not caused by evaluating competing configurations on different demand realizations.

It also permits paired comparisons of scenario-level costs. Since competing facility configurations are exposed to the same demand conditions, pairing can reduce the Monte Carlo uncertainty associated with their estimated cost differences.

The final evaluation sample is substantially larger than any training sample. Nevertheless, its estimated costs remain subject to Monte Carlo sampling error and should not be interpreted as exact population expected costs.

The out-of-sample cost estimated on this final evaluation set is referred to as the realized cost throughout the report. The term denotes a simulated evaluation estimate rather than a cost observed in an actual operating facility network.

### 5.7 Solver settings and computational implementation

Each sampled optimization problem is solved using the HiGHS mixed-integer programming solver through SciPy.

The following settings are applied consistently across the experiments.

| Setting | Value |
|---|---|
| Solver | HiGHS through SciPy |
| Relative MIP gap tolerance | $10^{-9}$ |
| Time limit per solve | 900 seconds |
| Parallel worker processes | 4 |
| Training repetitions per setting | 50 |

The relative MIP gap tolerance controls the permitted relative difference between the incumbent objective value and the solver's bound at termination.

A solver status of 0 indicates successful optimization within the specified solver tolerances. It does not imply an exact arithmetic solution or a proof that the selected configuration minimizes the original population-level stochastic objective.

For each optimization run, the following information is recorded:

- City seed.
- Scenario sample size.
- Repetition index.
- Selected facility configuration.
- Promised cost.
- Reported MIP gap.
- Solution time.
- Time limit.
- Solver status.
- Solver termination message.

The experiment runner also records configuration and session metadata, including execution arguments, package versions, Git commit identifiers and the state of tracked source files.

These records make it possible to trace each experimental result to the corresponding computational settings and source-code version.

### 5.8 Pilot timing and parallel execution

Before conducting the main-city experiments, a timing investigation was performed using the separate pilot city generated with seed 1.

Four training samples with $N=200$ were solved under three worker configurations. The same four samples were used for each configuration so that differences in batch execution time were not attributable to different sampled optimization problems.

The recorded batch wall-clock times were as follows.

| Worker processes | Batch wall-clock time (seconds) | Speedup relative to one worker |
|---:|---:|---:|
| 1 | 184 | 1.00 |
| 2 | 93 | 1.98 |
| 4 | 65 | 2.83 |

The four-worker configuration produced the shortest observed batch execution time.

Using the pilot batch time, the projected execution time for 50 repetitions at $N=200$ was


```math
\frac{50}{4}\times65
=
812.5\text{ seconds},
```


or approximately 13.5 minutes.

This projection was used as a preliminary computational estimate rather than a precise prediction of execution time for the main city.

The experimental protocol included a fallback rule under which the number of repetitions at $N=200$ would be reduced to 20 if the projected execution time exceeded four hours. The observed pilot timings did not trigger this rule, and all 50 repetitions were retained.

The experiments were conducted on a machine with 14 logical processors and approximately 15.40 GB of RAM.

The protocol also specified that the selected worker configuration should remain below 70% of available system memory. However, peak combined-process memory was not systematically measured for every worker configuration during the timing investigation. Strict compliance with this part of the pilot procedure could therefore not be verified.

During the subsequent main-city experiment, combined Python-process memory was monitored at two-second intervals. The largest recorded value was approximately 1.77 GB, below the specified threshold of approximately 10.78 GB.

This provides supporting evidence that the four-worker configuration was not constrained by available memory during the monitored experiment, although brief memory peaks between observations cannot be excluded.

The memory-monitoring limitation is recorded in the deviations log.

### 5.9 Treatment of unsuccessful and interrupted runs

The experimental protocol specifies that unsuccessful optimization runs must be retained in the results rather than silently removed.

The primary analysis uses runs that terminate with solver status 0. If the completion rate falls below 90% for a particular scenario count, the corresponding experimental setting is to be identified as incomplete.

The protocol also allows a sensitivity analysis incorporating time-limited runs for which a feasible solution is available.

In the completed investigation, all 550 expected optimization runs returned solver status 0.

| City seed | Expected runs | Successful runs | Completion rate |
|---:|---:|---:|---:|
| 2024 | 250 | 250 | 100% |
| 2025 | 150 | 150 | 100% |
| 2026 | 150 | 150 | 100% |
| **Total** | **550** | **550** | **100%** |

Consequently, no observations were excluded from the primary analysis because of solver failure, and a sensitivity analysis involving time-limited solutions was unnecessary.

The city 2026 experiment was interrupted after completing 20 runs. The remaining 130 runs were subsequently completed using the experiment runner's resume functionality.

The final results contain all 150 expected runs for that city, with one observation for each scenario-count and repetition combination and no duplicate identifiers.

The source code and tests were unchanged between the two execution sessions. Since the training sample assigned to each run depends only on its experimental identifiers, resuming the experiment does not change the scenarios associated with the remaining runs.

No scientific effect of the interruption was identified.

Four runs at $N=100$ in city 2024 also exhibited substantially longer solution times than the other runs at that scenario count. These runs took approximately 279–291 seconds, compared with typical solution times of 10–25 seconds.

All four returned solver status 0 and were retained in the results. The cause of the unusually long execution times was not established.

These computational observations are documented in the deviations log and do not provide a basis for excluding otherwise successful optimization runs.

### 5.10 Pre-specified research hypotheses

Four hypotheses were recorded in the experimental protocol before the main-city experiments.

They concern different aspects of the relationship between scenario sample size and the behaviour of the SAA solutions.

#### H1. Structural decision stability

The proportion of runs selecting the reference configuration is expected to increase as the number of training scenarios increases. The number of distinct configurations selected across repetitions is expected to decrease.

The reasoning is that larger training samples generally provide more accurate estimates of the expected costs associated with competing facility configurations.

However, if several configurations have similar expected costs, even relatively small estimation errors may affect which configuration is selected. Furthermore, the large-sample reference configuration is not a certified population optimum.

The probability of selecting the reference configuration is therefore not assumed to converge to one under all circumstances.

#### H2. Optimism in the promised cost

The mean difference between realized and promised cost is expected to be positive for small scenario sample sizes and to decrease towards zero as the number of training scenarios increases.

For a given training repetition, this difference is defined as


```math
G_{c,N,r}
=
\widetilde{F}_c
\left(
\widehat{\boldsymbol{y}}_{c,N,r}
\right)
-
\widehat{v}_{c,N,r}.
```


The theoretical motivation follows from the distinction between minimizing a sampled objective and evaluating the resulting configuration under the underlying demand distribution.

For a fixed city, let


```math
v^*
=
\min_{\boldsymbol{y}\in\{0,1\}^{|I|}}
F(\boldsymbol{y})
```


denote the optimal value of the original stochastic optimization problem.

Let $\boldsymbol{y}^*$ be a corresponding optimal configuration.

For any training sample, the optimal SAA value satisfies


```math
\widehat{v}_N
=
\min_{\boldsymbol{y}}
\widehat{F}_N(\boldsymbol{y})
\leq
\widehat{F}_N(\boldsymbol{y}^*).
```


Taking expectations over independently generated training samples gives


```math
\mathbb{E}[\widehat{v}_N]
\leq
\mathbb{E}
\left[
\widehat{F}_N(\boldsymbol{y}^*)
\right].
```


For a fixed configuration, the sample-average objective is an unbiased estimator of its population expected cost. Hence,


```math
\mathbb{E}
\left[
\widehat{F}_N(\boldsymbol{y}^*)
\right]
=
F(\boldsymbol{y}^*)
=
v^*.
```


It follows that


```math
\mathbb{E}[\widehat{v}_N]\leq v^*.
```


Furthermore, since $\widehat{\boldsymbol{y}}_N$ is a feasible configuration for the original stochastic problem,


```math
F(\widehat{\boldsymbol{y}}_N)\geq v^*.
```


Taking expectations gives


```math
\mathbb{E}
\left[
F(\widehat{\boldsymbol{y}}_N)
\right]
\geq v^*.
```


Combining these inequalities yields


```math
\mathbb{E}[\widehat{v}_N]
\leq
v^*
\leq
\mathbb{E}
\left[
F(\widehat{\boldsymbol{y}}_N)
\right].
```


Consequently,


```math
\mathbb{E}
\left[
F(\widehat{\boldsymbol{y}}_N)
-
\widehat{v}_N
\right]
\geq 0.
```


When the evaluation sample is independent of the training sample, the estimated out-of-sample cost is conditionally unbiased for the population expected cost of the selected configuration.

Thus, for the ideal SAA problem solved to optimality, the expected difference between the independently evaluated cost and the optimal training objective is nonnegative.

This result concerns the expectation over repeated sampling. It does not imply that every observed gap must be positive or that the empirical mean gap must decrease monotonically with scenario sample size.

#### H3. Economic performance relative to the reference plan

Despite variation in the selected facility configurations, the median relative excess cost over the reference plan is expected to remain below 2% at every investigated scenario count.

Let $\boldsymbol{y}_c^{\mathrm{ref}}$ denote the reference configuration for city $c$.

The relative excess cost of a selected configuration is defined as


```math
E_{c,N,r}^{\mathrm{rel}}
=
100
\frac{
\widetilde{F}_c
\left(
\widehat{\boldsymbol{y}}_{c,N,r}
\right)
-
\widetilde{F}_c
\left(
\boldsymbol{y}_c^{\mathrm{ref}}
\right)
}{
\widetilde{F}_c
\left(
\boldsymbol{y}_c^{\mathrm{ref}}
\right)
}.
```


The hypothesis is assessed using the median of these values across the 50 training repetitions at each experimental setting.

The 2% threshold is a pre-specified criterion for this investigation rather than a universal definition of acceptable economic performance.

This hypothesis concerns typical performance and does not imply that every selected configuration must have a relative excess cost below 2%.

#### H4. Variability of the promised cost

The standard deviation of the promised cost across independent training repetitions is expected to decrease approximately at the rate


```math
\frac{1}{\sqrt{N}}.
```


For a fixed facility configuration $\boldsymbol{y}$, the variance of its sample-average objective is


```math
\mathrm{Var}
\left(
\widehat{F}_N(\boldsymbol{y})
\right)
=
\frac{
\mathrm{Var}
\left(
Q(\boldsymbol{y},\boldsymbol{D})
\right)
}{N},
```


provided that the demand scenarios are independent and the recourse cost has finite variance.

The corresponding standard deviation is


```math
\mathrm{SD}
\left(
\widehat{F}_N(\boldsymbol{y})
\right)
=
\frac{
\mathrm{SD}
\left(
Q(\boldsymbol{y},\boldsymbol{D})
\right)
}{\sqrt{N}}.
```


The finite-variance condition holds for the demand model considered here because the recourse cost is bounded above by a constant multiple of total demand, and the lognormal demand variables have finite second moments.

However, the promised cost is not the sample-average cost of a fixed configuration. It is the minimum of the sampled objective over all feasible configurations, and the minimizing configuration may change between samples.

The inverse-square-root relationship is therefore treated as an empirical sampling-rate expectation for the optimized objective rather than an exact finite-sample result.

To examine this relationship, the product


```math
s_N\sqrt{N}
```


is calculated, where $s_N$ is the sample standard deviation of the promised costs across the training repetitions at scenario count $N$.

If the standard deviation decreases approximately in proportion to $1/\sqrt{N}$, this product should remain broadly stable across scenario counts.

### 5.11 Scope of the statistical investigation

The primary analysis follows the metrics and hypotheses specified in the original experimental protocol.

Additional analyses were subsequently developed to investigate patterns observed in the completed experiments, including paired comparisons between the reference configuration and frequently selected alternatives, comparisons of reference-selection proportions and tests for increasing reference-selection frequency.

These analyses are identified as exploratory because their specific reporting choices were made after examining the experimental results.

They use the existing optimization and evaluation results without modifying the original experimental settings, generating additional training scenarios or replacing the reference configurations.

The distinction between pre-specified and exploratory analysis is maintained throughout the report.

Finally, because training and evaluation scenarios are generated from the same specified demand distribution, the present investigation concerns sampling variability rather than demand-model misspecification.

The effects of alternative scenario-generation methods, distributional misspecification and decision-stabilization techniques remain subjects for subsequent investigation.

---

## 6. Reference plans and benchmarks

A common reference configuration is required to assess the stability and economic performance of the facility configurations obtained from different training samples.

Ideally, the optimal configuration of the original stochastic optimization problem would provide this reference. However, the population expected recourse cost cannot be evaluated directly in the present computational setting.

Instead, a large-sample reference configuration is constructed for each city using a separate set of 5,000 demand scenarios. Two additional benchmark configurations are obtained using a deterministic mean-demand formulation and a simple capacity-based heuristic.

All three configurations are subsequently evaluated on the same independent final evaluation scenarios used to assess the SAA solutions.

### 6.1 Enumeration of facility configurations

The feasible first-stage decision space is


```math
\mathcal{Y}=\{0,1\}^{|I|}.
```


Since each candidate facility can be either open or closed, the total number of possible facility configurations is


```math
|\mathcal{Y}|=2^{|I|}.
```


For the instances considered in this investigation, there are 12 candidate facilities. Consequently,


```math
|\mathcal{Y}|=2^{12}=4096.
```


This includes the configuration in which all facilities are closed and the configuration in which all facilities are open.

Every configuration is feasible because the model has relatively complete recourse, as established in Section 3.6.

For a fixed configuration, evaluating its cost requires solving only the second-stage allocation problems. The binary facility-opening variables are fixed, so the resulting recourse problems are linear programs.

The relatively small number of candidate facilities makes enumeration of the first-stage decision space possible. However, evaluating every configuration on all 5,000 reference scenarios would require a substantial number of recourse evaluations.

A screening and refinement procedure is therefore used to reduce the computational effort.

### 6.2 Construction of the reference sample

For each city, a reference sample containing


```math
M_{\mathrm{ref}}=5000
```


demand scenarios is generated using random seed 303.

Let


```math
\mathcal{R}_c
=
\left\{
\boldsymbol{d}_{c,\mathrm{ref}}^{(1)},
\ldots,
\boldsymbol{d}_{c,\mathrm{ref}}^{(5000)}
\right\}
```


denote the reference sample for city $c$.

This sample is generated separately from the training, development and final evaluation samples.

For a given facility configuration $\boldsymbol{y}$, define its estimated total cost on the first $m$ reference scenarios as


```math
F_{c,m}^{\mathrm{ref}}(\boldsymbol{y})
=
\sum_{i\in I}f_i y_i
+
\frac{1}{m}
\sum_{s=1}^{m}
Q\left(
\boldsymbol{y},
\boldsymbol{d}_{c,\mathrm{ref}}^{(s)}
\right).
```


The reference-plan construction uses this cost function at two sample sizes: $m=100$ for the initial screening and $m=5000$ for the final refinement.

### 6.3 Screening and refinement procedure

The reference configuration is constructed as follows.

#### Initial screening

All 4,096 feasible facility configurations are evaluated on the first 100 scenarios of the reference sample.

The screening cost of configuration $\boldsymbol{y}$ is


```math
F_{c,100}^{\mathrm{ref}}(\boldsymbol{y})
=
\sum_{i\in I}f_i y_i
+
\frac{1}{100}
\sum_{s=1}^{100}
Q\left(
\boldsymbol{y},
\boldsymbol{d}_{c,\mathrm{ref}}^{(s)}
\right).
```


The configurations are ranked in increasing order of their screening costs.

Let $\mathcal{A}_c$ denote the set of the 50 configurations with the lowest screening costs.

Then


```math
\mathcal{A}_c\subset\mathcal{Y},
\qquad
|\mathcal{A}_c|=50.
```


The remaining 4,046 configurations are excluded from further evaluation during reference-plan construction.

#### Large-sample refinement

Each configuration in $\mathcal{A}_c$ is evaluated on the complete reference sample of 5,000 scenarios.

The estimated cost is


```math
F_{c,5000}^{\mathrm{ref}}(\boldsymbol{y})
=
\sum_{i\in I}f_i y_i
+
\frac{1}{5000}
\sum_{s=1}^{5000}
Q\left(
\boldsymbol{y},
\boldsymbol{d}_{c,\mathrm{ref}}^{(s)}
\right).
```


The reference configuration is selected as


```math
\boldsymbol{y}_c^{\mathrm{ref}}
\in
\mathop{\mathrm{arg\,min}}\limits_{\boldsymbol{y}\in\mathcal{A}_c}
F_{c,5000}^{\mathrm{ref}}(\boldsymbol{y}).
```


The first 100 scenarios used during screening are contained in the complete reference sample. The refinement sample is therefore not independent of the screening sample.

The purpose of refinement is to obtain a more precise estimate of the costs of promising configurations, rather than to provide an independent validation of the screening results.

Independent evaluation is performed subsequently using the final evaluation sample.

### 6.4 Computational motivation

Evaluating all 4,096 configurations on all 5,000 reference scenarios would involve


```math
4096\times5000
=
20{,}480{,}000
```


configuration-scenario cost evaluations.

The screening and refinement procedure instead involves


```math
4096\times100
+
50\times5000
=
659{,}600
```


configuration-scenario cost evaluations, counting the screening scenarios again during refinement.

The nominal reduction in the number of evaluations is therefore


```math
100\left(
1-\frac{659{,}600}{20{,}480{,}000}
\right)
\approx96.78\%.
```


This corresponds to approximately 31 times fewer configuration-scenario evaluations than exhaustive evaluation on the complete reference sample.

These counts describe the computational workload in terms of configuration-scenario pairs. They do not imply an equivalent reduction in measured execution time, since the cost of individual recourse evaluations and implementation overhead may vary.

The computational saving comes at the expense of an optimality guarantee. A configuration excluded during screening may have a lower cost on the complete reference sample than the selected reference configuration.

Furthermore, even exhaustive evaluation on all 5,000 scenarios would identify an optimum of the sampled reference problem rather than necessarily an optimum of the original stochastic problem.

The selected configuration is therefore referred to as the reference plan, not the true optimal plan.

### 6.5 Screening diagnostics

The screening procedure introduces uncertainty because configurations are initially ranked using only 100 demand scenarios.

To assess the separation between the selected reference configuration and the configurations excluded during screening, three diagnostics are recorded.

#### Screening rank

The screening rank is the position of the final reference configuration in the initial ranking of all 4,096 configurations.

A screening rank of one indicates that the configuration with the lowest cost on the 100 screening scenarios also has the lowest cost among the 50 finalists on the complete reference sample.

A higher rank indicates that the ranking changed during large-sample refinement.

#### Screening margin

Let $\boldsymbol{y}_c^{\mathrm{excl}}$ denote the excluded configuration with the lowest screening cost.

The screening margin is defined as


```math
\Delta_c^{\mathrm{screen}}
=
F_{c,100}^{\mathrm{ref}}
\left(
\boldsymbol{y}_c^{\mathrm{excl}}
\right)
-
F_{c,100}^{\mathrm{ref}}
\left(
\boldsymbol{y}_c^{\mathrm{ref}}
\right).
```


The margin measures the difference between the screening cost of the best excluded configuration and that of the final reference configuration.

A large positive margin indicates that the reference configuration was well separated from the exclusion boundary on the screening sample.

However, the magnitude of the margin alone does not account for variability in the scenario-level cost differences.

#### Minimum standardized screening difference

For a fixed city, define the total cost of configuration $\boldsymbol{y}$ under reference scenario $s$ as


```math
C_s(\boldsymbol{y})
=
\sum_{i\in I}f_i y_i
+
Q\left(
\boldsymbol{y},
\boldsymbol{d}_{\mathrm{ref}}^{(s)}
\right).
```


For an excluded configuration $\boldsymbol{y}$, define its paired cost difference relative to the reference configuration as


```math
\delta_s(\boldsymbol{y})
=
C_s(\boldsymbol{y})
-
C_s(\boldsymbol{y}^{\mathrm{ref}}),
\qquad s=1,\ldots,100.
```


The mean paired difference is


```math
\overline{\delta}(\boldsymbol{y})
=
\frac{1}{100}
\sum_{s=1}^{100}
\delta_s(\boldsymbol{y}).
```


Its sample standard deviation is


```math
s_{\delta}(\boldsymbol{y})
=
\sqrt{
\frac{1}{99}
\sum_{s=1}^{100}
\left[
\delta_s(\boldsymbol{y})
-
\overline{\delta}(\boldsymbol{y})
\right]^2
}.
```


The paired standard error is


```math
\mathrm{SE}
\left(
\overline{\delta}(\boldsymbol{y})
\right)
=
\frac{s_{\delta}(\boldsymbol{y})}{\sqrt{100}}.
```


The standardized screening difference used in the implementation is defined as


```math
z_{\mathrm{screen}}(\boldsymbol y)=
\begin{cases}
\displaystyle
\frac{\overline{\delta}(\boldsymbol y)}
{\mathrm{SE}(\overline{\delta}(\boldsymbol y))},
& \mathrm{SE}(\overline{\delta}(\boldsymbol y))>0,\\[12pt]
+\infty,
& \mathrm{SE}(\overline{\delta}(\boldsymbol y))=0.
\end{cases}
```

Assigning positive infinity when the paired standard error is zero is a computational convention that avoids division by zero. The strictly positive screening margins observed in all three cities rule out exact mean-cost ties between the reference configuration and excluded configurations in the reported experiments.

The minimum standardized screening difference is recorded across all excluded configurations.


```math
z_{\min}
=
\min_{\boldsymbol{y}\in\mathcal{Y}\setminus\mathcal{A}_c}
z_{\mathrm{screen}}(\boldsymbol{y}).
```


This diagnostic identifies the excluded configuration with the smallest standardized separation from the reference configuration.

Unlike the screening margin, it accounts for the variability of the paired scenario-level cost differences.

The diagnostic is descriptive. Both the retained configurations and the reference configuration depend on the sampled data, and the calculation involves comparisons with a large number of excluded configurations.

The recorded standardized differences therefore do not constitute simultaneous confidence guarantees that all excluded configurations are inferior.

### 6.6 Runner-up comparison

The runner-up is the configuration with the second-lowest estimated cost among the 50 finalists evaluated on the complete reference sample.

Let $\boldsymbol{y}_c^{\mathrm{ru}}$ denote this configuration.

The runner-up cost difference is


```math
\Delta_c^{\mathrm{ru}}
=
F_{c,5000}^{\mathrm{ref}}
\left(
\boldsymbol{y}_c^{\mathrm{ru}}
\right)
-
F_{c,5000}^{\mathrm{ref}}
\left(
\boldsymbol{y}_c^{\mathrm{ref}}
\right).
```


To assess the Monte Carlo variability associated with this difference, paired scenario-level costs are calculated on the complete reference sample:


```math
\delta_s^{\mathrm{ru}}
=
C_s(\boldsymbol{y}_c^{\mathrm{ru}})
-
C_s(\boldsymbol{y}_c^{\mathrm{ref}}),
\qquad s=1,\ldots,5000.
```


The mean paired difference is


```math
\overline{\delta}^{\mathrm{ru}}
=
\frac{1}{5000}
\sum_{s=1}^{5000}
\delta_s^{\mathrm{ru}}
=
\Delta_c^{\mathrm{ru}}.
```


Its paired standard error is


```math
\mathrm{SE}
\left(
\Delta_c^{\mathrm{ru}}
\right)
=
\frac{s_{\mathrm{ru}}}{\sqrt{5000}},
```


where $s_{\mathrm{ru}}$ is the sample standard deviation of the paired cost differences.

The paired calculation accounts for the fact that both configurations are evaluated under identical demand realizations.

A small runner-up gap relative to its paired standard error indicates limited separation between the estimated costs of the two configurations on the reference sample.

However, the reference configuration and runner-up are selected using that same sample. Their paired standard error is therefore reported as a descriptive diagnostic rather than as an independent inferential comparison.

### 6.7 Reference configurations and diagnostic results

The selected reference configurations and their costs on the complete reference sample are presented below.

Facility identifiers follow the zero-based indexing used in the Python implementation.

| City seed | Open facilities | Number of open facilities | Reference-sample cost |
|---:|---|---:|---:|
| 2024 | 0, 2, 3, 10, 11 | 5 | 5,957.43 |
| 2025 | 1, 3, 7, 9, 10 | 5 | 5,749.87 |
| 2026 | 0, 3, 4, 6, 8 | 5 | 6,252.53 |

Although all three reference configurations contain five facilities, the selected locations differ according to the geographical and economic characteristics of each city.

The screening and runner-up diagnostics are summarized below.

| City seed | Screening rank | Screening margin | Minimum standardized screening difference | Runner-up gap | Paired SE |
|---:|---:|---:|---:|---:|---:|
| 2024 | 4 | 202.55 | 2.36 | 29.26 | 4.67 |
| 2025 | 1 | 244.71 | 2.98 | 1.80 | 1.37 |
| 2026 | 1 | 215.58 | 2.01 | 43.87 | 3.10 |

The reference configuration ranked first during screening in cities 2025 and 2026. In city 2024, the selected reference configuration initially ranked fourth.

The result for city 2024 demonstrates the importance of large-sample refinement: selecting only the configuration with the lowest screening cost would have produced a different reference plan.

The minimum standardized screening differences range from approximately 2.01 to 2.98 across the three cities. These values indicate positive separation from the excluded configurations on the screening sample, but they do not establish that the screening procedure retained the population-level optimal configuration.

The runner-up comparisons reveal a more substantial difference between the cities.

For city 2024, the runner-up gap is approximately 6.27 times its paired standard error. For city 2026, the corresponding ratio is approximately 14.15.

In city 2025, however, the runner-up gap is only approximately 1.31 times its paired standard error.

The two leading configurations in city 2025 are

- Reference configuration: facilities 1, 3, 7, 9 and 10.
- Runner-up configuration: facilities 0, 1, 3, 9 and 10.

Their estimated costs on the reference sample differ by approximately 1.80 cost units, relative to a reference cost of 5,749.87.

This limited separation suggests a near-tie between the two configurations on the reference sample. It provides a possible explanation for continued variation in facility selection even when the number of training scenarios increases.

Whether the two configurations also have similar costs on independent demand scenarios is examined through the final evaluation and paired comparisons reported in Section 8.

The complete reference-plan diagnostics are available in Table 2 of [report_tables.md](report_tables.md).

### 6.8 Independent evaluation of the reference plans

After the reference configurations have been selected, they are evaluated on the independent final sample of 10,000 demand scenarios.

The reference-sample and final-evaluation costs are compared below.

| City seed | Reference-sample cost | Final-evaluation cost | Difference |
|---:|---:|---:|---:|
| 2024 | 5,957.43 | 5,973.80 | 16.37 |
| 2025 | 5,749.87 | 5,781.94 | 32.07 |
| 2026 | 6,252.53 | 6,287.09 | 34.56 |

In all three cities, the estimated cost of the reference configuration on the sample used to select it is lower than its estimated cost on the independent final evaluation sample.

This observation is consistent with the selection optimism discussed in Section 5.10. However, the differences also reflect Monte Carlo variability between the reference and evaluation samples.

The three observed differences alone do not establish the magnitude or statistical significance of selection bias at a reference sample size of 5,000.

Throughout the remaining analysis, relative excess costs are calculated using the reference configuration's cost on the final evaluation sample, rather than its cost on the sample used to select it.

This ensures that the reference configuration and the configurations obtained from the training experiments are compared under identical demand realizations.

### 6.9 Deterministic mean-demand benchmark

The deterministic mean-demand benchmark replaces the uncertain demand vector with its expected value.

Let


```math
\overline{\boldsymbol{d}}
=
(m_j)_{j\in J}
```


denote the vector of mean demands specified by the city generator.

The deterministic benchmark solves


```math
\min_{\boldsymbol{y}\in\mathcal{Y}}
\left\{
\sum_{i\in I}f_i y_i
+
Q(\boldsymbol{y},\overline{\boldsymbol{d}})
\right\}.
```


The selected configuration is denoted by


```math
\boldsymbol{y}_c^{\mathrm{MD}}.
```


This is equivalent to solving the deterministic equivalent formulation with a single demand scenario equal to the mean demand vector.

The benchmark represents a planning approach in which the decision maker accounts for the geographical distribution of expected demand but does not explicitly consider demand variability during facility selection.

In general,


```math
Q\left(
\boldsymbol{y},
\mathbb{E}[\boldsymbol{D}]
\right)
\neq
\mathbb{E}
\left[
Q(\boldsymbol{y},\boldsymbol{D})
\right].
```


For the present linear recourse formulation, the recourse function is convex with respect to the demand vector for a fixed facility configuration.

Consequently, Jensen's inequality gives


```math
Q\left(
\boldsymbol{y},
\mathbb{E}[\boldsymbol{D}]
\right)
\leq
\mathbb{E}
\left[
Q(\boldsymbol{y},\boldsymbol{D})
\right].
```


The operating cost calculated at mean demand may therefore underestimate the expected operating cost under uncertain demand.

The mean-demand configuration is subsequently evaluated on the complete final evaluation sample. Its reported out-of-sample cost accounts for the same demand variability and spatial dependence faced by the stochastic configurations.

Comparing the mean-demand configuration with the reference configuration provides an empirical assessment of the economic benefit of accounting for demand uncertainty in facility-selection decisions.

Because the reference configuration is not a certified population optimum, the resulting cost difference is not presented as an exact value of the stochastic solution.

### 6.10 Greedy capacity-based benchmark

The second benchmark is a simple heuristic based on facility-opening cost per unit of capacity.

For each candidate facility, define


```math
g_i=\frac{f_i}{K_i}.
```


The facilities are ranked in increasing order of $g_i$.

Let


```math
i_1,i_2,\ldots,i_{|I|}
```


denote the resulting order, so that


```math
g_{i_1}\leq g_{i_2}\leq\cdots\leq g_{i_{|I|}}.
```


The expected total demand is


```math
\overline{T}
=
\sum_{j\in J}m_j.
```


Facilities are opened sequentially according to the ranking until their combined capacity is at least equal to expected total demand.

Provided that the total candidate capacity is sufficient, the number of facilities opened is


```math
k^*
=
\min
\left\{
k:
\sum_{t=1}^{k}K_{i_t}
\geq
\overline{T}
\right\}.
```


The corresponding facility-opening decisions are


```math
y_i^{\mathrm{G}}
=
\begin{cases}
1, & i\in\{i_1,\ldots,i_{k^*}\},\\
0, & \text{otherwise}.
\end{cases}
```


The resulting configuration is denoted by


```math
\boldsymbol{y}_c^{\mathrm{G}}.
```


The heuristic prioritizes facilities that provide capacity at a relatively low fixed opening cost.

It does not explicitly account for transportation costs, the geographical distribution of demand, demand variability or spatial dependence when selecting facilities.

Nevertheless, these factors are included when the resulting configuration is evaluated through the second-stage recourse problems.

The greedy benchmark provides a comparison with a simple planning rule that does not require solving the mixed-integer stochastic optimization problem.

The rule is fixed across all three cities and is not tuned using the final evaluation results.

### 6.11 Benchmark configurations and out-of-sample performance

The reference, mean-demand and greedy configurations obtained for each city are listed below.

| City seed | Reference configuration | Mean-demand configuration | Greedy configuration |
|---:|---|---|---|
| 2024 | 0, 2, 3, 10, 11 | 0, 4, 5, 10 | 3, 7, 8, 11 |
| 2025 | 1, 3, 7, 9, 10 | 1, 3, 7, 9 | 0, 2, 3, 11 |
| 2026 | 0, 3, 4, 6, 8 | 0, 4, 6, 8 | 0, 2, 3, 6 |

In all three cities, the reference configuration contains five facilities, whereas the mean-demand and greedy configurations contain four.

This difference is consistent with the possibility that additional facility capacity is economically beneficial when demand uncertainty is explicitly considered.

However, the number of open facilities alone does not explain the differences in cost. Facility capacities, geographical locations, transportation costs and opening costs also influence the performance of each configuration.

All configurations are evaluated on the same 10,000 final demand scenarios within each city.

| City seed | Configuration | Final-evaluation cost | Relative excess over reference |
|---:|---|---:|---:|
| 2024 | Reference | 5,973.80 | 0.00% |
| 2024 | Mean demand | 6,596.70 | 10.43% |
| 2024 | Greedy | 7,004.54 | 17.25% |
| 2025 | Reference | 5,781.94 | 0.00% |
| 2025 | Mean demand | 6,366.50 | 10.11% |
| 2025 | Greedy | 7,128.90 | 23.30% |
| 2026 | Reference | 6,287.09 | 0.00% |
| 2026 | Mean demand | 6,684.26 | 6.32% |
| 2026 | Greedy | 7,150.73 | 13.74% |

The relative excess cost of a benchmark configuration $\boldsymbol{y}_c^{\mathrm{B}}$ is calculated as


```math
100
\frac{
\widetilde{F}_c(\boldsymbol{y}_c^{\mathrm{B}})
-
\widetilde{F}_c(\boldsymbol{y}_c^{\mathrm{ref}})
}{
\widetilde{F}_c(\boldsymbol{y}_c^{\mathrm{ref}})
}.
```


The mean-demand configurations have estimated out-of-sample costs between 6.32% and 10.43% higher than the corresponding reference configurations.

The greedy configurations have estimated out-of-sample costs between 13.74% and 23.30% higher than the corresponding reference configurations.

These differences indicate an economic advantage for the selected large-sample stochastic configurations over the two benchmark approaches in the investigated instances.

The comparison with the mean-demand benchmark is particularly informative because both approaches use the same facility location formulation and differ primarily in how demand uncertainty is represented during optimization.

The greedy comparison additionally reflects the limitations of a selection rule that does not explicitly account for transportation and recourse costs.

The complete benchmark results are provided in Table 3 of [report_tables.md](report_tables.md). Paired comparisons accounting for scenario-level evaluation variability are discussed in Section 8.

### 6.12 Interpretation and limitations of the reference plan

The reference configuration provides a consistent comparison point for the structural and economic stability measures used in the investigation.

Its interpretation requires several qualifications.

First, the screening procedure does not guarantee that the population-level optimal configuration is retained among the 50 finalists.

Second, the complete reference sample contains a finite number of demand scenarios. The estimated costs of the finalists are therefore subject to sampling variability.

Third, the screening diagnostics and runner-up comparisons are calculated using data involved in selecting the reference configuration. They provide useful information about the separation between competing configurations but do not constitute independent statistical confirmation of optimality.

Fourth, the reference configuration may not have the lowest cost on the independent final evaluation sample. A configuration selected by one of the smaller training samples may outperform it on that sample.

Consequently, relative excess costs can be negative. Such observations are valid and should not be removed or replaced with zero.

Finally, the enumeration procedure is practical because the investigated instances contain only 12 candidate facilities. The number of possible configurations grows exponentially with the number of candidate facilities, limiting the scalability of this reference-plan construction method.

The reference plan is therefore treated as the best configuration identified among the evaluated finalists, rather than as a certified optimum.

This distinction is maintained throughout the analysis of facility-selection stability, relative excess cost and benchmark performance.

The reference-plan construction is implemented in `src/reference.py`, while the benchmark procedures are implemented in `src/benchmarks.py`.
---

## 7. Evaluation metrics and statistical methods

The evaluation framework examines three related aspects of the sampled optimization problems: the stability of facility-opening decisions, the economic performance of the selected configurations and the reliability of the objective values obtained during optimization.

Structural stability is assessed through reference-selection frequency, configuration diversity, Hamming distance and individual facility-selection frequencies. Economic performance is assessed using estimated out-of-sample costs and relative excess costs over the reference configuration. The difference between promised and realized costs is used to investigate optimism in the sampled optimization objective.

These measures are complemented by statistical intervals that quantify uncertainty arising from repeated training samples and finite-sample cost evaluation.

### 7.1 Notation and unit of analysis

For each city $c$ and scenario sample size $N$, let $R$ denote the number of successful training repetitions included in the analysis.

All optimization runs in the present investigation returned solver status 0. Consequently,


```math
R=50
```


for every investigated city-size combination.

For repetition $r$, where $r=1,\ldots,R$, define:

| Notation | Description |
|---|---|
| $\widehat{\boldsymbol{y}}_{c,N,r}$ | Facility configuration selected by the SAA problem |
| $\boldsymbol{y}_c^{\mathrm{ref}}$ | Large-sample reference configuration |
| $P_{c,N,r}$ | Promised cost obtained from the training sample |
| $C_{c,N,r}$ | Realized cost estimated on the final evaluation sample |
| $C_c^{\mathrm{ref}}$ | Reference configuration's cost on the final evaluation sample |
| $G_{c,N,r}$ | Difference between realized and promised cost |
| $E_{c,N,r}$ | Absolute excess cost over the reference configuration |
| $E_{c,N,r}^{\mathrm{rel}}$ | Relative excess cost over the reference configuration, expressed as a percentage |

The primary unit of analysis is an individual training repetition. Each repetition produces one selected facility configuration and its associated cost measures.

The 10,000 final evaluation scenarios are used to estimate the cost of each configuration. They are not treated as 10,000 independent training repetitions.

Unless otherwise stated, all statistics are calculated separately for each city and scenario sample size.

For clarity, the city and scenario-count subscripts are omitted in some of the following expressions when the experimental setting is fixed.

### 7.2 Structural decision stability

Structural stability concerns the reproducibility of facility-opening decisions across independently generated training samples.

Since the first-stage decision variables are binary, structural differences can be measured directly from the selected facility configurations.

#### 7.2.1 Reference-selection frequency

For each training repetition, define the indicator variable


```math
A_{c,N,r}
=
\begin{cases}
1, &
\widehat{\boldsymbol{y}}_{c,N,r}
=
\boldsymbol{y}_c^{\mathrm{ref}},\\
0, & \text{otherwise}.
\end{cases}
```


The number of repetitions selecting the reference configuration is


```math
k_{c,N}
=
\sum_{r=1}^{R}A_{c,N,r}.
```


The observed reference-selection proportion is


```math
\widehat{p}_{c,N}
=
\frac{k_{c,N}}{R}.
```


This quantity estimates the probability that an independently generated training sample of size $N$ produces the reference configuration, conditional on the fixed city and reference configuration.

A larger reference-selection proportion indicates greater agreement between the sampled optimization solutions and the large-sample reference plan.

However, this measure should not be interpreted as the probability of selecting the true population-level optimal configuration, since the reference configuration is not a certified optimum.

Furthermore, a low reference-selection proportion does not necessarily indicate poor economic performance. Alternative configurations may have expected costs close to that of the reference configuration.

#### 7.2.2 Number of distinct configurations

The number of distinct facility configurations obtained across the training repetitions is defined as


```math
U_{c,N}
=
\left|
\left\{
\widehat{\boldsymbol{y}}_{c,N,r}
:
r=1,\ldots,R
\right\}
\right|.
```


This measure records how many different facility configurations are selected at a given scenario count.

Its possible values satisfy


```math
1\leq U_{c,N}\leq\min(R,2^{|I|}).
```


Since there are 50 training repetitions and 4,096 feasible configurations,


```math
1\leq U_{c,N}\leq50.
```


A value of one indicates that all training repetitions produce the same facility configuration.

Larger values indicate greater observed configuration diversity.

Unlike reference-selection frequency, this measure does not depend on the choice of reference configuration. It therefore provides a complementary description of structural stability.

However, it does not distinguish between configurations that differ by a single facility and those that differ substantially. It also depends on the number of repetitions, which is held constant throughout this investigation.

#### 7.2.3 Hamming distance

The Hamming distance between a selected configuration and the reference configuration is defined as


```math
H_{c,N,r}
=
\sum_{i\in I}
\left|
\widehat{y}_{c,N,r,i}
-
y_{c,i}^{\mathrm{ref}}
\right|.
```


Since the decision variables are binary, each term contributes either zero or one.

The distance therefore counts the number of candidate facilities whose opening decisions differ between the two configurations.

Equivalently, let


```math
S(\boldsymbol{y})
=
\{i\in I:y_i=1\}
```


denote the set of open facilities in configuration $\boldsymbol{y}$.

The Hamming distance can then be expressed as


```math
H_{c,N,r}
=
\left|
S(\widehat{\boldsymbol{y}}_{c,N,r})
\triangle
S(\boldsymbol{y}_c^{\mathrm{ref}})
\right|,
```


where $\triangle$ denotes the symmetric difference between two sets.

For example, consider the configurations


```math
S_1=\{1,3,7,9,10\}
```


and


```math
S_2=\{0,1,3,9,10\}.
```


Their symmetric difference is


```math
S_1\triangle S_2=\{0,7\}.
```


Hence, their Hamming distance is two.

Although the configurations contain the same number of open facilities, replacing one facility with another changes two binary opening decisions.

The mean Hamming distance across the training repetitions is


```math
\overline{H}_{c,N}
=
\frac{1}{R}
\sum_{r=1}^{R}H_{c,N,r}.
```


For the present instances,


```math
0\leq H_{c,N,r}\leq12.
```


A mean Hamming distance close to zero indicates that the selected configurations generally resemble the reference configuration.

Unlike reference-selection frequency, which records only exact agreement, Hamming distance measures the extent of disagreement.

It does not, however, account for differences in facility capacities, geographical distances or the economic consequences of changing particular opening decisions.

#### 7.2.4 Individual facility-selection frequencies

For each candidate facility $i$, its observed selection frequency is


```math
\widehat{q}_{c,N,i}
=
\frac{1}{R}
\sum_{r=1}^{R}
\widehat{y}_{c,N,r,i}.
```


This quantity estimates the probability that facility $i$ is opened when the SAA problem is solved using an independently generated training sample of size $N$.

A selection frequency close to one indicates that the facility is consistently opened, whereas a frequency close to zero indicates that it is rarely selected.

Intermediate frequencies indicate that the corresponding opening decision is sensitive to the sampled demand scenarios.

Facility-selection frequencies are presented using heatmaps, allowing changes in individual opening decisions to be examined as the number of scenarios increases.

These frequencies complement configuration-level measures by identifying which individual facilities contribute to structural instability.

They also satisfy the identity


```math
\sum_{i\in I}\widehat{q}_{c,N,i}
=
\frac{1}{R}
\sum_{r=1}^{R}
\sum_{i\in I}
\widehat{y}_{c,N,r,i}.
```


The sum of the facility-selection frequencies is therefore equal to the average number of open facilities across the training repetitions.

### 7.3 Promised and realized costs

#### 7.3.1 Promised cost

The promised cost is the objective value obtained when the selected facility configuration is optimized using its training sample.

For repetition $r$, it is defined as


```math
P_{c,N,r}
=
\widehat{F}_{c,N,r}
\left(
\widehat{\boldsymbol{y}}_{c,N,r}
\right).
```


Expanding the sampled objective gives


```math
P_{c,N,r}
=
\sum_{i\in I}
f_i\widehat{y}_{c,N,r,i}
+
\frac{1}{N}
\sum_{s=1}^{N}
Q\left(
\widehat{\boldsymbol{y}}_{c,N,r},
\boldsymbol{d}_{c,N,r}^{(s)}
\right).
```


The promised cost includes both the fixed facility-opening cost and the average recourse cost estimated using the training scenarios.

It represents the cost predicted by the sampled optimization problem for its selected configuration.

Because the same sample is used both to select the configuration and estimate its cost, the promised cost is susceptible to selection optimism.

#### 7.3.2 Realized cost

The realized cost is obtained by evaluating the selected facility configuration on the independent final sample of 10,000 demand scenarios.

It is defined as


```math
C_{c,N,r}
=
\widetilde{F}_c
\left(
\widehat{\boldsymbol{y}}_{c,N,r}
\right),
```


or, equivalently,


```math
C_{c,N,r}
=
\sum_{i\in I}
f_i\widehat{y}_{c,N,r,i}
+
\frac{1}{M}
\sum_{s=1}^{M}
Q\left(
\widehat{\boldsymbol{y}}_{c,N,r},
\widetilde{\boldsymbol{d}}_c^{(s)}
\right),
```


where


```math
M=10000.
```


During this evaluation, the facility-opening decisions remain fixed. Only the second-stage allocation and unmet-demand decisions are optimized for each evaluation scenario.

The realized cost provides an independent estimate of the economic performance of the selected configuration under the specified demand distribution.

It is not an observed operational cost or an exact population expected cost.

Because all configurations within a city are evaluated on the same final scenarios, repeated selection of the same configuration produces the same realized cost, apart from numerical evaluation tolerances.

#### 7.3.3 Mean and standard deviation of costs

The mean promised cost across the training repetitions is


```math
\overline{P}_{c,N}
=
\frac{1}{R}
\sum_{r=1}^{R}P_{c,N,r}.
```


The corresponding sample standard deviation is


```math
s_{P,c,N}
=
\sqrt{
\frac{1}{R-1}
\sum_{r=1}^{R}
\left(
P_{c,N,r}-\overline{P}_{c,N}
\right)^2
}.
```


Similarly, the mean realized cost is


```math
\overline{C}_{c,N}
=
\frac{1}{R}
\sum_{r=1}^{R}C_{c,N,r},
```


and its sample standard deviation is


```math
s_{C,c,N}
=
\sqrt{
\frac{1}{R-1}
\sum_{r=1}^{R}
\left(
C_{c,N,r}-\overline{C}_{c,N}
\right)^2
}.
```


The mean promised cost describes the average objective value obtained from the sampled optimization problems.

Its standard deviation measures how sensitive these objective values are to changes in the training sample.

The mean realized cost describes the average estimated out-of-sample performance of the configurations selected at a given scenario count.

Its standard deviation measures the economic variability of those selected configurations on the fixed final evaluation sample.

The distinction is important because promised costs may vary considerably across training samples even when the selected configurations have similar out-of-sample costs.

### 7.4 Optimism gap

The optimism gap measures the discrepancy between the cost estimated during optimization and the cost estimated on independent evaluation scenarios.

For each training repetition, it is defined as


```math
G_{c,N,r}
=
C_{c,N,r}-P_{c,N,r}.
```


A positive gap indicates that the sampled optimization problem underestimated the cost subsequently estimated on the final evaluation sample.

A negative gap indicates that the promised cost exceeded the independently evaluated cost.

A zero gap indicates agreement between the two estimates.

Since the facility configuration is unchanged during evaluation, the fixed opening cost appears in both cost measures and cancels in their difference.

Consequently,


```math
G_{c,N,r}
=
\frac{1}{M}
\sum_{s=1}^{M}
Q\left(
\widehat{\boldsymbol{y}}_{c,N,r},
\widetilde{\boldsymbol{d}}_c^{(s)}
\right)
-
\frac{1}{N}
\sum_{s=1}^{N}
Q\left(
\widehat{\boldsymbol{y}}_{c,N,r},
\boldsymbol{d}_{c,N,r}^{(s)}
\right).
```


The gap therefore measures the difference between the average recourse cost estimated on the evaluation scenarios and that estimated on the training scenarios.

#### 7.4.1 Mean optimism gap

The mean gap is


```math
\overline{G}_{c,N}
=
\frac{1}{R}
\sum_{r=1}^{R}G_{c,N,r}.
```


By linearity,


```math
\overline{G}_{c,N}
=
\overline{C}_{c,N}
-
\overline{P}_{c,N}.
```


The sample standard deviation of the gaps is


```math
s_{G,c,N}
=
\sqrt{
\frac{1}{R-1}
\sum_{r=1}^{R}
\left(
G_{c,N,r}-\overline{G}_{c,N}
\right)^2
}.
```


The estimated standard error of the mean gap is


```math
\mathrm{SE}
\left(
\overline{G}_{c,N}
\right)
=
\frac{s_{G,c,N}}{\sqrt{R}}.
```


This standard error is calculated from the repetition-level gaps rather than by treating the promised and realized costs as independent samples.

The reason is that both costs correspond to the same selected facility configuration within each repetition.

The variance of their difference satisfies


```math
\mathrm{Var}(C-P)
=
\mathrm{Var}(C)
+
\mathrm{Var}(P)
-
2\mathrm{Cov}(C,P).
```


Calculating the gaps directly preserves this dependence.

The reported confidence interval for the mean gap is obtained using the percentile bootstrap described in Section 7.8, rather than a normal interval constructed from the reported standard error.

#### 7.4.2 Frequency of negative gaps

The observed proportion of training repetitions with negative gaps is


```math
\widehat{p}_{c,N}^{-}
=
\frac{1}{R}
\sum_{r=1}^{R}
\mathbf{1}
\left\{
G_{c,N,r}<0
\right\}.
```


This measure records how frequently the promised cost exceeds the realized cost.

Although the theoretical argument in Section 5.10 establishes nonnegative expected optimism under the ideal SAA formulation and independent evaluation, individual observed gaps can be negative.

The frequency of negative gaps therefore provides information about the variability of the cost discrepancy that is not captured by its mean alone.

#### 7.4.3 Normalized mean gap

For cross-city comparisons, the mean gap is also expressed as a percentage of the corresponding reference configuration's final-evaluation cost:


```math
G_{c,N}^{\%}
=
100
\frac{
\overline{G}_{c,N}
}{
C_c^{\mathrm{ref}}
}.
```


This normalization allows the magnitude of the mean gap to be compared across cities with different overall cost levels.

The denominator is the reference configuration's final-evaluation cost, not the mean promised or mean realized cost.

### 7.5 Economic performance relative to the reference configuration

The realized cost provides an absolute measure of economic performance. To assess the quality of the selected configuration relative to a common comparison point, excess costs are calculated using the reference configuration.

The reference cost is


```math
C_c^{\mathrm{ref}}
=
\widetilde{F}_c
\left(
\boldsymbol{y}_c^{\mathrm{ref}}
\right).
```


Both the selected configuration and the reference configuration are evaluated on the same final scenarios.

#### 7.5.1 Absolute excess cost

The absolute excess cost of a selected configuration is


```math
E_{c,N,r}
=
C_{c,N,r}
-
C_c^{\mathrm{ref}}.
```


A positive value indicates that the selected configuration has a higher estimated out-of-sample cost than the reference configuration.

A negative value indicates that it has a lower estimated cost on the final evaluation sample.

#### 7.5.2 Relative excess cost

The relative excess cost is defined as


```math
E_{c,N,r}^{\mathrm{rel}}
=
100
\frac{
C_{c,N,r}
-
C_c^{\mathrm{ref}}
}{
C_c^{\mathrm{ref}}
}.
```


The multiplication by 100 expresses the result in percentage units.

For example, if the reference cost is 6,000 and the selected configuration has a realized cost of 6,060, then


```math
E_{c,N,r}^{\mathrm{rel}}
=
100
\frac{6060-6000}{6000}
=
1\%.
```


The relative excess cost provides a scale-independent measure of economic performance.

It also permits configurations from different cities to be compared relative to their respective reference costs.

Because the reference configuration is not a certified optimum, relative excess costs are not constrained to be nonnegative.

Negative values are retained in the analysis.

The relative excess cost should therefore not be interpreted as a certified optimality gap.

#### 7.5.3 Mean relative excess cost

The mean relative excess cost is


```math
\overline{E}_{c,N}^{\mathrm{rel}}
=
\frac{1}{R}
\sum_{r=1}^{R}
E_{c,N,r}^{\mathrm{rel}}.
```


Since the reference cost is fixed within a city,


```math
\overline{E}_{c,N}^{\mathrm{rel}}
=
100
\frac{
\overline{C}_{c,N}
-
C_c^{\mathrm{ref}}
}{
C_c^{\mathrm{ref}}
}.
```


The mean relative excess cost summarizes the average economic performance of the configurations selected at a particular scenario count.

However, it may be influenced by a small number of configurations with unusually high costs.

For this reason, additional distributional measures are reported.

#### 7.5.4 Median relative excess cost

The median relative excess cost is


```math
\mathrm{Med}
\left(
E_{c,N,1}^{\mathrm{rel}},
\ldots,
E_{c,N,R}^{\mathrm{rel}}
\right).
```


The median provides a measure of typical economic performance that is less sensitive to unusually costly configurations than the mean.

It is also the primary measure used to assess hypothesis H3, which specifies a median relative excess cost below 2% at every investigated scenario count.

A median below 2% does not imply that every configuration satisfies the 2% threshold.

A zero median likewise does not imply that every training repetition selected the reference configuration.

#### 7.5.5 Upper-tail relative excess cost

The empirical 95th percentile of relative excess cost is reported to examine the upper part of the observed cost distribution.

Let the ordered relative excess costs be


```math
e_{(1)}
\leq
e_{(2)}
\leq
\cdots
\leq
e_{(R)}.
```


The percentile calculation uses linear interpolation between adjacent ordered observations, as implemented by the default pandas quantile procedure.

For a quantile level $q$, define


```math
h=1+(R-1)q.
```


Let


```math
a=\lfloor h\rfloor,
\qquad
\gamma=h-a.
```


For a noninteger value of $h$, the empirical quantile is


```math
\widehat{Q}(q)
=
(1-\gamma)e_{(a)}
+
\gamma e_{(a+1)}.
```


If $h$ is an integer, the corresponding ordered observation is used directly.

For the 95th percentile with 50 observations,


```math
h=1+49(0.95)=47.55.
```


Therefore,


```math
\widehat{Q}(0.95)
=
0.45e_{(47)}
+
0.55e_{(48)}.
```


The 95th percentile provides an empirical indication of relatively unfavorable economic outcomes.

It complements the median by identifying whether a scenario count that performs well in typical repetitions can still produce substantially more expensive configurations.

With only 50 repetitions, the empirical 95th percentile depends on a small number of upper-ranked observations. It should therefore be interpreted as a descriptive measure rather than a precise estimate of extreme population quantiles.

#### 7.5.6 Maximum relative excess cost

The maximum observed relative excess cost is


```math
E_{c,N}^{\max}
=
\max_{1\leq r\leq R}
E_{c,N,r}^{\mathrm{rel}}.
```


This records the largest relative excess cost encountered among the 50 training repetitions.

It provides information about the most unfavorable configuration observed at a particular scenario count.

The maximum is sensitive to the number of repetitions and the particular training samples generated.

It is not a theoretical upper bound on the cost of configurations that could be selected by future training samples.

Together, the mean, median, 95th percentile and maximum provide a more complete description of economic performance than any single measure.

### 7.6 Scaling of promised-cost variability

Hypothesis H4 concerns the relationship between the number of training scenarios and the variability of the promised cost.

For each scenario count, the sample standard deviation of the promised cost is multiplied by the square root of the number of training scenarios:


```math
B_{c,N}
=
s_{P,c,N}\sqrt{N}.
```


If the standard deviation approximately follows


```math
s_{P,c,N}
\approx
\frac{\kappa_c}{\sqrt{N}},
```


for some city-dependent constant $\kappa_c$, then


```math
B_{c,N}\approx\kappa_c.
```


Approximate stability of $B_{c,N}$ across scenario counts would therefore be consistent with inverse-square-root scaling.

The comparison is conducted separately for each city because the variability of recourse costs depends on the geographical and economic characteristics of the instance.

This diagnostic is descriptive. It does not constitute a formal estimate of the convergence rate of the optimized SAA objective.

Furthermore, the sample standard deviation itself is estimated from only 50 repetitions and is therefore subject to sampling variability.

### 7.7 Wilson confidence intervals for reference-selection proportions

For a fixed city, reference configuration and scenario count, the training repetitions are generated independently.

Under the corresponding repeated-sampling model, the reference-selection indicators can be regarded as Bernoulli random variables with probability $p_{c,N}$.

Consequently, the number of reference selections satisfies


```math
k_{c,N}
\sim
\mathrm{Binomial}(R,p_{c,N}).
```


The observed proportion is


```math
\widehat{p}
=
\frac{k}{R}.
```


A 95% Wilson score interval is used to quantify uncertainty in the estimated reference-selection probability.

Let


```math
z=1.96.
```


The Wilson interval has centre


```math
a
=
\frac{
\widehat{p}+\frac{z^2}{2R}
}{
1+\frac{z^2}{R}
}
```


and half-width


```math
b
=
\frac{
z
\sqrt{
\frac{\widehat{p}(1-\widehat{p})}{R}
+
\frac{z^2}{4R^2}
}
}{
1+\frac{z^2}{R}
}.
```


The interval is


```math
[a-b,\ a+b].
```


In the implementation, the endpoints are restricted to the interval $[0,1]$ to avoid numerical excursions outside the admissible probability range.

The Wilson interval is used instead of the elementary normal approximation because it behaves more appropriately when the observed proportion is close to zero or one.

This is particularly relevant when nearly all training repetitions select the reference configuration.

The reported intervals are individual approximate 95% confidence intervals. They are not simultaneous confidence intervals across all cities and scenario counts.

They also condition on the reference configuration already constructed for the city and do not account for uncertainty in the selection of that reference configuration.

### 7.8 Bootstrap confidence intervals

The distributions of the promised costs, realized costs, optimism gaps and relative excess costs need not be normally distributed.

In particular, realized costs and relative excess costs may contain repeated values because different training samples can produce the same facility configuration.

Percentile bootstrap intervals are therefore used to quantify uncertainty in selected summary statistics without imposing a normal distribution on the repetition-level observations.

#### 7.8.1 Bootstrap procedure

Consider a set of repetition-level observations


```math
X_1,X_2,\ldots,X_R.
```


Let


```math
T=T(X_1,\ldots,X_R)
```


denote the statistic of interest, such as the sample mean or median.

A bootstrap sample is constructed by drawing $R$ observations with replacement from the original observations.

For bootstrap repetition $b$, let


```math
X_1^{*(b)},\ldots,X_R^{*(b)}
```


denote the resampled observations.

The corresponding bootstrap statistic is


```math
T^{*(b)}
=
T\left(
X_1^{*(b)},\ldots,X_R^{*(b)}
\right).
```


The procedure is repeated


```math
B=10000
```


times.

The resulting bootstrap statistics are


```math
T^{*(1)},\ldots,T^{*(B)}.
```


The percentile 95% confidence interval is obtained from their empirical 2.5th and 97.5th percentiles:


```math
\left[
\widehat{Q}_{0.025}(T^*),
\widehat{Q}_{0.975}(T^*)
\right].
```


The bootstrap procedure is applied separately to each investigated city-size combination.

The implementation uses a fixed base bootstrap seed of 7. For each scenario count, the random number generator is initialized using

`numpy.random.default_rng([7, int(N)])`.

This makes the reported bootstrap intervals reproducible.

#### 7.8.2 Statistics receiving bootstrap intervals

Percentile bootstrap intervals are calculated for the following statistics:

| Statistic | Bootstrap statistic |
|---|---|
| Mean promised cost | Mean |
| Mean realized cost | Mean |
| Mean optimism gap | Mean |
| Median relative excess cost | Median |

The sample standard deviations, empirical 95th percentiles and maximum costs are reported as descriptive statistics without corresponding bootstrap intervals in the primary analysis.

#### 7.8.3 Interpretation of bootstrap uncertainty

The bootstrap resamples the 50 training repetitions rather than the 10,000 final evaluation scenarios.

Consequently, the intervals quantify sampling variability associated with the training repetitions, conditional on the fixed city, reference configuration and final evaluation sample.

For the realized cost, for example, the bootstrap examines how the estimated average performance changes when the observed training outcomes are resampled.

It does not regenerate the demand scenarios used to evaluate the selected configurations.

The resulting intervals therefore do not include the Monte Carlo uncertainty arising from the finite final evaluation sample.

They also do not account for uncertainty in the parameters of the synthetic demand model or variation across possible city instances.

Although the percentile bootstrap avoids imposing a normal distribution on the original observations, its confidence coverage remains approximate.

This limitation is particularly relevant for the median relative excess cost, whose distribution may contain substantial probability mass at zero or at other repeated configuration-specific cost values.

A bootstrap interval with identical endpoints should not be interpreted as proof that the corresponding population statistic is known without uncertainty.

### 7.9 Paired comparisons of configuration costs

The repetition-level bootstrap addresses variability associated with the selection of facility configurations across training samples.

A separate paired analysis is used to examine the Monte Carlo uncertainty in the estimated cost difference between two particular configurations.

These comparisons were added after examining the main experimental results and are therefore exploratory.

#### 7.9.1 Selection of configurations for comparison

For each city, the reference configuration is compared with:

- The deterministic mean-demand configuration.
- The greedy benchmark configuration.
- The most frequently selected non-reference configuration across all successful training repetitions.

The most frequent non-reference configuration is identified by counting its occurrences across all investigated scenario counts within the city.

If multiple non-reference configurations have the same maximum frequency, the implementation uses a deterministic lexicographic tie-breaking rule.

The frequency criterion is based on facility-selection outcomes rather than the estimated cost of the alternative configuration.

However, the decision to include this additional comparison was made after examining the completed experimental results.

The comparison is therefore not treated as a pre-specified confirmatory analysis.

#### 7.9.2 Scenario-level paired cost differences

Let $\boldsymbol{y}^{A}$ and $\boldsymbol{y}^{B}$ denote two fixed facility configurations.

Their total costs under final evaluation scenario $s$ are


```math
C_s^{A}
=
\sum_{i\in I}f_i y_i^{A}
+
Q\left(
\boldsymbol{y}^{A},
\widetilde{\boldsymbol{d}}^{(s)}
\right)
```


and


```math
C_s^{B}
=
\sum_{i\in I}f_i y_i^{B}
+
Q\left(
\boldsymbol{y}^{B},
\widetilde{\boldsymbol{d}}^{(s)}
\right).
```


Both configurations are evaluated under the same demand realization.

The paired cost difference is defined as


```math
d_s=C_s^{B}-C_s^{A},
\qquad s=1,\ldots,M.
```


When configuration $A$ is the reference configuration, a positive difference indicates that configuration $B$ is more expensive.

The mean paired cost difference is


```math
\overline{d}
=
\frac{1}{M}
\sum_{s=1}^{M}d_s.
```


By linearity,


```math
\overline{d}
=
\widetilde{F}(\boldsymbol{y}^{B})
-
\widetilde{F}(\boldsymbol{y}^{A}).
```


The paired mean difference is therefore equal to the difference between the two configurations' final-evaluation costs.

#### 7.9.3 Paired standard error

The sample standard deviation of the scenario-level differences is


```math
s_d
=
\sqrt{
\frac{1}{M-1}
\sum_{s=1}^{M}
(d_s-\overline{d})^2
}.
```


The paired standard error is


```math
\mathrm{SE}(\overline{d})
=
\frac{s_d}{\sqrt{M}}.
```


For the final evaluation sample,


```math
M=10000.
```


The paired calculation accounts for the dependence between the costs of the two configurations under common demand scenarios.

In particular,


```math
\mathrm{Var}(C_s^{B}-C_s^{A})
=
\mathrm{Var}(C_s^{B})
+
\mathrm{Var}(C_s^{A})
-
2\mathrm{Cov}(C_s^{A},C_s^{B}).
```


When the costs of the two configurations respond similarly to demand fluctuations, their covariance is positive and pairing can substantially reduce the variance of the estimated cost difference.

This is particularly useful when comparing configurations whose expected costs are close.

#### 7.9.4 Paired confidence interval

An approximate normal 95% confidence interval for the mean cost difference is calculated as


```math
\left[
\overline{d}
-
1.96\frac{s_d}{\sqrt{M}},
\quad
\overline{d}
+
1.96\frac{s_d}{\sqrt{M}}
\right].
```


The use of a large evaluation sample and the finite variance of the scenario-level cost differences provide the basis for this normal approximation.

An interval lying entirely above zero indicates evidence, under the fixed-comparison interpretation, that configuration $B$ has a higher expected cost than configuration $A$.

An interval containing zero indicates that the comparison does not establish a nonzero expected cost difference at the nominal confidence level.

It does not establish that the configurations have identical expected costs or that they satisfy a formal economic equivalence criterion.

The final evaluation scenarios were generated independently of the samples used to select the facility configurations.

Nevertheless, the specific set of reported comparisons was chosen after examining the experimental results, including the final-evaluation summaries.

The reported intervals do not adjust for this post hoc reporting selection or for multiple comparisons.

They are therefore interpreted as exploratory Monte Carlo uncertainty estimates for the particular configurations being compared.

#### 7.9.5 Repeated benchmark configurations

A frequently selected non-reference configuration may coincide with one of the benchmark configurations.

When this occurs, the corresponding comparison rows represent the same pair of facility configurations evaluated on the same scenarios.

Such rows are retained under their respective comparison labels but are explicitly identified as duplicate configuration comparisons.

They do not constitute independent statistical evidence.

### 7.10 Exploratory comparisons of reference-selection proportions

The primary analysis reports reference-selection proportions and their individual Wilson intervals.

However, these intervals do not directly quantify the uncertainty associated with changes in selection probability between scenario counts.

An additional exploratory analysis is therefore conducted using differences between adjacent proportions and a test for an increasing trend.

#### 7.10.1 Differences between adjacent scenario counts

Consider two adjacent investigated scenario counts,


```math
N_1<N_2.
```


Let their observed reference-selection proportions be


```math
\widehat{p}_1=\frac{k_1}{R_1}
```


and


```math
\widehat{p}_2=\frac{k_2}{R_2}.
```


The estimated change in reference-selection probability is


```math
\widehat{\Delta}
=
\widehat{p}_2-\widehat{p}_1.
```


A positive value indicates that the reference configuration is selected more frequently at the larger scenario count.

A negative value indicates a reduction in observed reference-selection frequency.

The difference can also be expressed in percentage points:


```math
\widehat{\Delta}_{\mathrm{pp}}
=
100(\widehat{p}_2-\widehat{p}_1).
```


For example, an increase from 0.30 to 0.50 corresponds to an increase of 20 percentage points.

This is distinct from a relative percentage increase.

Since the training samples are generated separately for different scenario counts, the proportions are treated as estimates from independent groups, conditional on the fixed city and reference configuration.

#### 7.10.2 Newcombe confidence intervals

Newcombe's method 10 is used to construct approximate confidence intervals for the difference between two independent proportions.

Let


```math
[L_1,U_1]
```


and


```math
[L_2,U_2]
```


denote the Wilson intervals for the two proportions at the required individual confidence level.

The lower endpoint of the Newcombe interval is


```math
L_{\Delta}
=
\widehat{\Delta}
-
\sqrt{
(\widehat{p}_2-L_2)^2
+
(U_1-\widehat{p}_1)^2
}.
```


The upper endpoint is


```math
U_{\Delta}
=
\widehat{\Delta}
+
\sqrt{
(U_2-\widehat{p}_2)^2
+
(\widehat{p}_1-L_1)^2
}.
```


The resulting interval is


```math
[L_{\Delta},U_{\Delta}].
```


This procedure directly estimates uncertainty in the difference between the two reference-selection probabilities.

It avoids relying on visual overlap between the individual Wilson intervals as a substitute for an interval for their difference.

#### 7.10.3 Adjustment for multiple adjacent comparisons

Several adjacent scenario-count comparisons are conducted within each city.

To account for multiplicity, a Bonferroni adjustment is applied separately to the family of adjacent comparisons belonging to each city.

Let


```math
\alpha=0.05
```


denote the nominal family-level error rate, and let $K_c$ denote the number of adjacent comparisons in city $c$.

The individual significance level is


```math
\alpha_c^{\mathrm{ind}}
=
\frac{\alpha}{K_c}.
```


The corresponding individual confidence level is


```math
1-\frac{\alpha}{K_c}.
```


The normal critical value used in the Wilson calculations is


```math
z_c
=
\Phi^{-1}
\left(
1-\frac{\alpha}{2K_c}
\right),
```


where $\Phi^{-1}$ is the inverse standard normal distribution function.

The adjustment settings are summarized below.

| City seed | Number of adjacent comparisons | Individual confidence level |
|---:|---:|---:|
| 2024 | 4 | 98.75% |
| 2025 | 2 | 97.50% |
| 2026 | 2 | 97.50% |

The adjustment is intended to control the family-wise error rate within each city.

However, because the underlying Newcombe intervals have approximate rather than exact finite-sample coverage, the adjusted intervals should not be described as exact simultaneous confidence guarantees.

The adjustment does not cover comparisons across different cities, the trend tests described below or the post hoc decision to conduct the exploratory analysis.

### 7.11 Cochran-Armitage trend test

Adjacent comparisons examine changes between individual scenario counts.

A separate Cochran-Armitage trend test is used to assess whether reference-selection probability exhibits an overall increasing association with scenario sample size.

For a fixed city, let


```math
N_1<N_2<\cdots<N_L
```


denote the investigated scenario counts.

Let $k_{\ell}$ denote the number of reference selections and $R_{\ell}$ the number of training repetitions at scenario count $N_{\ell}$.

The observed proportion is


```math
\widehat{p}_{\ell}
=
\frac{k_{\ell}}{R_{\ell}}.
```


The pooled reference-selection proportion is


```math
\overline{p}
=
\frac{
\sum_{\ell=1}^{L}k_{\ell}
}{
\sum_{\ell=1}^{L}R_{\ell}
}.
```


The test assigns the score


```math
w_{\ell}=\log(N_{\ell})
```


to each scenario count.

Logarithmic scores are used because the investigated scenario counts are approximately multiplicatively spaced.

This choice gives a meaningful representation of changes in scenario sample size without treating every adjacent pair as equally spaced.

The repetition-weighted mean score is


```math
\overline{w}
=
\frac{
\sum_{\ell=1}^{L}R_{\ell}w_{\ell}
}{
\sum_{\ell=1}^{L}R_{\ell}
}.
```


The standardized trend statistic is


```math
Z
=
\frac{
\sum_{\ell=1}^{L}
w_{\ell}
(k_{\ell}-R_{\ell}\overline{p})
}{
\sqrt{
\overline{p}(1-\overline{p})
\sum_{\ell=1}^{L}
R_{\ell}(w_{\ell}-\overline{w})^2
}
}.
```


Under the null hypothesis of equal reference-selection probabilities across scenario counts, the statistic is approximately standard normal, subject to the usual large-sample conditions.

The directional alternative is an increasing association between scenario sample size and reference-selection probability.

The corresponding one-sided p-value is


```math
p_{\mathrm{trend}}
=
1-\Phi(Z),
```


where $\Phi$ denotes the standard normal cumulative distribution function.

A large positive value of $Z$ provides evidence of an increasing association.

However, rejection of the null hypothesis does not establish that the population selection probability increases strictly between every adjacent pair of scenario counts.

The trend test and adjacent-proportion comparisons therefore address related but distinct questions.

The use of logarithmic scores and the decision to conduct the trend test were made after examining the main experimental results. The test is consequently treated as exploratory.

The Bonferroni adjustment applied to adjacent-proportion comparisons does not extend to these trend tests.

### 7.12 Exploratory comparison of the mean optimism gap

The pre-specified optimism hypothesis concerns the general tendency of the mean gap to decrease as the number of training scenarios increases.

An additional exploratory comparison examines the change in the mean gap between $N=100$ and $N=200$ in city 2024.

This comparison was motivated by the observed increase in the mean gap between these two scenario counts.

Let


```math
G_{100,1},\ldots,G_{100,50}
```


and


```math
G_{200,1},\ldots,G_{200,50}
```


denote the corresponding repetition-level gaps.

The observed difference is


```math
\widehat{\Delta}_G
=
\overline{G}_{200}
-
\overline{G}_{100}.
```


Because the training samples at the two scenario counts are generated separately, the two groups are resampled independently.

For each bootstrap repetition, 50 observations are drawn with replacement from each group.

The bootstrap difference is


```math
\Delta_G^{*(b)}
=
\overline{G}_{200}^{*(b)}
-
\overline{G}_{100}^{*(b)}.
```


The procedure uses 10,000 bootstrap repetitions and a fixed base random seed of 11.

A percentile 95% interval is obtained from the empirical 2.5th and 97.5th percentiles of the bootstrap differences.

The proportion of bootstrap differences that are nonpositive is also recorded:


```math
\widehat{q}
=
\frac{1}{B}
\sum_{b=1}^{B}
\mathbf{1}
\left\{
\Delta_G^{*(b)}\leq0
\right\}.
```


This quantity describes the proportion of bootstrap resamples in which the estimated mean gap at $N=200$ does not exceed that at $N=100$.

It is not interpreted as a conventional hypothesis-test p-value.

As with the primary bootstrap intervals, the analysis conditions on the fixed final evaluation sample.

The comparison is exploratory and does not establish whether the underlying expected optimism gap is monotonic in scenario sample size.

### 7.13 Distinction between sources of statistical uncertainty

The statistical procedures used in this investigation address different sources of uncertainty.

The Wilson intervals, repetition-level bootstrap intervals and exploratory reference-selection comparisons concern variability arising from independently generated training samples.

The paired cost intervals concern Monte Carlo variability arising from evaluating fixed facility configurations on a finite sample of demand scenarios.

The screening and runner-up diagnostics concern separation between configurations on the samples used to construct the reference plan.

These sources of uncertainty should not be treated as interchangeable.

| Statistical procedure | Source of uncertainty or diagnostic purpose |
|---|---|
| Wilson interval | Reference-selection probability across training repetitions |
| Repetition-level bootstrap | Variability of cost summaries across training repetitions |
| Paired cost interval | Monte Carlo uncertainty in the cost difference between fixed configurations |
| Newcombe interval | Difference between reference-selection probabilities |
| Cochran-Armitage test | Increasing association between scenario count and reference-selection probability |
| Screening diagnostics | Separation between retained and excluded configurations on the reference data |
| Runner-up paired standard error | Separation between leading finalists on the reference sample |

The use of a common final evaluation sample ensures consistent comparisons between configurations.

However, it also means that their estimated realized costs share the same evaluation scenarios.

The repetition-level bootstrap does not account for the uncertainty associated with this common evaluation sample.

Similarly, the paired cost intervals do not describe the variability of the configurations selected by future training samples.

None of these procedures jointly quantifies uncertainty arising from training samples, reference-plan construction, evaluation scenarios, demand-model parameters and city generation.

The cross-city investigation is therefore interpreted as a comparison of observed patterns across three fixed synthetic instances rather than a formal population-level inference over arbitrary cities.

### 7.14 Computational implementation and reproducibility

The primary evaluation metrics and statistical intervals are implemented in `src/analyze.py`.

This module reads the evaluated optimization results and the corresponding reference-plan information, retains runs with solver status 0 and produces:

- Summary metrics for each scenario count.
- Individual facility-selection frequencies.
- Wilson confidence intervals for reference-selection proportions.
- Bootstrap intervals for the selected cost statistics.
- Figures describing structural stability and economic performance.

The paired configuration comparisons are implemented in `src/paired_comparisons.py`.

The exploratory adjacent-proportion comparisons and trend tests are implemented in `src/exploratory_share_analysis.py`.

The exploratory comparison of the mean optimism gap is implemented in `src/exploratory_gap.py`.

The cross-city consolidation is implemented in `src/cross_city.py`.

The reported summary tables are generated using `src/report_tables.py` and are available in [report_tables.md](report_tables.md).

The statistical settings used in the analysis are summarized below.

| Setting | Value |
|---|---|
| Training repetitions per city-size combination | 50 |
| Final evaluation scenarios per city | 10,000 |
| Standard confidence level | 95% |
| Reference-selection interval | Wilson score interval |
| Primary bootstrap method | Percentile bootstrap |
| Primary bootstrap repetitions | 10,000 |
| Primary bootstrap base seed | 7 |
| Paired cost interval | Normal approximation using paired standard error |
| Adjacent-proportion interval | Newcombe method 10 |
| Multiplicity adjustment | Bonferroni, separately within each city |
| Trend test | One-sided Cochran-Armitage test |
| Trend scores | Logarithm of scenario sample size |
| Exploratory gap bootstrap repetitions | 10,000 |
| Exploratory gap bootstrap base seed | 11 |

The primary metrics follow the version-controlled experimental protocol. The additional paired comparisons, adjacent-proportion intervals, trend tests and mean-gap comparison are reported separately as exploratory analyses.

This distinction is maintained when interpreting the computational results.

---

## 8. Computational results

The computational investigation comprises 550 optimization runs across three synthetic city instances and 11 city-size combinations. The results are examined in terms of structural decision stability, promised and realized costs, optimism gaps and economic performance relative to the reference configurations.

The numerical results supporting this section are documented in [report_tables.md](report_tables.md), which is generated from the saved experimental results using `src/report_tables.py`.

### 8.1 Experimental completion and numerical verification

All 550 scheduled optimization runs were completed successfully, with solver status 0 in every case. The solutions were therefore reported as optimal within the specified solver tolerances.

| City seed | Scenario counts | Repetitions per count | Completed runs | Completion rate |
|---:|---|---:|---:|---:|
| 2024 | 10, 20, 50, 100, 200 | 50 | 250 | 100% |
| 2025 | 10, 50, 100 | 50 | 150 | 100% |
| 2026 | 10, 50, 100 | 50 | 150 | 100% |
| Total | | | 550 | 100% |

No optimization runs were excluded from the statistical analysis because of solver failure or incomplete termination.

The successful completion of all scheduled runs is important because it ensures that comparisons between scenario counts are based on the same number of training repetitions. In particular, the results are not affected by the selective exclusion of optimization runs that failed to produce an acceptable solution.

The computational implementation was also subjected to numerical verification. For each city, the cost evaluator was checked against the original second-stage recourse linear programs using five facility configurations.

The largest absolute discrepancies observed in these comparisons were as follows.

| City seed | Maximum absolute discrepancy |
|---:|---:|
| 2024 | $5.46\times10^{-12}$ |
| 2025 | $7.28\times10^{-12}$ |
| 2026 | $7.28\times10^{-12}$ |

The discrepancies are negligible relative to the magnitude of the evaluated costs and are consistent with floating-point numerical error.

These checks provide evidence that the evaluation procedure reproduces the original recourse formulation for the configurations and scenarios examined.

The repository also contains 163 automated tests, all of which passed at the recorded reporting checkpoint. These tests cover mathematical model verification, demand generation, optimization, cost evaluation, statistical analysis and consistency checks for the reported results.

Although these checks do not constitute a formal proof of correctness for every possible input, they provide several independent checks on the reliability of the computational framework.

### 8.2 Structural decision stability

The first question concerns whether increasing the number of training scenarios improves the reproducibility of facility-opening decisions.

Three complementary measures are examined: the proportion of repetitions selecting the reference configuration, the number of distinct configurations and the mean Hamming distance from the reference configuration.

#### 8.2.1 Reference-selection frequency

The observed reference-selection proportions are presented below.

| City seed | N = 10 | N = 20 | N = 50 | N = 100 | N = 200 |
|---:|---:|---:|---:|---:|---:|
| 2024 | 18% | 28% | 32% | 56% | 80% |
| 2025 | 34% | — | 50% | 66% | — |
| 2026 | 26% | — | 88% | 98% | — |

A dash indicates a scenario count that was not investigated for the corresponding city.

The observed reference-selection proportion increases with scenario sample size in all three cities. However, the rate of improvement differs substantially between instances.

For city 2024, the reference configuration is selected in only 9 of the 50 repetitions at $N=10$. This increases to 16 repetitions at $N=50$, 28 repetitions at $N=100$ and 40 repetitions at $N=200$.

Even at the largest investigated scenario count, 10 of the 50 repetitions select a configuration different from the reference configuration.

City 2025 exhibits a more gradual improvement. The reference-selection proportion increases from 34% at $N=10$ to 50% at $N=50$ and 66% at $N=100$.

At $N=100$, approximately one-third of the training repetitions still select an alternative configuration.

City 2026 exhibits the strongest improvement in structural stability. The reference-selection proportion increases from 26% at $N=10$ to 88% at $N=50$ and reaches 98% at $N=100$.

Thus, only one of the 50 repetitions at $N=100$ selects a configuration different from the reference configuration.

At the common scenario count of $N=100$, the observed reference-selection proportions are 56%, 66% and 98% for cities 2024, 2025 and 2026, respectively.

The same number of training scenarios therefore produces substantially different levels of structural stability across the three instances.

The results suggest that the number of scenarios required to obtain reproducible facility-opening decisions depends on the characteristics of the underlying optimization problem.

#### 8.2.2 Uncertainty in reference-selection proportions

The observed selection proportions are estimates based on 50 independent training repetitions.

Consequently, differences between observed proportions should be interpreted alongside their Wilson confidence intervals.

The individual approximate 95% Wilson intervals are reported in Table 4 of [report_tables.md](report_tables.md).

The intervals are particularly relevant when comparing neighboring scenario counts, where an observed increase may be small relative to the uncertainty associated with 50 repetitions.

For example, the reference-selection proportion in city 2024 increases from 28% at $N=20$ to 32% at $N=50$. This four-percentage-point increase is much smaller than the increase observed between $N=50$ and $N=100$.

The descriptive results indicate an increasing pattern, but they do not establish that every adjacent increase represents a statistically distinguishable change in the underlying selection probability.

Formal exploratory comparisons between adjacent scenario counts and tests for an overall increasing trend are presented in Section 9.

#### 8.2.3 Number of distinct facility configurations

The number of distinct configurations obtained across the 50 training repetitions provides a complementary measure of structural stability.

| City seed | N = 10 | N = 20 | N = 50 | N = 100 | N = 200 |
|---:|---:|---:|---:|---:|---:|
| 2024 | 6 | 5 | 4 | 4 | 4 |
| 2025 | 17 | — | 3 | 2 | — |
| 2026 | 12 | — | 5 | 2 | — |

Configuration diversity decreases or remains unchanged as the number of training scenarios increases.

At $N=10$, city 2025 exhibits the greatest diversity, with 17 distinct configurations across 50 repetitions. This indicates that relatively small training samples can produce a wide range of facility-opening decisions.

Increasing the scenario count to 50 reduces the number of distinct configurations to three. At $N=100$, only two configurations remain.

City 2026 exhibits a similar reduction, from 12 distinct configurations at $N=10$ to five at $N=50$ and two at $N=100$.

City 2024 behaves differently. Although the number of distinct configurations decreases from six to four as the scenario count increases from 10 to 50, it remains at four for all subsequent investigated scenario counts.

Nevertheless, the reference-selection proportion continues to increase from 32% at $N=50$ to 80% at $N=200$.

This demonstrates that an unchanged number of distinct configurations does not necessarily imply an absence of improvement in structural stability.

The probability mass associated with the selected configurations can become increasingly concentrated around the reference configuration even when the number of distinct observed configurations remains unchanged.

The number of distinct configurations and the reference-selection proportion therefore capture different aspects of the distribution of facility-opening decisions.

#### 8.2.4 Mean Hamming distance

The mean Hamming distance provides information about how substantially the selected configurations differ from the reference configuration.

The results in Table 4 of [report_tables.md](report_tables.md) show that the mean Hamming distance decreases as the scenario count increases in all three cities.

This observation complements the increasing reference-selection proportions.

The improvement in structural stability is therefore not limited to an increasing frequency of exact reference selection. The selected configurations also become more similar to the reference configuration on average.

The Hamming-distance results must nevertheless be interpreted with care. Two configurations may have a small Hamming distance while exhibiting substantial differences in available capacity or transportation cost.

Conversely, replacing one facility with another may change two binary opening decisions without producing a meaningful difference in expected total cost.

The economic implications of these structural differences are examined in Sections 8.4 and 8.5.

#### 8.2.5 Cross-city interpretation

The three structural stability measures provide a consistent descriptive picture.

Increasing the number of scenarios improves agreement with the reference configuration, reduces the observed diversity of facility configurations and decreases the average distance from the reference configuration.

However, structural stability develops at different rates across the three instances.

City 2026 reaches a high level of reference agreement by $N=100$, whereas cities 2024 and 2025 retain appreciable variation in facility selection at the same scenario count.

The near-tie between the leading configurations in city 2025, identified during reference-plan construction, provides one possible explanation for the persistence of alternative facility configurations.

When competing configurations have similar expected costs, relatively small changes in the sampled recourse costs may alter their ranking.

This possibility is examined more directly through the paired out-of-sample cost comparisons.

### 8.3 Promised costs, realized costs and sampling optimism

The second part of the analysis examines the relationship between the objective values obtained during optimization and the costs estimated on independent evaluation scenarios.

The promised cost reflects the objective value of the sampled optimization problem. The realized cost reflects the estimated out-of-sample performance of the selected facility configuration.

#### 8.3.1 Behavior of promised and realized costs

The mean realized cost decreases with increasing scenario sample size in all three cities.

For city 2024, the mean realized costs are:

| Number of scenarios | Mean realized cost |
|---:|---:|
| 10 | 6,037.3 |
| 20 | 6,017.6 |
| 50 | 6,009.3 |
| 100 | 5,996.8 |
| 200 | 5,983.3 |

The decrease indicates that larger training samples generally produce configurations with better estimated out-of-sample economic performance in this instance.

The same directional pattern is observed in cities 2025 and 2026.

The behavior of the mean promised cost is somewhat different.

In each city, the mean promised cost initially increases with scenario sample size but decreases slightly at the largest investigated scenario count.

Nevertheless, the mean promised cost remains below the mean realized cost at every investigated city-size combination.

The two cost estimates generally become closer as the number of scenarios increases, although the reduction in their difference is not strictly monotonic.

The complete promised-cost and realized-cost statistics, including their standard deviations and bootstrap confidence intervals for the means, are presented in Table 5 of [report_tables.md](report_tables.md).

#### 8.3.2 Magnitude of the optimism gap

The mean optimism gap is calculated as the average difference between realized and promised costs across the training repetitions.

To facilitate comparison across cities, the gap is also expressed as a percentage of the corresponding reference configuration's final-evaluation cost.

| City seed | N = 10 | N = 20 | N = 50 | N = 100 | N = 200 |
|---:|---:|---:|---:|---:|---:|
| 2024 | 5.00% | 2.60% | 1.36% | 0.14% | 0.50% |
| 2025 | 3.61% | — | 0.66% | 0.69% | — |
| 2026 | 4.84% | — | 0.62% | 0.28% | — |

At $N=10$, the mean optimism gap represents approximately 3.61% to 5.00% of the reference cost across the three cities.

This indicates that optimization using a small number of demand scenarios can produce a substantially optimistic estimate of the cost of the selected configuration.

By $N=50$, the normalized mean gap has decreased to approximately 1.36% in city 2024, 0.66% in city 2025 and 0.62% in city 2026.

At $N=100$, the corresponding values are approximately 0.14%, 0.69% and 0.28%.

The largest reductions in the mean gap occur between the smaller investigated scenario counts.

The improvements at larger scenario counts are less uniform, particularly in cities 2024 and 2025.

#### 8.3.3 Statistical uncertainty in the mean optimism gap

At $N=10$, the individual 95% percentile bootstrap intervals for the mean optimism gap exclude zero in all three cities.

The bootstrap confidence interval excludes zero, providing evidence of a positive mean optimism gap at this scenario count, conditional on the fixed final evaluation sample.

At scenario counts of 50 or more, the results are less uniform.

Of the seven investigated settings satisfying $N\geq50$, four have bootstrap confidence intervals containing zero.

The three settings whose intervals exclude zero are:

- City 2024 at $N=50$.
- City 2024 at $N=200$.
- City 2025 at $N=100$.

The results indicate that the mean optimism gap becomes smaller relative to its sampling uncertainty at several of the larger scenario counts.

However, an interval containing zero does not establish that the expected optimism gap is exactly zero.

Similarly, the individual intervals should not be interpreted as simultaneous confidence statements across all investigated settings.

The intervals quantify variability across training repetitions conditional on the fixed final evaluation sample.

The complete gap estimates, standard errors, bootstrap intervals and frequencies of negative gaps are provided in Table 6 of [report_tables.md](report_tables.md).

#### 8.3.4 Nonmonotonic behavior at larger scenario counts

Although the mean optimism gap generally decreases as the scenario count increases, the observed pattern is not strictly monotonic.

In city 2024, the mean gap decreases from approximately 298.67 cost units at $N=10$ to 8.10 cost units at $N=100$.

It then increases to approximately 29.86 cost units at $N=200$.

The observed increase is


```math
\widehat{\Delta}_G
=
\overline{G}_{200}
-
\overline{G}_{100}
\approx21.76.
```


This increase is examined using the exploratory independent-group bootstrap procedure described in Section 7.12.

The results are summarized below.

| Statistic | Result |
|---|---:|
| Mean gap at N = 100 | 8.10 |
| Mean gap at N = 200 | 29.86 |
| Observed difference | 21.76 |
| Bootstrap 95% interval | -31.11 to 74.15 |
| Bootstrap proportion of nonpositive differences | 0.2079 |

The bootstrap interval contains zero and includes both negative and positive differences.

Consequently, the observed increase does not establish that the underlying expected optimism gap is larger at $N=200$ than at $N=100$.

The bootstrap proportion of nonpositive differences is reported as a descriptive feature of the bootstrap distribution and is not interpreted as a conventional p-value.

The increase in the observed mean gap can be understood by examining its two components.

Between $N=100$ and $N=200$, the mean promised cost decreases by approximately 35.29 cost units, whereas the mean realized cost decreases by approximately 13.52 cost units.

Since


```math
\overline{G}_{N}
=
\overline{C}_{N}
-
\overline{P}_{N},
```


the change in the mean gap satisfies


```math
\begin{aligned}
\overline{G}_{200}-\overline{G}_{100}
&=
(\overline{C}_{200}-\overline{C}_{100})\\
&\quad-
(\overline{P}_{200}-\overline{P}_{100})\\
&\approx
-13.52-(-35.29)\\
&\approx21.77.
\end{aligned}
```


The small difference between this calculation and the reported value of 21.76 results from rounding.

The larger observed gap at $N=200$ therefore occurs because the mean promised cost decreases more than the mean realized cost.

This does not indicate that the configurations selected at $N=200$ have worse economic performance. In fact, their mean realized cost is lower than that of the configurations selected at $N=100$.

The observation illustrates why the optimism gap and realized cost must be examined separately.

A similar, though smaller, increase in the normalized mean gap occurs in city 2025 between $N=50$ and $N=100$.

The results support a broad reduction in optimism as scenario sample size increases, particularly from small scenario counts, but do not establish a strictly decreasing relationship at every investigated count.

The exploratory bootstrap output for city 2024 is preserved in [exploratory_gap_n100_vs_n200.txt](../results/exploratory_gap_n100_vs_n200.txt).

### 8.4 Economic stability and relative excess cost

Structural stability describes whether similar facility configurations are repeatedly selected.

Economic stability concerns whether the selected configurations have similar and favorable out-of-sample costs.

The distinction is examined using the mean, median, empirical 95th percentile and maximum relative excess costs over the reference configuration.

#### 8.4.1 Mean relative excess cost

The mean relative excess cost decreases with increasing scenario sample size in all three cities.

For city 2024, it decreases from approximately 1.06% at $N=10$ to 0.16% at $N=200$.

For city 2025, it decreases from approximately 2.05% at $N=10$ to 0.0015% at $N=100$.

For city 2026, it decreases from approximately 2.74% at $N=10$ to 0.04% at $N=100$.

These reductions indicate that larger training samples produce configurations whose average estimated costs are increasingly close to the corresponding reference costs.

The economic improvement is particularly pronounced in cities 2025 and 2026.

At $N=100$, both cities exhibit mean relative excess costs close to zero. However, their reference-selection proportions differ considerably: 66% in city 2025 and 98% in city 2026.

This contrast demonstrates that a high level of economic stability can be achieved without an equally high level of structural stability.

In city 2025, alternative configurations continue to be selected relatively frequently, yet their contribution to the mean relative excess cost is negligible in magnitude.

In city 2026, the low mean relative excess cost is accompanied by almost complete agreement with the reference configuration.

The two cities therefore achieve similar levels of average economic performance through different patterns of facility selection.

#### 8.4.2 Median relative excess cost

The median relative excess cost is below the pre-specified threshold of 2% at every investigated city-size combination.

This indicates that the typical configuration selected by the SAA procedure has an estimated out-of-sample cost reasonably close to that of the reference configuration, even at the smaller investigated scenario counts.

However, the observed medians alone do not establish that the corresponding population medians are below 2%.

The bootstrap intervals for the median, reported in Table 7 of [report_tables.md](report_tables.md), must also be considered.

Furthermore, the median describes the central part of the observed distribution and does not adequately characterize the risk of selecting a relatively expensive configuration.

This distinction is important because a scenario count can produce satisfactory economic performance in most repetitions while occasionally selecting a substantially more costly configuration.

#### 8.4.3 Upper-tail economic performance

The empirical 95th percentile and maximum relative excess costs reveal behavior that is not apparent from the median alone.

At $N=10$, the results are:

| City seed | Mean relative excess | Empirical 95th percentile | Maximum relative excess |
|---:|---:|---:|---:|
| 2024 | 1.06% | 1.39% | 8.11% |
| 2025 | 2.05% | 7.43% | 9.34% |
| 2026 | 2.74% | 6.32% | 6.97% |

Although the mean relative excess costs are comparatively modest, some training samples produce configurations with considerably higher estimated costs.

In city 2024, the maximum relative excess cost is approximately 8.11%, despite a mean of only 1.06% and an empirical 95th percentile of approximately 1.39%.

This indicates that the mean and the 95th percentile do not fully reflect the most unfavorable observed outcome.

City 2025 exhibits a different pattern. Its empirical 95th percentile is approximately 7.43%, with a maximum of approximately 9.34%.

The relatively high upper percentile indicates that unfavorable configurations are not restricted to the single largest observation.

City 2026 also exhibits appreciable upper-tail costs, with an empirical 95th percentile of approximately 6.32% and a maximum of approximately 6.97%.

These results demonstrate the importance of examining the distribution of economic outcomes rather than relying exclusively on mean or median performance.

#### 8.4.4 Changes in upper-tail performance with scenario sample size

Increasing the number of scenarios generally reduces the severity of the unfavorable economic outcomes observed in the training repetitions.

At $N=50$, the maximum relative excess costs are approximately:

| City seed | Maximum relative excess at N = 10 | Maximum relative excess at N = 50 |
|---:|---:|---:|
| 2024 | 8.11% | 1.39% |
| 2025 | 9.34% | 1.14% |
| 2026 | 6.97% | 6.32% |

The reduction is substantial in cities 2024 and 2025.

For city 2024, the maximum observed relative excess cost decreases from approximately 8.11% at $N=10$ to 1.39% at $N=50$.

For city 2025, it decreases from approximately 9.34% to 1.14%.

City 2026 exhibits a smaller reduction in its maximum observed excess cost between these scenario counts.

The maximum at $N=50$ is approximately 6.32%, which matches the estimated relative excess cost of its mean-demand configuration.

That configuration was selected in 11 of the 150 training repetitions conducted for city 2026.

The persistence of this relatively costly alternative is relevant when considering the economic reliability of smaller scenario samples.

Nevertheless, the matching cost values alone are not sufficient to establish the identity of every upper-tail observation without examining the corresponding repetition-level configurations.

The complete distributional summaries are reported in Table 7 of [report_tables.md](report_tables.md).

These results indicate that increasing scenario sample size can improve economic reliability not only by reducing average costs but also by reducing the occurrence or severity of unfavorable configurations.

However, the empirical upper percentiles and maxima are based on 50 repetitions per setting. They should not be interpreted as guaranteed bounds on future outcomes.

### 8.5 Paired comparisons of alternative configurations

The relative excess cost summaries establish that structural differences do not always correspond to substantial economic differences.

To investigate this observation more directly, paired comparisons are conducted between the reference configuration and the most frequently selected non-reference configuration in each city.

Additional paired comparisons are conducted for the deterministic mean-demand and greedy benchmark configurations.

All comparisons use the same 10,000 final evaluation scenarios within the corresponding city.

#### 8.5.1 Most frequently selected alternative configurations

The most frequently selected non-reference configurations are presented below.

| City seed | Reference configuration | Most frequent non-reference configuration |
|---:|---|---|
| 2024 | 0, 2, 3, 10, 11 | 0, 3, 5, 10, 11 |
| 2025 | 1, 3, 7, 9, 10 | 0, 1, 3, 9, 10 |
| 2026 | 0, 3, 4, 6, 8 | 0, 4, 6, 8 |

The corresponding configurations exhibit different types of structural disagreement.

In city 2024, facility 2 is replaced by facility 5.

In city 2025, facility 7 is replaced by facility 0.

In city 2026, facility 3 is removed without introducing another facility.

Consequently, the Hamming distances from the respective reference configurations are two, two and one.

The paired cost comparisons reveal that these structural differences have substantially different economic consequences.

#### 8.5.2 City 2024

The most frequently selected non-reference configuration in city 2024 opens facilities


```math
\{0,3,5,10,11\}.
```


The reference configuration opens facilities


```math
\{0,2,3,10,11\}.
```


The two configurations differ in two binary opening decisions.

Their estimated mean paired cost difference is approximately 26.29 cost units, with a paired standard error of approximately 3.32 cost units.

The alternative configuration has an estimated cost approximately 0.44% higher than that of the reference configuration.

The corresponding paired confidence interval lies entirely above zero.

Under the fixed-comparison interpretation, this provides evidence that the alternative configuration has a higher expected cost than the reference configuration.

Nevertheless, the magnitude of the estimated difference is comparatively small.

The result indicates that a change in facility selection need not produce a substantial deterioration in economic performance, even when the difference in expected cost is distinguishable from zero at the nominal confidence level.

#### 8.5.3 City 2025

The most frequently selected non-reference configuration in city 2025 opens facilities


```math
\{0,1,3,9,10\}.
```


The reference configuration opens facilities


```math
\{1,3,7,9,10\}.
```


The configurations share four open facilities and differ through the replacement of facility 7 with facility 0.

Their Hamming distance is two.

The alternative configuration is also the runner-up identified during the construction of the large-sample reference plan.

On the independent final evaluation sample, the paired comparison gives:

| Statistic | Result |
|---|---:|
| Estimated mean cost difference | 0.25 |
| Paired standard error | 1.00 |
| Approximate 95% confidence interval | -1.70 to 2.20 |
| Relative estimated cost difference | 0.0043% |

The estimated cost difference is extremely small relative to the reference configuration's final-evaluation cost of approximately 5,781.94 cost units.

Expressing the endpoints of the paired interval relative to this observed reference cost gives approximately


```math
-0.0295\%
\quad\text{to}\quad
0.0381\%.
```


These percentages are a rescaling of the paired cost-difference interval using the observed reference cost as the denominator.

The interval contains zero, so the comparison does not establish a nonzero expected cost difference between the two configurations.

However, this does not establish exact equality or formal economic equivalence.

The result nevertheless provides strong descriptive evidence that the two configurations have very similar estimated out-of-sample costs under the specified demand model.

At $N=100$, the reference configuration is selected in 33 of the 50 training repetitions, while the alternative configuration is selected in the remaining 17 repetitions.

Thus, the facility-opening decisions remain variable even though the estimated economic difference between the two configurations is negligible in magnitude.

This result provides a particularly clear illustration of the distinction between structural and economic stability.

A decision maker concerned only with expected total cost may have little reason to distinguish between these configurations on the basis of the estimated costs alone.

A decision maker requiring reproducible facility locations, however, may still regard the continued variation in facility selection as undesirable.

The importance of structural instability therefore depends partly on the practical consequences of changing facility-opening decisions, beyond the expected cost represented in the optimization model.

#### 8.5.4 City 2026

The most frequently selected non-reference configuration in city 2026 opens facilities


```math
\{0,4,6,8\}.
```


The reference configuration opens facilities


```math
\{0,3,4,6,8\}.
```


The alternative configuration differs from the reference configuration only through the omission of facility 3.

Its Hamming distance from the reference configuration is therefore one.

Despite this relatively small structural difference, its estimated mean paired cost difference is approximately 397.16 cost units, with a paired standard error of approximately 17.19 cost units.

The estimated relative cost difference is approximately 6.32%.

The paired confidence interval lies entirely above zero.

Unlike the alternative configurations in cities 2024 and 2025, this configuration exhibits a substantial economic disadvantage relative to the reference configuration.

The alternative configuration also coincides with the deterministic mean-demand benchmark.

Consequently, the most-frequent-alternative comparison and the mean-demand comparison represent the same pair of facility configurations evaluated on the same scenarios.

They are retained under their respective comparison labels in Table 8 of [report_tables.md](report_tables.md), but they do not constitute independent comparisons.

The result for city 2026 is important because it shows that a small Hamming distance does not necessarily imply a small economic difference.

Removing a single facility may substantially affect the recourse cost through changes in available capacity and the allocation of demand.

The present comparison establishes the total estimated cost difference. It does not separately identify the contribution of transportation costs, unmet-demand penalties and fixed opening costs to that difference.

#### 8.5.5 Comparison of structural and economic differences

The paired comparisons are summarized below.

| City seed | Hamming distance | Mean paired cost difference | Paired SE | Relative cost difference |
|---:|---:|---:|---:|---:|
| 2024 | 2 | 26.29 | 3.32 | 0.4401% |
| 2025 | 2 | 0.25 | 1.00 | 0.0043% |
| 2026 | 1 | 397.16 | 17.19 | 6.3171% |

The comparison reveals that Hamming distance alone is insufficient to characterize the economic significance of structural instability.

Cities 2024 and 2025 both exhibit a Hamming distance of two between the reference configuration and the most frequently selected alternative. However, their estimated relative cost differences differ substantially.

City 2026 exhibits a smaller Hamming distance of one, yet its estimated relative cost difference is considerably larger than those of the other two cities.

The relationship between structural disagreement and economic performance therefore depends on which facilities are opened or closed, rather than solely on the number of differing binary decisions.

This observation is particularly relevant when considering decision-stabilization methods.

A method that reduces the number of changes in facility-opening decisions may improve structural stability without necessarily producing a corresponding improvement in expected cost.

Conversely, preventing the omission of a particular economically important facility may provide a substantial improvement even if the resulting reduction in Hamming distance is small.

These results motivate the joint assessment of structural and economic stability in subsequent investigations.

### 8.6 Comparison with deterministic and greedy benchmarks

The benchmark results provide an additional perspective on the economic performance of the scenario-based optimization approach.

The deterministic mean-demand benchmark accounts for expected demand but does not explicitly incorporate demand variability during facility selection.

The greedy benchmark selects facilities according to fixed opening cost per unit of capacity.

The paired comparisons between these benchmarks and the reference configurations are summarized below.

| City seed | Benchmark | Mean paired cost difference | Relative cost difference |
|---:|---|---:|---:|
| 2024 | Mean demand | 622.90 | 10.43% |
| 2024 | Greedy | 1,030.74 | 17.25% |
| 2025 | Mean demand | 584.55 | 10.11% |
| 2025 | Greedy | 1,346.96 | 23.30% |
| 2026 | Mean demand | 397.16 | 6.32% |
| 2026 | Greedy | 863.64 | 13.74% |

The paired confidence intervals for these benchmark comparisons lie entirely above zero.

Under the fixed-comparison interpretation, the results indicate that both benchmark configurations have higher expected costs than the corresponding reference configurations.

The mean-demand benchmark has an estimated relative excess cost between approximately 6.32% and 10.43% across the three cities.

The greedy benchmark has an estimated relative excess cost between approximately 13.74% and 23.30%.

The difference between the reference and mean-demand configurations is particularly informative because both configurations are obtained using the same underlying facility location formulation.

Their principal distinction is the representation of demand during optimization.

The reference configuration is selected using a large collection of demand scenarios, whereas the mean-demand configuration is selected using a single scenario equal to expected demand.

The comparison therefore provides empirical evidence of the economic benefit of explicitly representing demand uncertainty in the investigated instances.

The greedy comparison additionally reflects the limitations of a selection rule that does not explicitly optimize transportation and recourse costs.

#### 8.6.1 Comparison with small-sample SAA solutions

The reference configuration is constructed using 5,000 demand scenarios, following the screening and refinement procedure described in Section 6.

However, a useful question is whether the economic advantage of scenario-based optimization remains apparent when substantially fewer scenarios are used.

At $N=10$, the mean relative excess costs of the SAA configurations are compared with the benchmark excess costs below.

| City seed | Mean SAA excess at N = 10 | Mean-demand excess | Greedy excess |
|---:|---:|---:|---:|
| 2024 | 1.06% | 10.43% | 17.25% |
| 2025 | 2.05% | 10.11% | 23.30% |
| 2026 | 2.74% | 6.32% | 13.74% |

Even at the smallest investigated scenario count, the average estimated cost of the SAA configurations is substantially lower than the costs of both benchmark configurations in all three cities.

This indicates that incorporating a relatively small number of demand scenarios can provide considerable economic benefits in these instances.

However, this conclusion concerns average performance across training repetitions.

It does not imply that every configuration selected using 10 scenarios outperforms both benchmarks.

In particular, the mean-demand configuration in city 2026 is itself selected by some of the stochastic optimization runs.

The economic advantage of small-sample SAA must therefore be considered alongside its variability and the possibility of unfavorable individual outcomes.

The comparison suggests that the principal challenge at small scenario counts is not simply achieving favorable average economic performance, but achieving that performance reliably across different training samples.

### 8.7 Combined interpretation of the computational results

The combined results are illustrated in the following cross-city comparison.

![Cross-city comparison of reference-selection frequency, normalized mean optimism gap and empirical 95th percentile of relative excess cost](../results/cross_city_fig.png)

*Figure: Comparison of structural stability, sampling optimism and upper-tail economic performance across the three synthetic cities at the common scenario counts of 10, 50 and 100. The reference-selection proportions are accompanied by individual Wilson 95% confidence intervals.*

The results reveal three related but distinct patterns.

First, structural stability improves as the number of training scenarios increases. The reference configuration is selected more frequently, the observed diversity of configurations decreases or remains unchanged, and the mean Hamming distance declines.

The rate of improvement nevertheless differs across cities, indicating that the scenario count alone does not determine the level of structural stability.

Second, the mean optimism gap generally decreases as the scenario count increases, particularly between the smaller investigated scenario counts.

The observed gap remains positive on average at every investigated setting, although its magnitude becomes small relative to its sampling uncertainty in several of the larger-sample settings.

The nonmonotonic behavior observed at larger scenario counts shows that a strictly decreasing relationship cannot be established from the present results.

Third, economic stability can emerge before structural decision stability.

City 2025 provides the clearest example: two different facility configurations continue to be selected at $N=100$, yet their estimated out-of-sample costs are extremely close.

City 2026 provides a contrasting example in which a smaller structural difference is associated with a much larger economic disadvantage.

Taken together, these observations demonstrate that structural instability cannot be interpreted adequately without considering the economic consequences of the alternative configurations.

The benchmark comparisons also show that scenario-based optimization produces favorable average economic performance relative to the deterministic mean-demand and greedy approaches, even when the number of training scenarios is small.

Nevertheless, the upper-tail cost results demonstrate that satisfactory average performance does not eliminate the possibility of selecting a substantially more expensive configuration.

The principal findings of the computational investigation are therefore not limited to the improvement obtained by increasing the number of scenarios.

They also concern the relationship between facility-selection variability, the reliability of sampled objective values and the economic consequences of alternative decisions.

These relationships provide the basis for investigating whether alternative scenario-generation and decision-stabilization methods can improve reliability without requiring a substantial increase in scenario sample size.

The conclusions remain conditional on the three synthetic city instances, the specified demand distribution, the finite number of training repetitions and the approximate reference configurations used in this investigation.

The paired comparisons are exploratory, and their intervals do not account for the post hoc choice of reported comparisons. They do not establish global optimality or formal economic equivalence.

The statistical evidence for changes in reference-selection probability is examined separately in the next Section.
---

## 9. Exploratory analysis of reference-selection probabilities

The descriptive results in Section 8 show an increasing reference-selection frequency with scenario sample size in all three cities. However, the observed proportions are subject to sampling variability because each experimental setting contains only 50 training repetitions.

An exploratory statistical analysis was therefore conducted to examine whether the observed improvements are distinguishable from sampling variation.

Two complementary approaches are considered:

- Pairwise comparisons between adjacent scenario counts using Newcombe confidence intervals for differences between independent proportions.
- An overall assessment of the relationship between scenario sample size and reference-selection probability using the Cochran–Armitage trend test.

These analyses were introduced after the main experimental results had been examined and were not part of the original frozen experimental protocol. They are therefore interpreted as exploratory rather than confirmatory.

### 9.1 Statistical formulation

For a fixed city and scenario sample size $N$, let


```math
I_{N,r}
=
\begin{cases}
1, & \text{if } \widehat{\boldsymbol{y}}_{N,r}
=\boldsymbol{y}^{\mathrm{ref}},\\
0, & \text{otherwise},
\end{cases}
```


where $\widehat{\boldsymbol{y}}_{N,r}$ denotes the facility configuration obtained from training repetition $r$, and $\boldsymbol{y}^{\mathrm{ref}}$ denotes the corresponding reference configuration.

The reference-selection probability is defined as


```math
p_N
=
\mathbb{P}
\left(
\widehat{\boldsymbol{y}}_{N,r}
=
\boldsymbol{y}^{\mathrm{ref}}
\right).
```


This probability describes the likelihood that an independently generated training sample of size $N$ produces the reference configuration under the specified optimization procedure.

It is conditional on the fixed city instance, the selected reference configuration and the demand-sampling procedure.

Let $R=50$ denote the number of training repetitions. The number of repetitions selecting the reference configuration is


```math
K_N=\sum_{r=1}^{R}I_{N,r}.
```


Under the independent sampling design, the count is modeled as


```math
K_N\sim\mathrm{Binomial}(R,p_N).
```


The observed reference-selection proportion is therefore


```math
\widehat{p}_N=\frac{K_N}{R}.
```


The observed reference-selection counts are presented below.

| City seed | N = 10 | N = 20 | N = 50 | N = 100 | N = 200 |
|---:|---:|---:|---:|---:|---:|
| 2024 | 9/50 | 14/50 | 16/50 | 28/50 | 40/50 |
| 2025 | 17/50 | — | 25/50 | 33/50 | — |
| 2026 | 13/50 | — | 44/50 | 49/50 | — |

The counts are obtained directly from the individual optimization runs and reconciled with the previously generated city-specific stability metrics.

The analysis does not require additional optimization runs or demand scenarios.

### 9.2 Comparisons between adjacent scenario counts

#### 9.2.1 Difference in reference-selection probabilities

Consider two adjacent investigated scenario counts, $N_a$ and $N_b$, where $N_b>N_a$.

The difference in their underlying reference-selection probabilities is


```math
\Delta_{a,b}=p_{N_b}-p_{N_a}.
```


Its empirical estimate is


```math
\widehat{\Delta}_{a,b}
=
\widehat{p}_{N_b}
-
\widehat{p}_{N_a}.
```


A positive difference indicates an observed improvement in reference-selection frequency at the larger scenario count.

For example, in city 2024, the observed reference-selection proportions at $N=100$ and $N=200$ are


```math
\widehat{p}_{100}
=
\frac{28}{50}
=
0.56
```


and


```math
\widehat{p}_{200}
=
\frac{40}{50}
=
0.80.
```


The estimated difference is therefore


```math
\widehat{\Delta}_{100,200}
=
0.80-0.56
=
0.24.
```


This corresponds to an increase of 24 percentage points.

The magnitude of the observed difference alone does not establish whether the underlying reference-selection probabilities differ. A confidence interval is required to assess the uncertainty associated with the estimate.

#### 9.2.2 Newcombe confidence intervals

The training samples used at different scenario counts are generated independently. Consequently, the reference-selection proportions at two scenario counts can be treated as independent binomial proportions, conditional on the fixed city and reference configuration.

Newcombe's method 10 is used to construct confidence intervals for their difference.

This method combines Wilson score intervals for the individual proportions and avoids relying directly on the conventional Wald interval for the difference between proportions.

The score-based construction is particularly relevant here because each group contains 50 observations and some observed proportions are close to one.

Let


```math
[L_a,U_a]
```


and


```math
[L_b,U_b]
```


denote the Wilson score intervals for $\widehat{p}_{N_a}$ and $\widehat{p}_{N_b}$, respectively, constructed at the required individual confidence level.

The Newcombe lower confidence limit is


```math
L_{\Delta}
=
\widehat{\Delta}_{a,b}
-
\sqrt{
(\widehat{p}_{N_b}-L_b)^2
+
(U_a-\widehat{p}_{N_a})^2
}.
```


The corresponding upper confidence limit is


```math
U_{\Delta}
=
\widehat{\Delta}_{a,b}
+
\sqrt{
(U_b-\widehat{p}_{N_b})^2
+
(\widehat{p}_{N_a}-L_a)^2
}.
```


The resulting confidence interval is


```math
[L_{\Delta},U_{\Delta}].
```


An interval lying entirely above zero provides evidence of an increase in the underlying reference-selection probability at the corresponding nominal confidence level.

An interval containing zero indicates that the available observations do not establish a nonzero difference. It does not establish equality between the underlying probabilities.

#### 9.2.3 Adjustment for multiple comparisons

Several adjacent comparisons are performed within each city. Constructing every interval at the ordinary 95% confidence level would not account for the multiplicity of these comparisons.

A Bonferroni adjustment is therefore applied separately within each city.

Let $m_c$ denote the number of adjacent comparisons for city $c$. For a nominal family-wise significance level of


```math
\alpha=0.05,
```


the significance level assigned to each individual comparison is


```math
\alpha_c=\frac{\alpha}{m_c}.
```


The corresponding individual confidence level is


```math
1-\frac{\alpha}{m_c}.
```


The adjustment produces the following confidence levels.

| City seed | Number of adjacent comparisons | Individual significance level | Adjusted confidence level |
|---:|---:|---:|---:|
| 2024 | 4 | 0.0125 | 98.75% |
| 2025 | 2 | 0.0250 | 97.50% |
| 2026 | 2 | 0.0250 | 97.50% |

The normal critical value used in the Wilson interval construction is therefore


```math
z_c
=
\Phi^{-1}
\left(
1-\frac{\alpha}{2m_c}
\right),
```


where $\Phi^{-1}$ denotes the inverse cumulative distribution function of the standard normal distribution.

The adjustment targets a nominal family-wise confidence level of at least 95% within each city.

However, because the underlying Newcombe intervals are approximate, the resulting intervals should not be interpreted as exact finite-sample simultaneous confidence intervals.

The comparison families are defined separately for each city. The adjustment does not provide simultaneous coverage across all eight comparisons from the three cities.

### 9.3 Results of adjacent scenario-count comparisons

The estimated differences and Bonferroni-adjusted confidence intervals are presented below.

All differences and interval endpoints are expressed in percentage points.

| City seed | Scenario counts | Reference selections | Estimated change | Adjusted confidence interval | Excludes zero |
|---:|---|---|---:|---|---|
| 2024 | 10 to 20 | 9/50 to 14/50 | +10.0 | [-11.1, 30.1] | No |
| 2024 | 20 to 50 | 14/50 to 16/50 | +4.0 | [-18.3, 25.8] | No |
| 2024 | 50 to 100 | 16/50 to 28/50 | +24.0 | [-0.7, 45.0] | No |
| 2024 | 100 to 200 | 28/50 to 40/50 | +24.0 | [0.7, 44.1] | Yes |
| 2025 | 10 to 50 | 17/50 to 25/50 | +16.0 | [-5.9, 35.9] | No |
| 2025 | 50 to 100 | 25/50 to 33/50 | +16.0 | [-5.9, 35.9] | No |
| 2026 | 10 to 50 | 13/50 to 44/50 | +62.0 | [41.1, 75.2] | Yes |
| 2026 | 50 to 100 | 44/50 to 49/50 | +10.0 | [-2.6, 24.0] | No |

The individual confidence levels are 98.75% for city 2024 and 97.5% for cities 2025 and 2026.

The complete numerical results are preserved in [exploratory_share_contrasts.csv](../results/exploratory_share_contrasts.csv) and summarized in Table 9 of [report_tables.md](report_tables.md).

All eight estimated differences are positive. However, only two of the adjusted confidence intervals exclude zero.

#### 9.3.1 City 2024

For city 2024, the largest observed increases occur between $N=50$ and $N=100$, and between $N=100$ and $N=200$.

Both comparisons produce an estimated increase of 24 percentage points.

Nevertheless, their adjusted confidence intervals differ.

For the comparison between 50 and 100 scenarios, the adjusted interval is approximately


```math
[-0.7,\ 45.0]
```


percentage points.

For the comparison between 100 and 200 scenarios, the corresponding interval is approximately


```math
[0.7,\ 44.1]
```


percentage points.

Only the second interval excludes zero.

Although the two estimated differences are identical, the uncertainty associated with a difference between binomial proportions depends on the individual proportions as well as their difference.

The distinction between these two comparisons should not be overstated. Their intervals are similar, and both lower endpoints lie close to zero.

The results provide nominal statistical evidence of an improvement between 100 and 200 scenarios, but they do not establish that this improvement is greater than the improvement between 50 and 100 scenarios.

#### 9.3.2 City 2025

For city 2025, the observed reference-selection proportion increases from 34% to 50% and subsequently to 66%.

Both adjacent comparisons produce an estimated increase of 16 percentage points.

Their adjusted confidence intervals are approximately


```math
[-5.9,\ 35.9]
```


percentage points.

Neither interval excludes zero.

The available repetitions therefore do not establish a statistically distinguishable improvement for either individual adjacent comparison under the adopted adjustment.

This does not imply that increasing the scenario count has no effect on reference-selection probability.

The observed differences are positive, but the uncertainty associated with 50 repetitions per setting remains substantial relative to their magnitude.

The overall trend across all three scenario counts is examined separately in Section 9.5.

#### 9.3.3 City 2026

City 2026 exhibits the largest observed adjacent improvement.

Increasing the scenario count from 10 to 50 raises the reference-selection proportion from 26% to 88%.

The estimated difference is


```math
\widehat{\Delta}_{10,50}=0.62,
```


corresponding to an increase of 62 percentage points.

The adjusted confidence interval is approximately


```math
[41.1,\ 75.2]
```


percentage points.

The interval lies well above zero, providing clear evidence of a positive difference under the adopted exploratory comparison procedure.

Increasing the scenario count from 50 to 100 produces a further observed improvement from 88% to 98%.

However, the adjusted confidence interval for this difference contains zero.

This indicates that the evidence for the initial improvement from 10 to 50 scenarios is substantially clearer than that for the subsequent improvement from 50 to 100 scenarios.

The result does not establish that additional scenarios cease to improve reference-selection probability beyond $N=50$.

### 9.4 Cochran–Armitage trend test

#### 9.4.1 Motivation

The adjacent comparisons examine individual differences between neighboring scenario counts.

They do not directly address whether reference-selection probability exhibits an overall positive trend across the complete sequence of investigated scenario counts.

This distinction is important because several moderate increases may collectively provide evidence of an increasing relationship, even when individual adjacent differences cannot be distinguished from zero.

The Cochran–Armitage trend test is therefore used to examine the overall association between scenario sample size and reference-selection probability within each city.

The test is appropriate for the present setting because the outcome of each repetition is binary and the scenario counts form an ordered sequence.

#### 9.4.2 Hypotheses

For a fixed city, let


```math
N_1<N_2<\cdots<N_q
```


denote the investigated scenario counts, with corresponding reference-selection probabilities


```math
p_1,p_2,\ldots,p_q.
```


The null hypothesis is


```math
H_0:p_1=p_2=\cdots=p_q.
```


The directional alternative concerns a positive association between the reference-selection probabilities and the assigned scenario-count scores.

A one-sided test is used because the research question concerns whether reference-selection probability tends to increase with scenario sample size.

Rejection of the null hypothesis in the positive direction does not establish that every adjacent pair of population probabilities satisfies a strictly increasing relationship.

#### 9.4.3 Scenario-count scores

The Cochran–Armitage test assigns a numerical score to each ordered group.

The scores used in this investigation are


```math
w_i=\log(N_i),
\qquad i=1,\ldots,q.
```


The logarithmic transformation represents changes in scenario sample size on a multiplicative rather than an absolute scale.

For example, increasing the scenario count from 50 to 100 receives the same score increment as increasing it from 100 to 200, because both changes correspond to a doubling of sample size.

This scoring choice is consistent with examining improvements over scenario counts that span different orders of magnitude.

The logarithmic scores are used only in the statistical trend test. They do not modify the original optimization problems or their scenario samples.

The choice of logarithmic scores was made during the exploratory analysis and was not specified in the original experimental protocol.

#### 9.4.4 Test statistic

Let $k_i$ denote the observed number of reference selections at scenario count $N_i$, and let $n_i$ denote the corresponding number of training repetitions.

In the present investigation,


```math
n_i=50
```


for every investigated scenario count.

Under the null hypothesis of a common reference-selection probability, the pooled proportion is estimated by


```math
\overline{p}
=
\frac{\sum_{i=1}^{q}k_i}
{\sum_{i=1}^{q}n_i}.
```


The weighted mean of the scenario-count scores is


```math
\overline{w}
=
\frac{\sum_{i=1}^{q}n_iw_i}
{\sum_{i=1}^{q}n_i}.
```


The Cochran–Armitage trend statistic is


```math
Z
=
\frac{
\displaystyle
\sum_{i=1}^{q}
w_i(k_i-n_i\overline{p})
}{
\displaystyle
\sqrt{
\overline{p}(1-\overline{p})
\sum_{i=1}^{q}
n_i(w_i-\overline{w})^2
}
}.
```


Under the null hypothesis and the usual large-sample approximation, the statistic follows approximately a standard normal distribution.

A positive value of $Z$ indicates that larger scenario-count scores are associated with higher observed reference-selection proportions.

The one-sided p-value is calculated as


```math
p_{\mathrm{trend}}
=
1-\Phi(Z),
```


where $\Phi$ denotes the cumulative distribution function of the standard normal distribution.

Small one-sided p-values provide evidence against the hypothesis of equal reference-selection probabilities in the direction of a positive trend.

### 9.5 Trend-test results

The Cochran–Armitage trend-test results are presented below.

| City seed | Scenario counts | Reference-selection counts | Z statistic | One-sided p-value |
|---:|---|---|---:|---:|
| 2024 | 10, 20, 50, 100, 200 | 9, 14, 16, 28, 40 | 6.78 | $5.97\times10^{-12}$ |
| 2025 | 10, 50, 100 | 17, 25, 33 | 3.12 | $9.08\times10^{-4}$ |
| 2026 | 10, 50, 100 | 13, 44, 49 | 8.44 | $1.53\times10^{-17}$ |

Each reference-selection count is based on 50 independent training repetitions.

All three cities produce positive trend statistics and small nominal one-sided p-values.

The results provide exploratory statistical evidence of a positive association between scenario sample size and reference-selection probability within each investigated city.

The strongest standardized trend statistic is observed in city 2026, where the reference-selection proportion increases from 26% at $N=10$ to 98% at $N=100$.

City 2024 also exhibits a clear positive trend across its five investigated scenario counts.

City 2025 produces a smaller trend statistic than the other two cities, but the result still provides evidence against equal reference-selection probabilities under the specified trend test.

The result for city 2025 is particularly informative when considered alongside the adjacent comparisons.

Neither of its adjacent comparisons has an adjusted confidence interval excluding zero. Nevertheless, the trend test detects a positive association across the complete sequence of scenario counts.

These findings are not contradictory. The adjacent comparisons assess individual changes and apply a multiplicity adjustment, whereas the trend test combines information from all investigated scenario counts to assess an overall directional relationship.

The trend statistics should not be interpreted as direct measures of the magnitude of improvement across cities. They depend on the observed proportions, group sizes, number of investigated scenario counts and assigned scores.

The complete trend-test results are preserved in [exploratory_share_trends.csv](../results/exploratory_share_trends.csv) and summarized in Table 10 of [report_tables.md](report_tables.md).

### 9.6 Interpretation and limitations

The adjacent comparisons and trend tests provide complementary evidence concerning structural decision stability.

The descriptive results show that reference-selection frequency increases at every investigated adjacent scenario count in all three cities.

The adjusted pairwise comparisons identify two individual increases whose confidence intervals exclude zero:

- City 2024, from 100 to 200 scenarios.
- City 2026, from 10 to 50 scenarios.

The trend tests provide broader evidence of a positive association between scenario sample size and reference-selection probability in all three cities.

Taken together, the results support the interpretation that increasing the number of training scenarios improves structural decision stability within the investigated instances.

Several qualifications are necessary.

First, the analysis is exploratory. The statistical methods, comparison families, logarithmic scores and directional trend tests were introduced after the main experimental results had been examined.

The reported confidence intervals and p-values do not account for this post hoc selection of the analysis.

Second, the Bonferroni adjustment applies only to the adjacent comparisons within each city. It does not cover the three trend tests or provide a single simultaneous inference across all cities and statistical analyses.

The trend-test p-values are therefore reported as unadjusted nominal p-values.

Third, the positive trend results do not establish that every adjacent increase in scenario sample size produces a statistically distinguishable improvement.

Nor do they establish strict monotonicity of the underlying reference-selection probabilities or convergence to one as the scenario count tends to infinity.

Fourth, reference-selection probability measures agreement with a fixed, approximately determined reference configuration rather than agreement with a certified global optimum.

This distinction is especially relevant in city 2025, where the reference configuration and its most frequently selected alternative have very similar estimated out-of-sample costs.

An improvement in reference-selection probability therefore need not correspond to an economically meaningful improvement.

Finally, the statistical conclusions are conditional on the investigated synthetic city instances and the specified demand model. They do not establish a universal relationship between scenario sample size and structural stability for all stochastic facility location problems.

The analysis nevertheless provides additional evidence supporting the descriptive findings of Section 8, while clarifying the uncertainty associated with individual improvements.

### 9.7 Implementation and reproducibility

The exploratory reference-selection analysis is implemented in [src/exploratory_share_analysis.py](../src/exploratory_share_analysis.py).

Before calculating the statistical results, the implementation verifies that all expected city-size combinations are present, that each combination contains exactly 50 unique repetitions and that every optimization run completed successfully.

The reference-selection counts are reconstructed from the individual facility configurations and reconciled with the previously saved stability metrics.

The implementation covers all three cities, 11 experimental settings and 550 optimization runs, producing eight adjacent comparisons and three city-specific trend tests.

The associated automated tests are contained in [tests/test_exploratory_share_analysis.py](../tests/test_exploratory_share_analysis.py).

The validation results are preserved in [exploratory_share_checks.json](../results/exploratory_share_checks.json).

The analysis can be regenerated from the project root using `python -m src.exploratory_share_analysis`.

No original optimization run, demand scenario, reference configuration or pre-specified research hypothesis was modified during this analysis.

The addition of the exploratory statistical methods is documented in [deviations.md](deviations.md).

---

## 10. Assessment of the pre-specified hypotheses

Four hypotheses were established in the experimental protocol before the main computational experiments were conducted. These hypotheses concern structural decision stability, the discrepancy between training and out-of-sample costs, the economic quality of the selected facility configurations and the variability of the optimal training objective.

The original hypotheses are preserved in [protocol.md](protocol.md) under the Git tag `protocol-v1`.

Each hypothesis is assessed using the experimental results presented in Section 8. Where relevant, the exploratory statistical analysis in Section 9 provides additional evidence.

The assessment distinguishes between observed empirical patterns, statistical evidence and theoretical expectations. Agreement with a hypothesis over the investigated scenario counts does not establish that the same relationship holds for all scenario sample sizes or facility location instances.

### 10.1 H1 — Structural decision stability

**Hypothesis:** The probability of choosing the reference plan increases with scenario sample size, while the number of distinct facility configurations decreases.

The hypothesis is motivated by the expectation that larger scenario samples provide more accurate approximations of expected operating costs. As the approximation improves, the relative ordering of competing facility configurations may become more consistent across independently generated training samples.

Three measures are considered when assessing this hypothesis:

- The proportion of repetitions selecting the reference configuration.
- The number of distinct facility configurations obtained across repetitions.
- The mean Hamming distance between the selected configurations and the reference configuration.

#### 10.1.1 Reference-selection frequency

The observed reference-selection proportions are summarized below.

| City seed | N = 10 | N = 20 | N = 50 | N = 100 | N = 200 |
|---:|---:|---:|---:|---:|---:|
| 2024 | 18% | 28% | 32% | 56% | 80% |
| 2025 | 34% | — | 50% | 66% | — |
| 2026 | 26% | — | 88% | 98% | — |

The reference-selection proportion increases at every investigated adjacent scenario count in all three cities.

However, the magnitude of the improvement differs considerably between instances.

City 2024 exhibits a relatively gradual increase, reaching 80% at the largest investigated scenario count of 200.

City 2025 exhibits a moderate increase from 34% to 66% between 10 and 100 scenarios.

City 2026 exhibits a substantially faster improvement, reaching 88% at 50 scenarios and 98% at 100 scenarios.

These differences indicate that the number of scenarios required to achieve a given level of structural stability depends on the characteristics of the underlying optimization problem.

#### 10.1.2 Number of distinct configurations

The number of distinct facility configurations observed across the 50 repetitions is presented below.

| City seed | N = 10 | N = 20 | N = 50 | N = 100 | N = 200 |
|---:|---:|---:|---:|---:|---:|
| 2024 | 6 | 5 | 4 | 4 | 4 |
| 2025 | 17 | — | 3 | 2 | — |
| 2026 | 12 | — | 5 | 2 | — |

The number of distinct configurations is non-increasing across the investigated scenario counts in all three cities.

The reduction is particularly pronounced in city 2025, where the number of distinct configurations decreases from 17 at $N=10$ to only two at $N=100$.

In city 2024, however, the number of distinct configurations remains equal to four from $N=50$ onward, even though the reference-selection proportion continues to increase.

This illustrates a limitation of using the number of distinct configurations as the sole measure of structural stability. The same number of configurations may remain present while their selection frequencies change substantially.

For example, the four configurations observed at $N=200$ need not be selected with the same frequencies as the four configurations observed at $N=50$.

#### 10.1.3 Mean Hamming distance

The mean Hamming distance provides additional information by measuring the extent to which the selected configurations differ from the reference configuration.

| City seed | N = 10 | N = 20 | N = 50 | N = 100 | N = 200 |
|---:|---:|---:|---:|---:|---:|
| 2024 | 1.96 | 1.32 | 1.30 | 0.88 | 0.34 |
| 2025 | 2.04 | — | 1.04 | 0.68 | — |
| 2026 | 1.16 | — | 0.18 | 0.04 | — |

The mean Hamming distance decreases across all investigated scenario counts in each city.

Thus, larger training samples not only increase the frequency of selecting the reference configuration but also reduce the average number of facility-opening decisions that differ from it.

The three structural stability measures therefore exhibit mutually consistent empirical patterns.

#### 10.1.4 Statistical evidence and interpretation

The exploratory Cochran–Armitage trend tests in Section 9 provide additional evidence of a positive association between scenario sample size and reference-selection probability in all three cities.

However, only two of the eight adjacent comparisons have Bonferroni-adjusted confidence intervals excluding zero.

The evidence for an overall positive trend is therefore clearer than the evidence for every individual increase in scenario sample size.

An additional qualification concerns the reference configuration itself.

The hypothesis presumes that the selected reference configuration provides a sufficiently accurate representation of a high-quality long-run solution. Since the reference configuration is not a certified global optimum, agreement with it cannot be interpreted as a direct measure of the probability of selecting the true optimal configuration.

This distinction is particularly important in city 2025, where two competing configurations have very similar estimated out-of-sample costs.

At $N=100$, 34% of the repetitions select a configuration other than the reference, although the estimated economic difference between the two observed configurations is small.

Consequently, a lower reference-selection probability does not necessarily indicate poor economic performance.

**Assessment of H1:** The hypothesis is supported by the observed structural stability measures in all three investigated cities. The exploratory trend tests provide additional statistical evidence of increasing reference-selection probability. Nevertheless, the results do not establish strict monotonicity of the underlying probabilities or convergence to a unique optimal configuration.

### 10.2 H2 — Reduction in the optimism gap

**Hypothesis:** The mean difference between realized and promised cost is positive for small scenario sample sizes and decreases toward zero as the number of scenarios increases, although individual repetitions may have negative gaps.

#### 10.2.1 Theoretical motivation

The hypothesis is motivated by the statistical properties of sample average approximation in minimization problems.

Let


```math
v^*
=
\min_{\boldsymbol{y}\in\mathcal{Y}}
F(\boldsymbol{y})
```


denote the optimal objective value of the original stochastic optimization problem.

For a training sample containing $N$ scenarios, let


```math
\widehat{v}_N
=
\min_{\boldsymbol{y}\in\mathcal{Y}}
\widehat{F}_N(\boldsymbol{y})
```


denote the optimal value of the corresponding SAA problem.

For any fixed feasible configuration $\boldsymbol{y}$,


```math
\widehat{v}_N
\leq
\widehat{F}_N(\boldsymbol{y}).
```


Taking expectations with respect to the training sample gives


```math
\mathbb{E}[\widehat{v}_N]
\leq
\mathbb{E}
\left[
\widehat{F}_N(\boldsymbol{y})
\right].
```


Since the sample average objective is an unbiased estimator of the true objective for a fixed configuration,


```math
\mathbb{E}
\left[
\widehat{F}_N(\boldsymbol{y})
\right]
=
F(\boldsymbol{y}).
```


Therefore,


```math
\mathbb{E}[\widehat{v}_N]
\leq
F(\boldsymbol{y})
```


for every feasible configuration.

Taking the minimum over the feasible set yields


```math
\mathbb{E}[\widehat{v}_N]
\leq
v^*.
```


On the other hand, the configuration selected by the SAA problem, denoted by $\widehat{\boldsymbol{y}}_N$, is feasible for the original stochastic optimization problem.

Consequently,


```math
F(\widehat{\boldsymbol{y}}_N)
\geq
v^*.
```


Taking expectations gives


```math
\mathbb{E}
\left[
F(\widehat{\boldsymbol{y}}_N)
\right]
\geq
v^*.
```


Combining the two inequalities,


```math
\mathbb{E}[\widehat{v}_N]
\leq
v^*
\leq
\mathbb{E}
\left[
F(\widehat{\boldsymbol{y}}_N)
\right].
```


It follows that


```math
\mathbb{E}
\left[
F(\widehat{\boldsymbol{y}}_N)
-
\widehat{v}_N
\right]
\geq 0.
```


This establishes the theoretical basis for expecting a non-negative average optimism gap when the sampled optimization problems are solved exactly.

In the computational experiments, the true objective is approximated using an independent final evaluation sample, and the sampled optimization problems are solved within the specified numerical tolerances.

Because the final evaluation sample is independent of training, its cost estimate is unbiased for the true objective of a fixed selected configuration when averaging over possible evaluation samples.

The non-negativity result is an expectation statement. It does not imply that every individual training repetition must produce a positive gap.

It also does not establish that the empirical mean gap calculated from a finite number of repetitions must decrease monotonically as $N$ increases.

#### 10.2.2 Observed mean optimism gaps

The observed mean gaps between realized and promised costs are presented below.

| City seed | N = 10 | N = 20 | N = 50 | N = 100 | N = 200 |
|---:|---:|---:|---:|---:|---:|
| 2024 | 298.67 | 155.16 | 81.39 | 8.10 | 29.86 |
| 2025 | 208.60 | — | 38.27 | 39.89 | — |
| 2026 | 304.41 | — | 38.91 | 17.60 | — |

The mean optimism gap is positive in all 11 experimental settings.

At $N=10$, the mean gaps are approximately 5.00%, 3.61% and 4.84% of the corresponding reference costs for cities 2024, 2025 and 2026, respectively.

The bootstrap 95% confidence intervals at this scenario count are

| City seed | Mean optimism gap | Bootstrap 95% confidence interval |
|---:|---:|---|
| 2024 | 298.67 | [169.0, 428.1] |
| 2025 | 208.60 | [83.9, 340.0] |
| 2026 | 304.41 | [145.5, 468.7] |

All three intervals exclude zero.

These results provide evidence that the sampled optimization problems tend to underestimate the costs of their selected configurations when the number of training scenarios is small.

A substantial reduction in the mean gap is observed between $N=10$ and $N=50$ in every city.

The approximate reductions over this range are:

- City 2024: 72.7%.
- City 2025: 81.7%.
- City 2026: 87.2%.

These percentages describe reductions in the observed mean optimism gap, rather than reductions in the total operating cost.

#### 10.2.3 Departures from monotonicity

Although the mean optimism gap generally decreases as scenario sample size increases, the reduction is not monotonic in every city.

In city 2024, the mean gap increases from 8.10 at $N=100$ to 29.86 at $N=200$.

In city 2025, the mean gap increases slightly from 38.27 at $N=50$ to 39.89 at $N=100$.

These observations are retained rather than treated as anomalous results to be excluded.

The empirical mean gap is estimated using a finite number of independently generated training repetitions and a fixed final evaluation sample. It is therefore subject to sampling variability.

To examine the increase observed in city 2024, an additional exploratory bootstrap comparison was conducted between $N=100$ and $N=200$.

The estimated difference in mean gaps is


```math
29.86-8.10=21.76.
```


The corresponding bootstrap 95% confidence interval is


```math
[-31.11,\ 74.15].
```


Since this interval contains zero, the available repetitions do not establish that the underlying mean optimism gap is larger at $N=200$ than at $N=100$, conditional on the fixed final evaluation sample.

The interval also does not establish that the two underlying mean gaps are equal.

The result is consistent with the possibility that the observed increase reflects sampling variability, although the analysis does not determine its cause.

This comparison was introduced after the main results had been examined and is therefore exploratory.

The complete output is preserved in [exploratory_gap_n100_vs_n200.txt](../results/exploratory_gap_n100_vs_n200.txt).

#### 10.2.4 Negative individual gaps

Negative gaps are observed in individual repetitions across the investigated experimental settings.

Such a gap occurs when the optimal objective value obtained from the training sample exceeds the estimated out-of-sample cost of the selected configuration.

This can arise when the training sample produces a relatively unfavorable representation of demand compared with the final evaluation sample.

The presence of negative individual gaps is not inconsistent with the theoretical expectation of a non-negative average gap.

The theoretical inequality concerns an expectation over independently generated samples, rather than the outcome of every individual repetition.

**Assessment of H2:** The hypothesis is supported with respect to the presence of positive mean optimism gaps at small scenario sample sizes and their substantial reduction as the sample size increases from 10 to 50. However, the observed mean gaps do not decrease monotonically over the complete range of investigated scenario counts. The results therefore provide partial support for the hypothesis and do not establish convergence of the mean gap to zero.

### 10.3 H3 — Economic stability relative to the reference configuration

**Hypothesis:** Despite variation in the selected facility configurations, the median relative excess cost over the reference configuration remains below 2% at every investigated scenario count.

The hypothesis reflects the distinction between structural and economic stability.

Different facility configurations may have similar expected total costs. Consequently, the failure to reproduce a particular configuration does not necessarily imply that the selected configuration performs poorly.

#### 10.3.1 Observed median relative excess costs

The empirical median relative excess costs are presented below.

All values are expressed as percentages of the corresponding reference cost.

| City seed | N = 10 | N = 20 | N = 50 | N = 100 | N = 200 |
|---:|---:|---:|---:|---:|---:|
| 2024 | 0.4871% | 1.0888% | 0.4401% | 0.0000% | 0.0000% |
| 2025 | 0.0043% | — | 0.0022% | 0.0000% | — |
| 2026 | 1.4791% | — | 0.0000% | 0.0000% | — |

The observed median relative excess cost is below the pre-specified threshold of 2% in every experimental setting.

The largest observed median is approximately 1.48%, obtained in city 2026 at $N=10$.

Several settings produce a median relative excess cost of zero.

A zero median indicates that the central value of the observed relative excess distribution is zero. It does not imply that every selected configuration has the same cost as the reference configuration.

The empirical results are therefore consistent with the original expectation that the typical economic performance of the selected configurations can remain close to the reference cost despite structural variability.

#### 10.3.2 Uncertainty in the median estimates

The empirical median is calculated from 50 training repetitions and is therefore subject to sampling variability.

Bootstrap percentile confidence intervals are used to examine the uncertainty associated with the median relative excess cost.

The most important qualification arises in city 2026 at $N=10$.

For this setting, the observed median relative excess cost is approximately


```math
1.48\%.
```


Its bootstrap 95% confidence interval is approximately


```math
[0.72\%,\ 4.10\%].
```


Although the empirical median is below 2%, the upper confidence limit exceeds the pre-specified threshold.

Consequently, the available repetitions do not establish that the underlying median relative excess cost is below 2% for this setting, conditional on the fixed final evaluation sample.

For the other investigated settings, the reported individual bootstrap intervals have upper limits below 2%.

However, these intervals were not adjusted to provide simultaneous confidence coverage across all 11 experimental settings.

The observation that all empirical medians satisfy the threshold must therefore be distinguished from a simultaneous statistical conclusion that all underlying medians are below 2%.

#### 10.3.3 Economic performance beyond the median

The median describes the central behavior of the relative excess cost distribution but does not characterize the frequency or severity of relatively expensive outcomes.

This distinction is particularly relevant when the number of training scenarios is small.

At $N=10$, the observed 95th percentiles and maximum relative excess costs are

| City seed | Median relative excess | 95th percentile | Maximum |
|---:|---:|---:|---:|
| 2024 | 0.49% | 1.39% | 8.11% |
| 2025 | 0.0043% | 7.43% | 9.34% |
| 2026 | 1.48% | 6.32% | 6.97% |

These results show that a small median relative excess cost can coexist with substantially more expensive individual outcomes.

City 2025 provides a particularly clear example.

At $N=10$, its median relative excess cost is approximately 0.0043%, whereas the observed maximum is approximately 9.34%.

Thus, although the typical selected configuration performs close to the reference configuration, some training samples produce materially less favorable decisions.

The median alone would not reveal this upper-tail behavior.

This observation motivates the consideration of additional economic stability measures, including mean relative excess cost, upper quantiles and the largest observed excess costs.

The empirical upper quantiles and maxima are themselves estimated from only 50 repetitions and should not be interpreted as guaranteed bounds on future costs.

**Assessment of H3:** The hypothesis is supported by the empirical median relative excess costs, which remain below 2% in all 11 experimental settings. However, the bootstrap interval for city 2026 at $N=10$ extends above the threshold, preventing a stronger statistical conclusion for that setting. Moreover, favorable median performance does not eliminate the possibility of relatively expensive individual outcomes.

### 10.4 H4 — Scaling of promised-cost variability

**Hypothesis:** The variability of the promised cost decreases with scenario sample size, approximately at the inverse square-root rate.

#### 10.4.1 Theoretical motivation

For a fixed facility configuration $\boldsymbol{y}$, the sample average approximation of the expected total cost is


```math
\widehat{F}_N(\boldsymbol{y})
=
\sum_{i\in I}f_i y_i
+
\frac{1}{N}
\sum_{s=1}^{N}
Q(\boldsymbol{y},\boldsymbol{D}^{(s)}).
```


Suppose the demand scenarios are independently generated and the recourse cost has finite variance.

Define


```math
\sigma_Q^2(\boldsymbol{y})
=
\mathrm{Var}
\left[
Q(\boldsymbol{y},\boldsymbol{D})
\right].
```


Since the facility-opening cost is deterministic for a fixed configuration, it does not contribute to the sampling variance.

Therefore,


```math
\mathrm{Var}
\left[
\widehat{F}_N(\boldsymbol{y})
\right]
=
\mathrm{Var}
\left[
\frac{1}{N}
\sum_{s=1}^{N}
Q(\boldsymbol{y},\boldsymbol{D}^{(s)})
\right].
```


Independence between the demand scenarios gives


```math
\mathrm{Var}
\left[
\widehat{F}_N(\boldsymbol{y})
\right]
=
\frac{1}{N^2}
\sum_{s=1}^{N}
\mathrm{Var}
\left[
Q(\boldsymbol{y},\boldsymbol{D}^{(s)})
\right].
```


Since the scenarios follow the same demand distribution,


```math
\mathrm{Var}
\left[
\widehat{F}_N(\boldsymbol{y})
\right]
=
\frac{\sigma_Q^2(\boldsymbol{y})}{N}.
```


Taking the square root yields


```math
\mathrm{SD}
\left[
\widehat{F}_N(\boldsymbol{y})
\right]
=
\frac{\sigma_Q(\boldsymbol{y})}{\sqrt{N}}.
```


Thus, for a fixed facility configuration, the standard deviation of the sample average objective decreases exactly at the inverse square-root rate under the stated assumptions.

The finite-variance assumption is satisfied in the present model because the lognormal demand variables have finite second moments and the recourse cost is bounded above by the total unmet-demand penalty:


```math
0
\leq
Q(\boldsymbol{y},\boldsymbol{D})
\leq
\pi\sum_{j\in J}D_j.
```


However, the quantity examined in the computational experiments is not the sample average objective of a fixed configuration.

It is the optimal training objective,


```math
\widehat{v}_N
=
\min_{\boldsymbol{y}\in\mathcal{Y}}
\widehat{F}_N(\boldsymbol{y}),
```


where the minimizing configuration may change between training samples.

The minimization introduces an additional dependence on the sampled scenarios.

Consequently, the exact inverse square-root variance relationship derived for a fixed configuration cannot be transferred directly to the optimized objective at finite sample sizes.

The hypothesis is therefore treated as an empirical sampling-rate expectation rather than an established finite-sample property of the optimized objective.

#### 10.4.2 Empirical standard deviation of promised costs

For each city and scenario count, the sample standard deviation of the promised costs is calculated across the 50 independent training repetitions.

Let


```math
\overline{v}_N
=
\frac{1}{R}
\sum_{r=1}^{R}
\widehat{v}_{N,r}
```


denote the mean promised cost.

The corresponding sample standard deviation is


```math
s_N
=
\sqrt{
\frac{1}{R-1}
\sum_{r=1}^{R}
\left(
\widehat{v}_{N,r}
-
\overline{v}_N
\right)^2
},
```


where $R=50$.

The observed standard deviations are presented below.

| City seed | N = 10 | N = 20 | N = 50 | N = 100 | N = 200 |
|---:|---:|---:|---:|---:|---:|
| 2024 | 409.4 | 355.1 | 189.4 | 143.3 | 97.0 |
| 2025 | 401.8 | — | 163.7 | 124.1 | — |
| 2026 | 515.0 | — | 257.2 | 156.6 | — |

The promised-cost standard deviation decreases at every investigated adjacent scenario count in all three cities.

The reduction is substantial.

In city 2024, the standard deviation decreases from approximately 409.4 at $N=10$ to 97.0 at $N=200$.

In city 2025, it decreases from approximately 401.8 at $N=10$ to 124.1 at $N=100$.

In city 2026, it decreases from approximately 515.0 at $N=10$ to 156.6 at $N=100$.

These results support the qualitative expectation that larger training samples produce more stable optimal objective values.

#### 10.4.3 Examination of the inverse square-root rate

To examine whether the observed reduction is approximately consistent with inverse square-root scaling, the following diagnostic quantity is calculated:


```math
A_N=s_N\sqrt{N}.
```


If the standard deviation of the promised cost follows a relationship of the form


```math
s_N\approx\frac{C}{\sqrt{N}},
```


for some city-specific constant $C$, then


```math
A_N
=
s_N\sqrt{N}
\approx C.
```


The scaled standard deviation should therefore remain approximately constant as the scenario count increases.

The calculated values are presented below.

| City seed | N = 10 | N = 20 | N = 50 | N = 100 | N = 200 |
|---:|---:|---:|---:|---:|---:|
| 2024 | 1294.8 | 1588.1 | 1339.3 | 1433.2 | 1372.0 |
| 2025 | 1270.6 | — | 1157.8 | 1240.6 | — |
| 2026 | 1628.4 | — | 1819.0 | 1566.1 | — |

The scaled standard deviations are not identical across scenario counts, but they remain within relatively similar ranges for each city.

The largest and smallest scaled values differ by approximately:

- 22.7% in city 2024.
- 9.7% in city 2025.
- Approximately 16% in city 2026..

These differences are calculated relative to the smallest scaled value within each city.

There is no requirement that the scaling constants be identical across cities, since the underlying demand distributions, facility costs, capacities and competing configurations differ.

The purpose of the diagnostic is to examine whether the scaled variability remains reasonably stable within each fixed instance.

#### 10.4.4 Interpretation of the scaling results

The observed scaled standard deviations are broadly consistent with the proposed inverse square-root relationship.

Nevertheless, several qualifications are necessary.

First, the standard deviations are estimated from only 50 training repetitions at each scenario count and are therefore subject to sampling variability.

Second, the investigated range contains only five scenario counts for city 2024 and three scenario counts for each of the other cities.

Third, the optimal training objective is obtained by minimizing over a discrete set of facility configurations. Changes in the selected configuration may influence the distribution of the optimal objective and its variability.

Finally, the present analysis does not estimate a convergence exponent or construct confidence intervals for that exponent.

No formal statistical test of the inverse square-root scaling relationship is conducted.

The scaled standard deviations are therefore interpreted as a descriptive diagnostic rather than a formal verification of a convergence rate.

**Assessment of H4:** The observed promised-cost standard deviations decrease consistently with scenario sample size, and their scaled values are broadly consistent with inverse square-root behavior. The results support the proposed sampling-rate expectation descriptively but do not establish an exact finite-sample or asymptotic convergence rate for the optimized objective.

### 10.5 Overall assessment

The findings concerning the four pre-specified hypotheses are summarized below.

| Hypothesis | Main empirical evidence | Assessment |
|---|---|---|
| H1: Structural decision stability improves with scenario sample size. | Increasing reference-selection frequencies, non-increasing numbers of distinct configurations and decreasing mean Hamming distances in all three cities. | Supported by the observed trends, with qualifications concerning the reference configuration. |
| H2: The mean optimism gap is positive at small scenario counts and decreases toward zero as scenario count increases. | Positive mean gaps in all 11 settings and substantial reductions between 10 and 50 scenarios, followed by some non-monotonic changes. | Partially supported. |
| H3: The median relative excess cost remains below 2% at every investigated scenario count. | All 11 empirical medians are below 2%, but the bootstrap interval for city 2026 at N = 10 extends above the threshold. | Supported by the empirical medians, with statistical qualifications. |
| H4: Promised-cost variability decreases approximately at the inverse square-root rate. | Decreasing standard deviations and relatively stable values of the scaled standard deviation within each city. | Broadly consistent with the proposed scaling relationship. |

The results do not provide equally strong evidence for every aspect of the original hypotheses.

The structural stability measures exhibit consistent improvements across the investigated instances. The economic performance measures also indicate that typical selected configurations can remain close to the reference cost even when the facility-opening decisions vary.

The optimism gap decreases substantially at smaller scenario counts, but its behavior at larger scenario counts is less regular. Similarly, the observed promised-cost variability is consistent with inverse square-root scaling without establishing an exact convergence rate.

The distinction between structural stability and economic stability is particularly important. The results indicate that reproducibility of facility-opening decisions and reproducibility of economic performance need not improve at the same rate.

These findings provide the basis for the discussion in Section 11 and motivate subsequent investigations into alternative scenario-generation and decision-stabilization methods.

---

## 11. Discussion

The computational results reveal several aspects of scenario-based stochastic facility location that are not adequately described by the optimal objective value of a single sampled problem. Although increasing the number of training scenarios generally improves the quality and consistency of the selected facility configurations, the nature and magnitude of these improvements differ across the investigated instances.

The discussion focuses on the relationship between structural and economic stability, the influence of sampling variability on the optimal training objective, the economic consequences of accounting for demand uncertainty, and the implications of these findings for scenario generation and decision stabilization.

### 11.1 Structural stability and economic stability

One of the most informative findings of this investigation is that structural decision stability and economic stability need not improve at the same rate.

Structural stability concerns the reproducibility of facility-opening decisions across independently generated training samples. Economic stability concerns the consistency of the expected total costs associated with those decisions.

The distinction is important because two facility configurations may differ substantially in their selected sites while producing similar expected total costs.

City 2025 provides a particularly clear example.

At $N=100$, the reference configuration is selected in 33 of the 50 training repetitions, while the remaining 17 repetitions select an alternative configuration.

The two configurations are


```math
\mathcal{S}^{\mathrm{ref}}
=
\{1,3,7,9,10\}
```


and


```math
\mathcal{S}^{\mathrm{alt}}
=
\{0,1,3,9,10\}.
```


The configurations differ through the replacement of facility 7 with facility 0. Their Hamming distance is therefore two, since one facility is closed and another is opened relative to the reference configuration.

Despite this structural difference, the estimated difference in expected total cost is approximately 0.25 cost units, relative to a reference cost of approximately 5781.94.

The relative difference is


```math
\frac{0.25}{5781.94}\times 100
\approx 0.0043\%.
```


The paired 95% confidence interval for the absolute cost difference is approximately


```math
[-1.70,\ 2.20].
```


Expressed relative to the estimated reference cost, this corresponds approximately to


```math
[-0.0295\%,\ 0.0381\%].
```


The estimated difference is therefore small relative to the total cost of either configuration.

The paired comparison does not establish formal statistical equivalence, since no equivalence margin was specified in advance. Nevertheless, it indicates that the observed structural difference is associated with a very small estimated economic difference.

This explains why the realized costs in city 2025 exhibit very little variability at $N=100$, despite the reference configuration being selected in only 66% of the repetitions.

A similar, although less pronounced, pattern is observed in city 2024.

At $N=100$, only 56% of the repetitions select the reference configuration, while the mean relative excess cost is approximately 0.39%.

The results demonstrate that a relatively low reference-selection frequency can coexist with favorable economic performance.

However, this relationship is not equally strong in every instance.

In city 2026, the most frequently selected non-reference configuration has an estimated expected cost approximately 6.32% higher than the reference configuration.

In this case, selecting an alternative configuration can have a substantially greater economic consequence.

These contrasting observations show why structural stability should not be evaluated independently of economic performance.

A scenario-generation method that frequently produces different facility configurations may still be economically effective if those configurations have similar expected costs. Conversely, relatively infrequent changes in the selected facilities may be economically important if the alternative configurations are considerably more expensive.

The practical importance of structural instability also depends on the decision-making context.

Facility-opening decisions may involve contractual commitments, infrastructure investment, planning restrictions and operational considerations that are not explicitly represented in the present model.

In such circumstances, two configurations with similar modeled costs may not be interchangeable in practice.

Structural stability therefore remains a relevant property even when economic differences are small.

### 11.2 A mathematical interpretation of decision instability

The observed distinction between structural and economic stability can be interpreted through the differences in expected objective values between competing facility configurations.

Consider two feasible configurations, $\boldsymbol{y}^{a}$ and $\boldsymbol{y}^{b}$.

Their true expected cost difference is


```math
\Delta_{a,b}
=
F(\boldsymbol{y}^{b})
-
F(\boldsymbol{y}^{a}).
```


For a training sample containing $N$ scenarios, the corresponding estimated difference is


```math
\widehat{\Delta}_{a,b,N}
=
\widehat{F}_N(\boldsymbol{y}^{b})
-
\widehat{F}_N(\boldsymbol{y}^{a}).
```


Define the sampling error in the estimated cost difference as


```math
\varepsilon_{a,b,N}
=
\widehat{\Delta}_{a,b,N}
-
\Delta_{a,b}.
```


It follows that


```math
\widehat{\Delta}_{a,b,N}
=
\Delta_{a,b}
+
\varepsilon_{a,b,N}.
```


Suppose configuration $\boldsymbol{y}^{a}$ has a lower true expected cost than configuration $\boldsymbol{y}^{b}$, so that


```math
\Delta_{a,b}>0.
```


The sampled objective will nevertheless rank configuration $\boldsymbol{y}^{b}$ ahead of configuration $\boldsymbol{y}^{a}$ whenever


```math
\widehat{\Delta}_{a,b,N}<0.
```


Equivalently,


```math
\varepsilon_{a,b,N}
<
-\Delta_{a,b}.
```


A reversal in the relative ordering of the two configurations can therefore occur when the sampling error is sufficiently large relative to their true expected cost difference.

This observation provides a useful interpretation of why near-optimal configurations may be difficult to distinguish using a finite scenario sample.

When the true expected cost difference is small, even a relatively small sampling error can reverse the ordering of two configurations.

When the expected cost difference is larger, a larger sampling error is required to produce such a reversal.

The relationship can also be examined through the variance of the sampled cost difference.

Define the scenario-dependent recourse cost difference as


```math
Z_{a,b}(\boldsymbol{D})
=
Q(\boldsymbol{y}^{b},\boldsymbol{D})
-
Q(\boldsymbol{y}^{a},\boldsymbol{D}).
```


The sampled cost difference can then be written as


```math
\widehat{\Delta}_{a,b,N}
=
\sum_{i\in I}
f_i(y_i^{b}-y_i^{a})
+
\frac{1}{N}
\sum_{s=1}^{N}
Z_{a,b}(\boldsymbol{D}^{(s)}).
```


Since the opening-cost difference is deterministic, the sampling variance is determined by the recourse cost differences.

Under independent and identically distributed demand scenarios,


```math
\mathrm{Var}
\left[
\widehat{\Delta}_{a,b,N}
\right]
=
\frac{
\mathrm{Var}
\left[
Z_{a,b}(\boldsymbol{D})
\right]
}{N}.
```


Let


```math
\sigma_{a,b}^{2}
=
\mathrm{Var}
\left[
Z_{a,b}(\boldsymbol{D})
\right].
```


The standard deviation of the estimated cost difference is therefore


```math
\mathrm{SD}
\left[
\widehat{\Delta}_{a,b,N}
\right]
=
\frac{\sigma_{a,b}}{\sqrt{N}}.
```


For $\sigma_{a,b}>0$, the ratio


```math
\frac{\Delta_{a,b}\sqrt{N}}{\sigma_{a,b}}
```


describes the magnitude of the true expected cost difference relative to its sampling standard deviation.

This ratio depends on three quantities:

- The expected cost difference between the competing configurations.
- The variability of their scenario-dependent cost differences.
- The number of training scenarios.

Consequently, the number of scenarios required to distinguish competing configurations depends not only on their expected cost difference but also on how differently they respond to uncertain demand.

This interpretation is consistent with the near-tie observed in city 2025 and the more expensive alternative identified in city 2026.

However, the present investigation does not systematically estimate these ratios for all competing configurations or establish that differences in objective separation are the sole explanation for the observed differences in structural stability.

Furthermore, the actual optimization problem involves competition among many feasible configurations rather than only two fixed alternatives.

The pairwise argument therefore provides a mathematical interpretation of a possible mechanism underlying decision instability, rather than a complete explanation of the observed selection probabilities.

### 11.3 Reliability of the optimal training objective

The results also highlight the distinction between the quality of a selected facility configuration and the reliability of the objective value reported by the sampled optimization problem.

The optimal training objective is calculated using the same scenarios that determine the selected facility configuration.

As discussed in Section 10.2, this introduces an optimization-induced tendency toward optimistic objective estimates.

At small scenario sample sizes, the observed optimism gaps are substantial.

For $N=10$, the mean gaps represent approximately 5.00%, 3.61% and 4.84% of the corresponding reference costs in cities 2024, 2025 and 2026, respectively.

These differences are considerably larger than the median relative excess costs of the selected configurations.

For example, in city 2024 at $N=10$, the mean relative excess cost is approximately 1.06%, while the mean optimism gap is approximately 5.00% of the reference cost.

Thus, the sampled optimization problem can identify a reasonably good facility configuration while providing an overly optimistic estimate of its expected total cost.

This distinction is also visible in the variability of the promised and realized costs.

For city 2024 at $N=10$, the standard deviation of the promised costs is approximately 409.4, whereas the standard deviation of the realized costs is approximately 92.7.

The ratio is approximately


```math
\frac{409.4}{92.7}
\approx 4.42.
```


The optimal training objective therefore exhibits substantially greater variability across repetitions than the estimated out-of-sample costs of the selected configurations.

Part of the variability in the promised cost reflects differences in the sampled demand realizations, rather than differences in the underlying economic quality of the selected facility configurations.

The out-of-sample evaluation removes this particular source of variation across training repetitions by evaluating all selected configurations on the same independent final scenario set.

For this reason, the optimal training objective should not be used as the sole indicator of solution quality.

A low training objective may reflect a favorable training sample rather than a genuinely superior facility configuration.

Similarly, a configuration obtained from a relatively expensive training sample may perform well when evaluated on independent demand scenarios.

Increasing the scenario sample size generally reduces the observed discrepancy between promised and realized costs.

However, the mean gap does not decrease monotonically over all investigated scenario counts.

The results therefore support the use of independent out-of-sample evaluation without establishing a particular scenario count at which the training objective becomes sufficiently reliable for every instance.

### 11.4 Economic consequences of accounting for demand uncertainty

The comparison with the mean-demand and greedy benchmarks provides evidence of the economic benefits of explicitly representing demand uncertainty in the investigated facility location problems.

The mean-demand benchmark replaces the uncertain demand vector with its expected value.

Its objective can be expressed as


```math
F_{\mathrm{MD}}(\boldsymbol{y})
=
\sum_{i\in I}f_i y_i
+
Q
\left(
\boldsymbol{y},
\mathbb{E}[\boldsymbol{D}]
\right).
```


By contrast, the stochastic optimization problem minimizes


```math
F(\boldsymbol{y})
=
\sum_{i\in I}f_i y_i
+
\mathbb{E}
\left[
Q(\boldsymbol{y},\boldsymbol{D})
\right].
```


The distinction between the two formulations is important because, in general,


```math
Q
\left(
\boldsymbol{y},
\mathbb{E}[\boldsymbol{D}]
\right)
\neq
\mathbb{E}
\left[
Q(\boldsymbol{y},\boldsymbol{D})
\right].
```


For the present model, a stronger relationship can be established.

For a fixed facility configuration, the recourse problem is a linear program in which demand enters the right-hand side of the demand-balance constraints.

Its optimal value is a convex function of the demand vector.

Consequently, Jensen's inequality gives


```math
Q
\left(
\boldsymbol{y},
\mathbb{E}[\boldsymbol{D}]
\right)
\leq
\mathbb{E}
\left[
Q(\boldsymbol{y},\boldsymbol{D})
\right].
```


Adding the deterministic opening cost to both sides yields


```math
F_{\mathrm{MD}}(\boldsymbol{y})
\leq
F(\boldsymbol{y}).
```


Thus, evaluating a fixed facility configuration only at mean demand cannot exceed its true expected cost under the assumptions of the present model.

This inequality does not imply that every configuration obtained from a stochastic sample must outperform the mean-demand configuration.

It does, however, illustrate why replacing uncertain demand with its expected value can underestimate the economic consequences of demand variability.

In particular, facility capacity and unmet-demand penalties introduce costs that depend on the distribution of demand rather than only its mean.

The spatial dependence of demand is also relevant.

Demand increases in several zones may occur simultaneously, creating aggregate capacity requirements that are not represented by the mean-demand vector.

The stochastic formulation accounts for such outcomes through its scenario-dependent recourse decisions.

The observed benchmark comparisons are summarized below.

| City seed | Mean-demand plan relative excess | Greedy plan relative excess | Mean relative excess of SAA plans at N = 10 |
|---:|---:|---:|---:|
| 2024 | 10.43% | 17.25% | 1.06% |
| 2025 | 10.11% | 23.30% | 2.05% |
| 2026 | 6.32% | 13.74% | 2.74% |

All values are calculated relative to the corresponding reference configuration on the common final evaluation sample.

Even at the smallest investigated scenario count, the mean realized cost of the SAA configurations is substantially lower than the estimated costs of both benchmarks in every city.

This is an important observation because it indicates that useful economic improvements can be obtained before the sampled optimization problems achieve strong structural stability.

Nevertheless, these comparisons should not be interpreted as evidence that every individual SAA configuration outperforms the mean-demand configuration.

For example, in city 2026, the mean-demand configuration is also selected by several independently sampled stochastic optimization problems.

The observed improvements concern average economic performance across repetitions and the estimated costs of the reference configurations.

The benchmark comparisons also do not establish the exact value of the stochastic solution, since the reference configurations have not been certified as global optima of the original stochastic problems.

They instead provide empirical estimates of the economic advantage of the investigated stochastic solutions over the specified deterministic and heuristic benchmarks.

### 11.5 Upper-tail economic outcomes at small scenario sample sizes

Although the average and median relative excess costs are generally favorable, the results reveal a potential weakness of using small scenario samples.

Some independently generated training samples produce facility configurations whose estimated expected costs are considerably higher than those of the reference configurations.

At $N=10$, the largest observed relative excess costs are approximately 8.11%, 9.34% and 6.97% in cities 2024, 2025 and 2026, respectively.

These outcomes are substantially larger than the corresponding median relative excess costs.

The difference between typical and relatively unfavorable outcomes is particularly pronounced in city 2025.

Its median relative excess cost at $N=10$ is approximately 0.0043%, while its 95th percentile is approximately 7.43%.

This indicates that favorable typical performance does not eliminate the possibility of selecting a considerably more expensive facility configuration.

For a decision maker, this distinction may be more important than a small improvement in average cost.

Facility-opening decisions are generally made before the uncertain demand is observed. Once implemented, changing those decisions may require additional investment or operational disruption.

A sampling method that usually produces good configurations but occasionally produces substantially more expensive ones may therefore be less attractive than its median performance suggests.

This observation motivates the consideration of upper quantiles and other measures of unfavorable economic outcomes when evaluating scenario-generation and stabilization methods.

It is important, however, to distinguish the variability studied here from the variability of operating costs across individual demand scenarios.

The reported relative excess distribution describes variation in estimated expected costs across facility configurations obtained from different training samples.

It does not directly describe the distribution of operating costs experienced by a fixed configuration under uncertain demand.

These are two different sources of risk:

- Sampling-induced decision risk, arising from the dependence of the selected configuration on the training sample.
- Operational demand risk, arising from uncertain demand after a facility configuration has been selected.

The present investigation primarily examines the first of these.

The second is relevant to future investigations involving risk-averse stochastic optimization.

A risk-averse formulation may reduce unfavorable operating-cost outcomes without necessarily reducing sampling-induced decision instability.

Its effect on both properties must therefore be evaluated rather than assumed.

### 11.6 Implications for scenario sample size

Increasing the number of training scenarios improves several aspects of solution quality in the investigated instances.

However, the results do not identify a universally appropriate scenario sample size.

At $N=100$, the reference-selection proportions are 56%, 66% and 98% in cities 2024, 2025 and 2026, respectively.

The same scenario sample size therefore produces substantially different levels of structural stability across the three instances.

The economic implications of these differences are also instance-dependent.

City 2025 exhibits very small estimated cost differences between its two configurations selected at $N=100$, despite a reference-selection proportion of only 66%.

In this instance, requiring a substantially higher reference-selection proportion may offer limited additional economic benefit.

City 2026, by contrast, contains a frequently selected alternative configuration whose estimated expected cost is considerably higher than that of the reference configuration.

Avoiding such alternatives may provide a stronger economic justification for increasing the scenario count.

The appropriate sample size therefore depends on the purpose of the optimization.

If the primary objective is to obtain a configuration with a low expected total cost, economic stability measures may be more informative than reference-selection frequency alone.

If reproducibility of the facility-opening decisions is important, structural stability measures require greater attention.

If the optimization output is also used for budgeting or financial planning, the optimism gap becomes particularly relevant.

Computational requirements must also be considered.

As established in Section 3, the number of second-stage decision variables and constraints grows linearly with the number of scenarios.

However, the computational effort required to solve the resulting mixed-integer optimization problem need not grow linearly.

Increasing the scenario sample size may therefore involve a trade-off between improved statistical reliability and increased computational effort.

The results suggest that scenario sample size should be assessed jointly through structural stability, economic performance, objective-value reliability and computational requirements.

The present investigation does not establish an optimal sample-size selection rule, and no universal recommendation concerning the number of scenarios is made.

### 11.7 Implications for scenario generation and stabilization

The baseline investigation uses independently generated demand scenarios drawn from a known spatially correlated lognormal distribution.

This controlled setting isolates the effect of finite-sample variability without introducing uncertainty concerning the underlying demand model.

The observed results provide a basis for investigating whether alternative scenario-generation and stabilization methods can improve solution quality at a given computational budget.

Three directions are particularly relevant.

#### 11.7.1 Alternative scenario-generation methods

The baseline uses direct random sampling from the specified demand distribution.

Alternative sampling and scenario-reduction methods may produce training sets that represent economically important demand outcomes more effectively at the same scenario count.

Potential improvements could arise from better representation of aggregate demand variability, spatial dependence or relatively unfavorable demand realizations.

However, a scenario set that reproduces the statistical characteristics of demand more accurately does not necessarily produce a more stable or economically superior facility configuration.

The effectiveness of alternative scenario-generation methods must therefore be assessed using optimization-based performance measures as well as statistical measures of distributional representation.

#### 11.7.2 Consensus and regularization

The observed variation in facility-opening decisions motivates the investigation of methods that combine information from several independently sampled optimization problems.

A consensus-based approach could use repeated solutions to identify facility-opening decisions that occur consistently across training samples.

Regularization could also be used to discourage undesirable variation in the selected configurations.

Nevertheless, greater structural stability is not automatically beneficial.

In instances containing several configurations with similar expected costs, forcing agreement with a particular configuration may provide little economic improvement.

In other instances, excessive stabilization may prevent the selection of configurations that respond more effectively to the underlying demand distribution.

Any proposed stabilization method should therefore be evaluated in terms of both the reduction in structural variability and the resulting change in expected total cost.

The additional computational effort required to construct the stabilized configuration should also be included in the comparison.

#### 11.7.3 Risk-averse stochastic optimization

The relatively unfavorable economic outcomes observed at small scenario sample sizes also motivate the investigation of risk-averse formulations.

A risk measure such as Conditional Value-at-Risk (CVaR) could be incorporated into the stochastic optimization objective to place additional emphasis on unfavorable operating-cost outcomes.

Such a formulation may change the selected facility configurations by favoring decisions that perform better under high-cost demand realizations.

However, reducing operational demand risk is not equivalent to reducing the variability of decisions across independently generated training samples.

A risk-averse objective may itself be sensitive to how accurately the training scenarios represent the upper tail of the operating-cost distribution.

Its effect on structural stability, economic stability and the optimism gap is therefore an empirical question.

Future comparisons should distinguish the additional expected cost associated with risk aversion from any improvement in unfavorable operating-cost outcomes or sampling-induced decision stability.

The baseline results provide the risk-neutral comparison against which these effects can be evaluated.

### 11.8 Interpretation

The principal finding of this investigation is that the reliability of a scenario-based stochastic optimization problem cannot be adequately assessed using a single performance measure.

Reference-selection frequency provides information about the reproducibility of facility-opening decisions but does not directly measure the economic consequences of selecting an alternative configuration.

The optimal training objective provides information about performance on the sampled demand scenarios but may underestimate the expected cost of the selected configuration.

Mean and median relative excess costs describe important aspects of economic performance but may conceal relatively unfavorable outcomes.

The combined use of structural stability measures, independent out-of-sample evaluation, optimism-gap analysis and distributional measures of relative excess cost therefore provides a more informative assessment of scenario-based solutions.

Within the three investigated synthetic instances, increasing scenario sample size generally improves structural and economic stability and reduces the discrepancy between promised and realized costs.

The magnitude of these improvements, however, depends on the characteristics of the underlying facility location problem.

These findings establish the computational baseline for subsequent investigations into scenario-generation and decision-stabilization methods.

The remaining research question is not simply whether larger scenario samples produce better solutions, but whether alternative methods can achieve comparable or improved economic performance and decision reliability at a comparable computational cost.

---

## 12. Limitations

The computational investigation provides evidence concerning the relationship between scenario sample size, structural decision stability and economic performance in stochastic facility location. However, the interpretation of these findings must account for the assumptions of the model, the experimental design and the statistical procedures used in the analysis.

### 12.1 Scope of the synthetic instances

The investigation considers three synthetic city instances generated using distinct city seeds, each containing 12 candidate facility locations and 40 demand zones.

Although the instances differ in their geographical configurations, demand means, facility capacities and opening costs, they are constructed using the same underlying generation procedure.

The experiments therefore examine variation between instances within a common problem class rather than variation across fundamentally different facility location problems.

In particular, the following characteristics remain fixed:

- The number of candidate facilities and demand zones.
- The geographical dimensions of the service region.
- The functional form of the demand distribution.
- The coefficient of variation of individual zone demands.
- The spatial correlation length.
- The transportation cost structure.
- The unmet-demand penalty.
- The underlying two-stage optimization formulation.

The results demonstrate that structural and economic stability can differ considerably even between instances generated under the same general assumptions.

However, three instances are insufficient to characterize the full range of possible facility location problems.

The investigation does not establish how the observed relationships change with problem dimension, capacity scarcity, transportation networks, demand variability or alternative penalty structures.

The conclusions should therefore be interpreted as findings for the investigated synthetic instances rather than universal properties of stochastic facility location.

### 12.2 Simplification of the facility location model

The optimization model represents facility-opening decisions, transportation costs, capacity restrictions and unmet-demand penalties within a two-stage stochastic programming framework.

Several features that may be relevant in practical facility location problems are not explicitly represented.

Transportation costs are based on Euclidean distances rather than actual transportation networks. Facility capacities and opening costs are generated synthetically, and the model does not incorporate congestion, travel-time uncertainty, facility disruptions or geographical restrictions on service provision.

The model also assumes that demand can be divided among multiple facilities through continuous allocation variables.

Furthermore, unmet demand is permitted at a specified penalty cost. This assumption guarantees relatively complete recourse, since any demand realization can be accommodated through a combination of facility allocations and unmet-demand variables.

While this property is mathematically and computationally useful, it does not impose a guaranteed minimum service level.

A configuration with a low expected total cost may still produce unacceptable service outcomes under particular demand realizations.

The present investigation does not independently assess service reliability through measures such as the probability of unmet demand, the distribution of unmet-demand quantities or service-level constraints.

These modeling choices are appropriate for isolating the effects of scenario sampling, but they limit the direct operational interpretation of the resulting facility configurations.

### 12.3 Known-distribution experimental setting

The demand-generating distribution is explicitly specified in the baseline investigation.

Training scenarios, reference scenarios and final evaluation scenarios are generated from the same underlying spatially correlated lognormal demand model.

The scenario sets are separated according to their experimental roles, but they share the same distributional assumptions.

This controlled setting is useful because it isolates sampling variability from uncertainty concerning the demand-generating distribution itself.

In practical applications, however, the true demand distribution is generally unknown and must be estimated from historical observations, forecasts or other available information.

Such estimation introduces additional sources of uncertainty, including:

- Errors in estimated demand means and variances.
- Errors in estimated spatial dependence.
- Incorrect distributional assumptions.
- Changes in demand patterns over time.
- Limited representation of unusual or extreme demand outcomes.

These sources of uncertainty are not investigated in the present baseline.

The final evaluation sample therefore measures performance on independent realizations from the assumed demand distribution rather than performance under distributional misspecification.

The reported out-of-sample results should not be interpreted as evidence of robustness to distribution shifts or inaccuracies in demand estimation.

Investigating alternative demand models, empirically estimated distributions and distributional perturbations would provide a broader assessment of the reliability of the selected facility configurations.

### 12.4 Approximation of the reference configurations

The reference configurations provide a common benchmark for evaluating structural and economic stability within each city.

Their construction involves screening all feasible facility-opening configurations using an initial sample of 100 scenarios, followed by evaluating the 50 highest-ranked configurations on a larger reference sample containing 5,000 scenarios.

This procedure provides a computationally manageable approximation of a high-quality stochastic solution.

Nevertheless, two sources of uncertainty remain.

First, the initial screening procedure may exclude configurations that would have performed favorably on the larger reference sample.

Second, the expected total costs of the retained configurations are themselves estimated using a finite reference sample.

Consequently, the selected reference configuration is the best configuration among the evaluated finalists on the specified reference sample, rather than a certified global optimum of the original stochastic optimization problem.

The screening diagnostics and comparisons with the runner-up configurations provide information about the reliability of the reference-selection procedure.

However, these diagnostics do not establish that the screening procedure retained the true optimal configuration.

They also do not eliminate the possibility that another configuration has a lower true expected cost.

This limitation has two important implications.

First, the reference-selection proportion measures the probability of reproducing a particular benchmark configuration rather than the probability of selecting a certified global optimum.

Second, the relative excess cost measures economic performance relative to the reference configuration rather than the true optimality gap.

For a selected configuration $\boldsymbol{y}$, the estimated relative excess cost is


```math
\widehat{e}_c(\boldsymbol{y})
=
100
\frac{
\widetilde{F}_c(\boldsymbol{y})
-
\widetilde{F}_c(\boldsymbol{y}_c^{\mathrm{ref}})
}{
\widetilde{F}_c(\boldsymbol{y}_c^{\mathrm{ref}})
}.
```


By contrast, the true relative optimality gap would be


```math
e^{*}(\boldsymbol{y})
=
100
\frac{
F(\boldsymbol{y})-v^{*}
}{
v^{*}
},
```


where


```math
v^{*}
=
\min_{\boldsymbol{y}\in\mathcal{Y}}
F(\boldsymbol{y}).
```


Since $v^{*}$ is not known, the true relative optimality gap cannot be calculated directly.

The two quantities should therefore not be treated as interchangeable.

In particular, an estimated relative excess cost of zero indicates agreement with the estimated reference cost, not necessarily global optimality.

A negative relative excess cost is also possible because the reference configuration is not guaranteed to minimize the objective on the independent final evaluation sample.

This limitation is particularly relevant in city 2025, where the reference configuration and a frequently selected alternative have very similar estimated expected costs.

In such cases, reference-selection frequency may provide a less informative measure of economic performance than direct cost comparisons.

### 12.5 Finite final evaluation sample

All selected configurations and benchmarks within each city are evaluated using a common independent final sample containing 10,000 demand scenarios.

Using the same scenarios for all configurations improves the comparability of their estimated costs and enables paired statistical comparisons.

Nevertheless, the final evaluation objective remains a Monte Carlo approximation of the true expected objective.

For a fixed configuration $\boldsymbol{y}$,


```math
\widetilde{F}_c(\boldsymbol{y})
=
\sum_{i\in I}f_i y_i
+
\frac{1}{M}
\sum_{s=1}^{M}
Q\left(
\boldsymbol{y},
\widetilde{\boldsymbol{d}}_c^{(s)}
\right).
```

where


```math
M=10000.
```


Although the evaluation sample is considerably larger than the training samples, its finite size introduces residual sampling uncertainty.

The paired cost comparisons quantify this uncertainty for the differences between particular configurations.

For two fixed configurations, the standard error of their estimated cost difference is calculated from the scenario-wise paired differences.

This provides a more informative assessment than comparing the two estimated expected costs without accounting for their dependence on the common evaluation scenarios.

However, these intervals concern the particular configurations included in the comparison. They do not establish simultaneous cost rankings across all feasible configurations.

Furthermore, the final evaluation scenarios are not used to select the original facility configurations, but the decision to report particular alternative-plan comparisons was made after examining the main results.

The paired confidence intervals therefore quantify Monte Carlo uncertainty for the specified comparisons without accounting for their post hoc selection for reporting.

A separate limitation concerns the bootstrap intervals calculated across training repetitions.

These intervals treat the final evaluation sample as fixed and quantify variability associated with independently generated training samples.

They do not incorporate the additional uncertainty that would arise if the final evaluation sample were independently regenerated.

The reported uncertainty measures should therefore be interpreted according to their respective sources of variability.

### 12.6 Number of training repetitions

Each experimental setting contains 50 independently generated training repetitions.

This provides a consistent basis for comparing scenario counts and calculating empirical measures of structural and economic stability.

Nevertheless, estimates obtained from 50 repetitions remain subject to sampling variability.

For example, the reference-selection proportion is estimated as


```math
\widehat{p}_N
=
\frac{K_N}{50},
```


where $K_N$ is the number of repetitions selecting the reference configuration.

A change of one reference selection therefore corresponds to a change of two percentage points in the estimated proportion.

The finite number of repetitions limits the precision with which relatively small differences between scenario counts can be estimated.

This limitation is reflected in the exploratory adjacent comparisons, where only two of the eight Bonferroni-adjusted confidence intervals exclude zero.

The remaining intervals do not establish the absence of an improvement. They indicate that the available repetitions do not distinguish the corresponding differences from zero under the adopted statistical procedure.

The number of repetitions also limits the reliability of empirical upper-tail measures.

For example, the empirical 95th percentile of relative excess cost is determined primarily by a small number of observations near the upper end of the distribution.

Similarly, the maximum observed relative excess cost depends strongly on whether relatively unfavorable training samples occur among the 50 repetitions.

The observed maxima therefore describe the most expensive configurations encountered during the experiments rather than upper bounds on possible future outcomes.

Additional training repetitions would improve the precision of the estimated reference-selection probabilities, cost summaries and upper quantiles.

However, the required number of repetitions would depend on the desired statistical precision and the magnitude of the differences being investigated.

### 12.7 Exploratory statistical analyses

The principal research hypotheses were established before the main computational experiments and preserved in the version-controlled experimental protocol.

Several additional statistical analyses were introduced after the main results had been examined.

These include:

- Paired comparisons involving frequently selected alternative configurations.
- Newcombe confidence intervals for adjacent changes in reference-selection probabilities.
- Cochran–Armitage trend tests using logarithmic scenario-count scores.
- The bootstrap comparison of the mean optimism gaps at $N=100$ and $N=200$ in city 2024.

These analyses provide useful information about patterns identified in the computational results.

Nevertheless, their introduction after examination of the results means that they should be interpreted as exploratory.

The reported confidence intervals and p-values do not account for the selection of the statistical procedures, comparison targets or directional hypotheses after the results were observed.

The Bonferroni adjustment used for adjacent reference-selection comparisons addresses multiplicity within each city-specific comparison family.

It does not account for multiplicity across all three cities, the trend tests, the paired cost comparisons or the exploratory optimism-gap comparison.

Moreover, the Newcombe intervals and the normal approximation underlying the Cochran–Armitage tests are approximate statistical procedures.

The resulting confidence levels and p-values are therefore nominal rather than exact finite-sample guarantees.

The statistical findings support the interpretation of the observed experimental patterns but do not constitute independent confirmation of those patterns.

A subsequent investigation using newly generated training samples and a statistical analysis plan established in advance would provide a stronger basis for confirmatory inference.

### 12.8 Restricted range of scenario sample sizes

The investigation considers five scenario sample sizes for city 2024 and three scenario sample sizes for each of the other cities.

The largest investigated scenario count is 200 for city 2024 and 100 for cities 2025 and 2026.

These ranges are sufficient to examine changes in solution behavior over the investigated finite-sample settings.

However, they do not establish the behavior of the selected configurations as the scenario sample size tends to infinity.

In particular, the results do not establish:

- Convergence of the reference-selection probability to one.
- Strict monotonicity of the underlying reference-selection probabilities.
- Convergence of the mean optimism gap to zero.
- An exact convergence rate for the variability of the optimal training objective.
- A scenario sample size beyond which additional scenarios provide no meaningful improvement.

The observed inverse square-root scaling of promised-cost variability is a descriptive finding over the investigated range.

It is not a formal estimate or verification of an asymptotic convergence rate.

Similarly, the non-monotonic changes in the empirical optimism gaps at larger scenario counts cannot be fully characterized using the available scenario sizes and repetitions.

The results therefore describe finite-sample behavior rather than establish general asymptotic properties of the SAA solutions.

### 12.9 Computational scalability

The deterministic equivalent of the two-stage stochastic facility location problem grows with the number of candidate facilities, demand zones and training scenarios.

For $m$ candidate facilities, $n$ demand zones and $N$ scenarios, the formulation contains


```math
m+(mn+n)N
```


decision variables and


```math
(m+n)N
```


structural constraints, excluding variable bounds and integrality restrictions.

The number of binary facility-opening variables remains equal to $m$, while the number of continuous recourse variables grows linearly with $N$.

Although this formulation growth is predictable, mixed-integer optimization time depends on additional factors, including the strength of the formulation, the instance characteristics and the behavior of the solver.

The successful completion of all 550 optimization runs demonstrates computational feasibility for the investigated problem dimensions and scenario counts.

It does not establish that comparable computational performance can be achieved for substantially larger instances.

The reference-construction procedure presents an additional scalability limitation.

With 12 candidate facilities, the number of possible facility-opening configurations is


```math
2^{12}=4096.
```


This makes enumeration-based screening computationally feasible for the present investigation.

For a general problem containing $m$ candidate facilities, however, the number of possible configurations is


```math
2^m.
```


For example:

| Number of candidate facilities | Number of possible configurations |
|---:|---:|
| 12 | 4,096 |
| 20 | 1,048,576 |
| 30 | 1,073,741,824 |
| 40 | 1,099,511,627,776 |

The exponential growth makes exhaustive configuration screening unsuitable for sufficiently large instances.

Alternative approaches to constructing high-quality reference solutions would therefore be required for larger facility location problems.

Possible approaches include larger-sample stochastic optimization, decomposition methods and statistical procedures for estimating optimality gaps.

These alternatives have not been implemented or evaluated in the present investigation.

### 12.10 Numerical accuracy and computational verification

All 550 experimental optimization runs completed successfully with the solver reporting optimal termination under the specified numerical settings.

The relative mixed-integer optimality-gap tolerance was set to $10^{-9}$, and the per-run time limit was 900 seconds.

The reported solutions should therefore be understood as solutions obtained to optimality within the specified solver tolerances rather than exact-arithmetic mathematical solutions.

The computational framework includes automated tests, comparisons with explicitly enumerated small problems and checks of the recourse evaluation procedure.

These checks provide evidence that the implementation behaves consistently with the intended mathematical formulation.

However, numerical verification is necessarily limited to the cases and properties examined.

The automated tests do not constitute a formal proof of correctness for every possible facility location instance.

Similarly, agreement between alternative recourse evaluation procedures on the tested configurations and demand scenarios does not establish agreement for every possible input.

The reporting implementation introduces an additional distinction.

The report-table generator validates the saved numerical summaries against the experimental design and checks their consistency with one another.

It does not independently resolve all 550 optimization problems or reconstruct every reported statistic directly from the original demand scenarios.

The computational verification therefore combines mathematical checks, automated tests, numerical comparisons and consistency validation without claiming exhaustive formal verification of the entire computational framework.

### 12.11 Interpretation of economic stability

Economic stability in the present investigation is primarily assessed through estimated expected total costs.

A configuration is considered economically favorable when its estimated expected cost is close to the reference cost.

This definition does not imply that the configuration performs favorably under every demand realization.

Two configurations with similar expected total costs may differ in:

- The variability of their operating costs.
- The frequency and severity of unmet demand.
- Their performance under unusually high demand.
- Their exposure to unfavorable spatial demand patterns.
- The distribution of service outcomes across demand zones.

The risk-neutral expected-cost objective does not distinguish configurations solely on the basis of these properties.

Furthermore, the upper-tail relative excess measures examined in this investigation concern the distribution of estimated expected costs across independently selected configurations.

They do not directly measure the upper tail of the operating-cost distribution for a fixed configuration.

The present findings therefore concern economic stability with respect to expected-cost performance under repeated scenario sampling.

A broader assessment of economic reliability would require additional risk and service-performance measures.

This distinction is particularly important for subsequent investigations involving risk-averse objectives such as Conditional Value-at-Risk.

### 12.12 Scope of the conclusions

The limitations identified above define the scope within which the experimental findings should be interpreted.

The investigation establishes that, for the three synthetic facility location instances considered:

- Larger scenario samples generally produce more consistent facility-opening decisions.
- Economic stability can emerge before strong structural decision stability is achieved.
- Small scenario samples can produce optimistic training objective values.
- Favorable median economic performance can coexist with relatively expensive individual outcomes.
- Scenario-based solutions provide substantial average economic improvements over the investigated deterministic and heuristic benchmarks.

The investigation does not establish that these findings hold for every stochastic facility location problem.

Nor does it identify a universally appropriate scenario sample size, certify the global optimality of the reference configurations or demonstrate the effectiveness of alternative scenario-generation and stabilization methods.

The value of the baseline investigation lies in providing a controlled and reproducible computational setting in which these relationships can be examined systematically.

The identified limitations also provide specific directions for extending the investigation, particularly through broader instance classes, alternative demand models, additional repetitions, scalable reference-solution procedures and explicit measures of operational risk.

These extensions would allow the subsequent research to examine which findings remain consistent when the assumptions of the present baseline are relaxed.

---

## 13. Reproducibility

The computational framework was developed to ensure that the experimental procedures, numerical results and statistical analyses could be examined and reproduced. The mathematical formulation, source code, experimental protocol, optimization outputs and supporting documentation are maintained within a version-controlled repository.

The repository is available at:

https://github.com/Akeem-Akinyemi/stochastic-facility-location-stability

Three aspects of computational reproducibility are distinguished in this investigation:

- Reproduction of the original optimization experiments.
- Regeneration of statistical summaries, figures and report tables from saved experimental results.
- Verification of the mathematical and computational implementation.

This distinction allows the reported findings to be examined without necessarily repeating all 550 optimization runs.

### 13.1 Computational environment

The computational investigation was implemented in Python using scientific computing, mathematical optimization and statistical analysis libraries.

The principal software versions recorded in the computational environment are listed below.

| Software | Version | Purpose |
|---|---|---|
| Python | 3.14.7 | Programming environment |
| NumPy | 2.5.4 | Numerical computation, random sampling and matrix operations |
| SciPy | 1.18.1 | Mathematical optimization and statistical computation |
| highspy | 1.15.1 | Direct interface to the HiGHS optimization solver |
| pandas | 3.0.6 | Processing and analysis of experimental results |
| Matplotlib | 3.11.2 | Generation of figures |
| pytest | 9.1.1 | Automated testing |
| psutil | 7.2.2 | System resource monitoring |
| scikit-learn | 1.9.1 | Supporting scientific computing tools |
| joblib | 1.6.0 | Supporting computational utilities |

The stochastic facility location problems are formulated as sparse mixed-integer linear programs and solved using the HiGHS solver through `scipy.optimize.milp`.

The recourse evaluation framework also supports the direct HiGHS interface provided by `highspy`.

The development environment is documented in [requirements.txt](../requirements.txt), which contains pinned package versions, including supporting dependencies and packages associated with the notebook environment.

The original requirements file omitted `highspy`, although version 1.15.1 was installed and used during the computational investigation. This dependency was subsequently added during the preparation of the research documentation.

The correction records an existing component of the computational environment without changing the mathematical formulation, solver settings or previously generated experimental results.

The requirements file was prepared for the Windows environment used in this investigation. It includes platform-specific dependencies and should not be regarded as a platform-independent installation specification.

The recorded Python and package versions were checked against the existing computational environment. The installed package dependencies were also checked using:

```powershell
python -m pip check
```

The dependency check reported no broken requirements.

### 13.2 Hardware and solver configuration

The main computational experiments were conducted on a Windows computer with 14 logical processors and approximately 15.40 GB of system memory.

The principal computational settings were as follows.

| Setting | Value |
|---|---:|
| Parallel worker processes | 4 |
| Time limit per optimization run | 900 seconds |
| Relative mixed-integer optimality-gap tolerance | $10^{-9}$ |
| Training repetitions per setting | 50 |
| Total experimental settings | 11 |
| Total optimization runs | 550 |

The number of parallel worker processes was selected following preliminary timing experiments on the separate pilot city.

These preliminary experiments were used to identify a computationally practical worker configuration without modifying the mathematical formulation or the main experimental design.

The timing procedure and subsequent computational observations are documented in [protocol.md](protocol.md) and [deviations.md](deviations.md).

All 550 scheduled optimization runs completed successfully with solver status 0.

The resulting configurations are therefore treated as solutions obtained to optimality within the specified solver tolerances rather than exact-arithmetic mathematical solutions.

The recorded execution times are specific to the hardware, software environment and system conditions under which the experiments were conducted.

Reproduction on a different computer may produce different execution times even when the mathematical results agree.

### 13.3 Version control and experimental provenance

Git is used to maintain the source code, experimental protocol, tests, documentation and numerical results.

The experimental protocol was preserved before the main computational experiments through the annotated Git tag `protocol-v1`.

The completed baseline computational investigation and its exploratory statistical analyses were subsequently preserved through the annotated Git tag `baseline-v1`.

The principal repository references associated with the investigation are listed below.

| Repository reference | Description |
|---|---|
| `protocol-v1` | Frozen experimental protocol established before the main experiments |
| `e6a7c641` | Final paired cost comparisons for the three cities |
| `46197e47` | Validated cross-city consolidation |
| `3890fa01` | Validated exploratory reference-selection analysis |
| `baseline-v1` | Preserved baseline computational investigation at commit `3890fa01` |
| `30d29071` | Editorial corrections to the deviations log |
| `57b8ee73` | Validated report tables and saved exploratory gap output |

The experimental protocol specifies the research hypotheses, synthetic instance parameters, scenario sample sizes, training repetitions, evaluation procedures and principal performance measures.

Changes and methodological additions introduced after the protocol was frozen are documented separately in [deviations.md](deviations.md).

The protocol is version-controlled rather than externally preregistered. Its preservation provides a historical record of the experimental design against which subsequent changes can be examined.

The report-table generator and saved exploratory gap output were added after the creation of the `baseline-v1` tag.

These reporting additions organize and validate the existing computational results without modifying the underlying facility location formulation or repeating the original optimization experiments.

The original Git tags are retained to preserve the historical states of the investigation.

The repository history can be examined using:

```powershell
git log --oneline

git show-ref --tags

git show protocol-v1

git show baseline-v1
```

The source revision associated with the reporting implementation can be examined using:

```powershell
git show 57b8ee73
```

### 13.4 Random-number generation and scenario reproducibility

Random-number generation is controlled through explicitly specified seeds.

The synthetic city instances are identified by their city seeds.

| Instance | City seed |
|---|---:|
| Pilot city | 1 |
| Main experimental city | 2024 |
| Additional experimental city | 2025 |
| Additional experimental city | 2026 |

The demand scenarios associated with each training repetition are generated using a deterministic seed specification based on the city seed, scenario count and repetition identifier.

The training random-number generator is initialized as follows:

```python
rng = np.random.default_rng([city_seed, N, rep, 1])
```

Here:

- `city_seed` identifies the synthetic facility location instance.
- `N` specifies the number of training scenarios.
- `rep` identifies the training repetition.
- The final integer distinguishes the training random-number stream.

For a particular city, scenario count and repetition identifier, this construction provides a reproducible specification of the corresponding training sample.

The generated sample does not depend on the order in which the optimization runs are executed.

This property is particularly useful when experiments are executed in parallel or resumed following an interruption.

The development, reference and final evaluation samples use separately specified random-number seeds.

| Scenario set | Seed | Number of scenarios | Purpose |
|---|---:|---:|---|
| Development | 101 | 1,000 | Implementation development and debugging |
| Reference | 303 | 5,000 | Construction of reference configurations |
| Final evaluation | 202 | 10,000 | Independent evaluation of selected configurations |

The reference screening sample consists of the first 100 scenarios of the corresponding 5,000-scenario reference sample.

The separation of the scenario sets prevents the final evaluation scenarios from being used directly to select the original facility configurations.

Within each city, every selected configuration and benchmark is evaluated on the same final demand scenarios.

This common evaluation design improves the comparability of estimated costs and enables scenario-wise paired comparisons.

The same numerical seeds are used for the corresponding development, reference and final evaluation sets across the three cities. However, the city-specific demand parameters and spatial dependence structures differ.

Consequently, the resulting samples represent different demand distributions, but the reuse of random-number seeds means that the cross-city evaluations should not automatically be treated as statistically independent.

The statistical analyses are therefore conducted primarily within individual cities.

### 13.5 Repository organization

The repository separates the mathematical implementation, experimental outputs, statistical analysis, automated tests and research documentation.

Its principal structure is:

```text
stochastic-facility-location-stability/
│
├── src/
│   ├── __init__.py
│   ├── city.py
│   ├── demand.py
│   ├── model.py
│   ├── evaluate.py
│   ├── benchmarks.py
│   ├── reference.py
│   ├── experiment.py
│   ├── prepare_city.py
│   ├── evaluate_runs.py
│   ├── analyze.py
│   ├── paired_comparisons.py
│   ├── cross_city.py
│   ├── exploratory_share_analysis.py
│   ├── exploratory_gap.py
│   ├── report_tables.py
│   ├── brute_force_check.py
│   ├── first_solve.py
│   ├── pilot_checks.py
│   └── verify.py
│
├── tests/
├── notebooks/
├── results/
│
├── docs/
│   ├── protocol.md
│   ├── deviations.md
│   ├── model_notes.md
│   ├── notes_stochastic_programming.md
│   ├── note.tex
│   ├── note.pdf
│   ├── report_tables.md
│   └── baseline_report.md
│
├── solver_test.py
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

The responsibilities of the principal computational modules are summarized below.

| Module | Responsibility |
|---|---|
| `city.py` | Generation of synthetic facility location instances |
| `demand.py` | Construction and sampling of spatially correlated demand |
| `model.py` | Formulation and solution of the stochastic facility location problem |
| `evaluate.py` | Evaluation of fixed facility configurations |
| `benchmarks.py` | Construction of mean-demand and greedy benchmark configurations |
| `reference.py` | Enumeration-based screening and reference-plan construction |
| `experiment.py` | Execution and management of repeated optimization experiments |
| `prepare_city.py` | Preparation of reference and benchmark configurations |
| `evaluate_runs.py` | Out-of-sample evaluation of experimental configurations |
| `analyze.py` | Calculation of city-specific stability and cost metrics |
| `paired_comparisons.py` | Paired comparisons of configuration costs |
| `cross_city.py` | Consolidation and validation of results across cities |
| `exploratory_share_analysis.py` | Adjacent reference-selection comparisons and trend tests |
| `exploratory_gap.py` | Exploratory comparison of optimism gaps |
| `report_tables.py` | Validation and generation of numerical report tables |

Additional scripts support preliminary computations, pilot experiments, enumeration-based checks and numerical verification.

This organization separates the mathematical model from the procedures used to generate, evaluate and interpret the experimental results.

### 13.6 Experimental records and metadata

The experimental outputs are retained in the `results/` directory.

For each city, the original optimization results are stored separately from the subsequently evaluated results and statistical summaries.

The principal city-specific outputs are listed below.

| File pattern | Contents |
|---|---|
| `main_<city>.config.json` | Recorded experiment configuration |
| `main_<city>.csv` | Original optimization runs |
| `main_<city>.sessions.jsonl` | Experiment execution records and metadata |
| `plans_<city>.json` | Reference and benchmark configurations |
| `main_<city>_evaluated.csv` | Optimization runs with out-of-sample cost estimates |
| `main_<city>_summary.json` | Evaluation summary and numerical verification information |
| `main_<city>_metrics.csv` | Statistical summaries by scenario sample size |
| `main_<city>_site_frequencies.csv` | Individual facility-selection frequencies |
| `main_<city>_paired.csv` | Paired cost comparisons |
| `main_<city>_fig_*.png` | City-specific graphical summaries |

The placeholder `<city>` is replaced by the corresponding city seed.

The original optimization records include the scenario count, repetition identifier, selected facility configuration, promised objective value, solution time and solver termination status.

The experiment runner also records execution information, including experimental settings, software-environment information and Git revision details.

The evaluated results extend the original optimization records with the following quantities:

- Number of open facilities.
- Estimated realized cost.
- Optimism gap.
- Absolute excess cost over the reference configuration.
- Relative excess cost over the reference configuration.

Reference and benchmark configurations are stored separately so that the original optimization records do not need to be modified when evaluating their economic performance.

The evaluation summaries also record the final evaluation settings and numerical checks of the recourse evaluation procedure.

The consolidated and exploratory outputs are maintained in separate files.

| File | Contents |
|---|---|
| `cross_city_full.csv` | Consolidated metrics for all 11 experimental settings |
| `cross_city_common.csv` | Consolidated metrics for scenario counts common to all three cities |
| `cross_city_paired.csv` | Consolidated paired cost comparisons |
| `cross_city_checks.json` | Cross-city consistency and validation information |
| `cross_city_fig.png` | Cross-city comparison figure |
| `exploratory_share_contrasts.csv` | Adjacent reference-selection comparisons |
| `exploratory_share_trends.csv` | Reference-selection trend-test results |
| `exploratory_share_checks.json` | Exploratory analysis validation information |
| `exploratory_gap_n100_vs_n200.txt` | Exploratory optimism-gap comparison for city 2024 |

This separation provides a traceable connection between the original optimization outputs and the statistics presented in the report.

### 13.7 Preparing a reproduction environment

A separate repository checkout is recommended when reproducing the computational results.

The repository can be obtained using:

```powershell
git clone https://github.com/Akeem-Akinyemi/stochastic-facility-location-stability.git

cd stochastic-facility-location-stability
```

A corresponding Python virtual environment can be prepared on Windows using the following commands, provided that Python 3.14.7 is installed:

```powershell
python -m venv .venv

.\.venv\Scripts\Activate.ps1

python -m pip install -r requirements.txt
```

The installed package dependencies can then be checked using:

```powershell
python -m pip check
```

The computational implementation can be tested using:

```powershell
python -m pytest -q
```

The reporting implementation is available in commit `57b8ee73` and subsequent compatible repository revisions.

The historical `baseline-v1` tag preserves the completed baseline investigation before the report-table generator was added.

Consequently, reproducing the report tables requires a repository revision containing the reporting implementation rather than the historical baseline tag alone.

The package versions and command-line interfaces have been checked against the existing computational environment.

Installation and complete reproduction from a newly created virtual environment have not yet been independently verified.

### 13.8 Reproducing the statistical analysis from saved results

The saved optimization and evaluation results allow the statistical analysis to be regenerated without solving all 550 optimization problems again.

This is the recommended starting point for examining the reported findings.

The following commands should be executed from the repository root in a separate reproduction checkout.

#### 13.8.1 City-specific statistical summaries

The statistical summaries for city 2024 can be regenerated using:

```powershell
python -m src.analyze --evaluated results/main_2024_evaluated.csv --plans results/plans_2024.json --prefix results/main_2024
```

The corresponding commands for cities 2025 and 2026 are:

```powershell
python -m src.analyze --evaluated results/main_2025_evaluated.csv --plans results/plans_2025.json --prefix results/main_2025

python -m src.analyze --evaluated results/main_2026_evaluated.csv --plans results/plans_2026.json --prefix results/main_2026
```

These procedures calculate the principal structural and economic stability measures, including reference-selection frequency, configuration diversity, Hamming distance, promised and realized costs, optimism gaps and relative excess costs.

Only optimization runs with solver status 0 are included in the statistical analysis.

The procedures also generate the corresponding statistical intervals, individual facility-selection frequencies and graphical summaries.

The bootstrap intervals resample training repetitions within each scenario count and condition on the fixed final evaluation sample.

#### 13.8.2 Cross-city consolidation

The cross-city analysis can be regenerated using:

```powershell
python -m src.cross_city
```

This command consolidates the saved city-specific metrics and paired comparisons, checks their consistency with the experimental design and generates the cross-city summaries.

The principal graphical output is available in:

[Cross-city comparison figure](../results/cross_city_fig.png).

#### 13.8.3 Exploratory reference-selection analysis

The exploratory reference-selection analysis can be regenerated using:

```powershell
python -m src.exploratory_share_analysis
```

This produces the adjacent reference-selection comparisons, Cochran–Armitage trend-test results and associated validation information.

#### 13.8.4 Exploratory optimism-gap comparison

The exploratory comparison of the optimism gaps at $N=100$ and $N=200$ in city 2024 can be regenerated using:

```powershell
python -m src.exploratory_gap
```

To save the resulting output in Windows PowerShell:

```powershell
python -m src.exploratory_gap |
    Out-File -FilePath results/exploratory_gap_n100_vs_n200.txt -Encoding utf8
```

The procedure uses independent-group bootstrap resampling to estimate the uncertainty associated with the difference between the two empirical mean optimism gaps.

#### 13.8.5 Generation of report tables

The numerical tables supporting the report can be regenerated using:

```powershell
python -m src.report_tables
```

The generated tables are written to [report_tables.md](report_tables.md).

The reporting implementation checks that the saved results agree with the expected experimental design, including the three city instances, 11 city-size combinations and 550 optimization runs.

It also performs consistency checks between the reference configurations, cost summaries, paired comparisons and exploratory statistical results.

These checks reduce the possibility of transcription errors when preparing the report.

However, regeneration of the reporting tables is not equivalent to independently repeating the optimization experiments or recomputing every statistic from the original demand scenarios.

### 13.9 Reproducing the original optimization experiments

Full computational reproduction requires regenerating the synthetic city instances, reconstructing the training demand scenarios and solving the corresponding stochastic facility location problems.

The experimental design consists of the following settings.

| City seed | Scenario counts | Repetitions per count | Total runs |
|---|---|---:|---:|
| 2024 | 10, 20, 50, 100, 200 | 50 | 250 |
| 2025 | 10, 50, 100 | 50 | 150 |
| 2026 | 10, 50, 100 | 50 | 150 |
| **Total** | | | **550** |

The experiment runner supports resuming incomplete experiments.

Consequently, running the original experiment commands against existing result files may cause completed repetitions to be skipped rather than solved again.

In addition, modifying tracked result files may interfere with subsequent commands that require a clean Git state.

For an independent repetition of the experiments, fresh output paths should therefore be used outside the tracked repository files.

The following commands illustrate this procedure in Windows PowerShell.

From the root of a clean reproduction checkout, create a separate output directory:

```powershell
$repro = Join-Path (Split-Path -Parent (Get-Location).Path) "facility-location-reproduction"

if (Test-Path $repro) {
    throw "Reproduction directory already exists. Use a fresh directory."
}

New-Item -ItemType Directory -Path $repro
```

This creates an output directory outside the repository so that the original committed experimental records remain unchanged.

#### 13.9.1 Main experimental city

The optimization experiments for city 2024 can be reproduced using:

```powershell
python -m src.experiment --city 2024 --sizes 10 20 50 100 200 --reps 50 --workers 4 --time-limit 900 --out "$repro/main_2024.csv" --require-clean
```

This specifies five scenario counts, 50 repetitions per count and four parallel worker processes.

The resulting experiment contains 250 optimization runs.

#### 13.9.2 Additional experimental cities

The corresponding experiments for city 2025 can be reproduced using:

```powershell
python -m src.experiment --city 2025 --sizes 10 50 100 --reps 50 --workers 4 --time-limit 900 --out "$repro/main_2025.csv" --require-clean
```

The experiments for city 2026 can be reproduced using:

```powershell
python -m src.experiment --city 2026 --sizes 10 50 100 --reps 50 --workers 4 --time-limit 900 --out "$repro/main_2026.csv" --require-clean
```

Each of these experiments contains 150 optimization runs.

The `--require-clean` option checks whether tracked repository files differ from the last commit.

Its purpose is to reduce the possibility of generating experimental results using undocumented modifications to the computational implementation.

The experiment runner also supports a `--retry` option for repeating requested runs that did not finish with solver status 0.

All original baseline runs completed successfully, so failed-run retries were not required to obtain the reported set of 550 successful optimization results.

### 13.10 Reconstructing reference and benchmark configurations

The reference and benchmark configurations are generated separately from the training experiments.

The reference-construction procedure uses the following settings.

| Parameter | Value |
|---|---:|
| Reference random-number seed | 303 |
| Screening sample size | 100 |
| Number of retained finalists | 50 |
| Full reference sample size | 5,000 |

The corresponding commands are:

```powershell
python -m src.prepare_city --city 2024 --n-reference 5000 --n-screen 100 --top 50 --out "$repro/plans_2024.json"

python -m src.prepare_city --city 2025 --n-reference 5000 --n-screen 100 --top 50 --out "$repro/plans_2025.json"

python -m src.prepare_city --city 2026 --n-reference 5000 --n-screen 100 --top 50 --out "$repro/plans_2026.json"
```

The procedure constructs the reference configuration, deterministic mean-demand configuration and greedy configuration for each city.

The resulting JSON files preserve the selected configurations and associated reference-construction diagnostics.

The reference-construction procedure does not access the final evaluation sample.

The resulting reference configurations remain approximations obtained through the screening and refinement procedure described in Section 6.

### 13.11 Reproducing out-of-sample evaluation

After the optimization results and reference configurations have been generated, the selected facility configurations can be evaluated on the independent final scenario set.

The development evaluation set contains 1,000 scenarios generated using seed 101.

The final evaluation set contains 10,000 scenarios generated using seed 202.

The development set is used by default. The `--final` option must be specified to reproduce the evaluation procedure used for the reported results.

The final evaluation commands are:

```powershell
python -m src.evaluate_runs --city 2024 --runs "$repro/main_2024.csv" --plans "$repro/plans_2024.json" --out "$repro/main_2024_evaluated.csv" --summary "$repro/main_2024_summary.json" --final

python -m src.evaluate_runs --city 2025 --runs "$repro/main_2025.csv" --plans "$repro/plans_2025.json" --out "$repro/main_2025_evaluated.csv" --summary "$repro/main_2025_summary.json" --final

python -m src.evaluate_runs --city 2026 --runs "$repro/main_2026.csv" --plans "$repro/plans_2026.json" --out "$repro/main_2026_evaluated.csv" --summary "$repro/main_2026_summary.json" --final
```

The evaluation procedure calculates the realized costs of the selected configurations using the common final evaluation scenarios.

The resulting evaluated records also contain the optimism gap, absolute excess cost and relative excess cost.

Before completing the evaluation, five facility configurations are re-evaluated using the original second-stage recourse linear programming formulation on the first 1,000 evaluation scenarios.

This provides an independent numerical check of the recourse evaluation procedure.

Final evaluation requires a clean Git state.

Using output paths outside the tracked repository files avoids modifying the original experimental records during the independent reproduction.

### 13.12 Reproducing statistical summaries from independently generated results

The independently generated evaluated records can be analyzed using the same city-specific statistical procedures applied to the original experimental results.

The corresponding commands are:

```powershell
python -m src.analyze --evaluated "$repro/main_2024_evaluated.csv" --plans "$repro/plans_2024.json" --prefix "$repro/main_2024"

python -m src.analyze --evaluated "$repro/main_2025_evaluated.csv" --plans "$repro/plans_2025.json" --prefix "$repro/main_2025"

python -m src.analyze --evaluated "$repro/main_2026_evaluated.csv" --plans "$repro/plans_2026.json" --prefix "$repro/main_2026"
```

The bootstrap procedures use 10,000 resamples and explicitly specified random-number seeds.

The resulting statistical summaries and figures can be compared with the corresponding committed baseline outputs.

This comparison should consider both agreement of individual numerical results and agreement of the principal empirical findings.

Differences should be investigated in relation to the computational environment, generated demand samples, solver behavior and selected facility configurations.

The cross-city and report-generation commands in Section 13.8 operate on the saved repository results. They should not be assumed to incorporate independently reproduced files automatically.

To consolidate independently reproduced results, the relevant input files must be made available to those analysis modules in the expected directory structure within a separate working copy.

### 13.13 Reproducing paired cost comparisons

The paired comparisons are generated using the original optimization records, reference configurations and common final evaluation scenarios.

For the independently reproduced experiments, the corresponding commands are:

```powershell
python -m src.paired_comparisons --city 2024 --runs "$repro/main_2024.csv" --plans "$repro/plans_2024.json" --out "$repro/main_2024_paired.csv" --final

python -m src.paired_comparisons --city 2025 --runs "$repro/main_2025.csv" --plans "$repro/plans_2025.json" --out "$repro/main_2025_paired.csv" --final

python -m src.paired_comparisons --city 2026 --runs "$repro/main_2026.csv" --plans "$repro/plans_2026.json" --out "$repro/main_2026_paired.csv" --final
```

For each city, the procedure compares the reference configuration with:

- The most frequently selected non-reference configuration.
- The deterministic mean-demand configuration.
- The greedy configuration.

The implementation accounts for both deterministic facility-opening costs and scenario-dependent recourse costs.

For a reference configuration $\boldsymbol{y}^{\mathrm{ref}}$ and an alternative configuration $\boldsymbol{y}^{\mathrm{alt}}$, the total scenario cost difference is


```math
d_s
=
C_s(\boldsymbol{y}^{\mathrm{alt}})
-
C_s(\boldsymbol{y}^{\mathrm{ref}}),
```


where


```math
C_s(\boldsymbol{y})
=
\sum_{i\in I}f_i y_i
+
Q(\boldsymbol{y},\boldsymbol{D}^{(s)}).
```


The estimated expected cost difference is


```math
\overline{d}
=
\frac{1}{M}
\sum_{s=1}^{M}d_s.
```


The paired standard error is


```math
\mathrm{SE}(\overline{d})
=
\frac{s_d}{\sqrt{M}},
```


where $s_d$ is the sample standard deviation of the scenario-wise cost differences.

The normal-approximation 95% confidence interval is


```math
\overline{d}
\pm
1.96\mathrm{SE}(\overline{d}).
```


Using common evaluation scenarios allows the uncertainty of the cost difference to be estimated directly from the paired observations.

As with the final evaluation procedure, the final paired comparison requires a clean tracked Git state.

### 13.14 Automated testing and mathematical verification

The computational implementation is supported by an automated test suite maintained in the `tests/` directory.

The complete test suite can be executed from the repository root using:

```powershell
python -m pytest -q
```

At the reporting checkpoint associated with commit `57b8ee73`, the recorded test result was:

```text
163 passed
```

The tests cover the mathematical implementation, experimental procedures, statistical calculations and reporting framework.

| Component | Verification objective |
|---|---|
| Synthetic city generation | Validity and reproducibility of generated instance parameters |
| Demand generation | Consistency of distributional parameters and sampling procedures |
| Mathematical model | Correctness of objective coefficients, constraints and solution structure |
| Small-instance verification | Agreement with independently enumerated solutions |
| Recourse evaluation | Agreement between alternative evaluation procedures |
| Experiment runner | Management of repeated runs, resumption and result records |
| Statistical analysis | Correctness of implemented statistical calculations |
| Cross-city consolidation | Consistency of city-specific experimental summaries |
| Exploratory analysis | Correctness of reference-selection comparisons and trend calculations |
| Reporting implementation | Validation and consistent presentation of saved numerical results |

The automated tests are complemented by mathematical and numerical verification procedures.

These include:

- A small facility location example with explicitly calculated configuration costs.
- Comparison of mixed-integer optimization results with enumerated facility configurations.
- Numerical comparisons between the recourse evaluation procedure and the original second-stage linear programming formulation.
- Consistency checks between saved optimization records, reference configurations and statistical summaries.

The maximum absolute discrepancies recorded during the city-specific recourse verification procedures are shown below.

| City seed | Configurations checked | Evaluation scenarios per configuration | Maximum absolute discrepancy |
|---|---:|---:|---:|
| 2024 | 5 | 1,000 | $5.46\times10^{-12}$ |
| 2025 | 5 | 1,000 | $7.28\times10^{-12}$ |
| 2026 | 5 | 1,000 | $7.28\times10^{-12}$ |

The observed discrepancies are consistent with very small floating-point numerical differences.

These checks provide evidence that the implementation is consistent with the mathematical formulation for the cases examined.

They do not constitute a formal proof of correctness for every possible input or guarantee identical numerical behavior across all computational environments.

### 13.15 Reproducibility of reported numerical results

The report is supported by ten numerical tables generated directly from the saved experimental summaries.

The tables cover the experimental design, reference configurations, benchmark costs, structural stability, promised and realized costs, optimism gaps, relative excess costs, paired comparisons and exploratory statistical results.

These tables are maintained in [report_tables.md](report_tables.md).

The separation of generated numerical tables from the narrative report serves two purposes.

First, it provides a consistent numerical source for the interpretation of the experimental findings.

Second, it reduces the risk of introducing discrepancies when numerical values are transferred manually between result files and research documentation.

The numerical results presented in the report are rounded where appropriate for readability.

The original machine-readable result files retain greater numerical precision.

Particular care is taken when reporting very small relative cost differences, such as those observed in city 2025, where excessive rounding could conceal the magnitude of the estimated differences between configurations.

The reporting implementation validates the consistency of the saved results.

It does not independently reconstruct every original optimization run or recompute every reported statistic directly from the original demand scenarios.

### 13.16 Reproducibility across computational environments

The use of deterministic random-number seeds, version-controlled source code and recorded solver settings provides a basis for reproducing the computational investigation.

Nevertheless, exact numerical reproducibility across different environments is not guaranteed.

Differences in Python versions, numerical libraries, solver versions, processor architecture and floating-point arithmetic may influence computational behavior.

This is particularly relevant when several facility configurations have very similar objective values.

In such cases, small numerical differences or differences in solver tie-breaking behavior may influence which configuration is returned.

Reproduction should therefore distinguish between the following forms of agreement:

| Reproduction criterion | Interpretation |
|---|---|
| Instance agreement | Reproduction of the synthetic city parameters |
| Scenario agreement | Reproduction of the training and evaluation demand samples |
| Objective agreement | Agreement of numerical objective values within appropriate tolerances |
| Decision agreement | Agreement of selected facility-opening configurations |
| Statistical agreement | Agreement of the reported stability and economic performance measures |
| Computational agreement | Comparison of execution times and resource requirements |

Identical execution times are not expected across different hardware environments.

Similarly, bit-for-bit agreement of every generated output file is not a necessary condition for meaningful scientific reproduction.

However, discrepancies in selected configurations or objective values should not be dismissed solely because the overall statistical findings appear similar.

Such discrepancies should be investigated and documented, particularly when they influence the interpretation of structural decision stability.

The principal requirement is that the mathematical formulation, experimental settings and analysis procedures remain consistent and that observed differences are explained where possible.

### 13.17 Documentation and research transparency

The computational investigation is supported by the following research documents.

| Document | Purpose |
|---|---|
| [Experimental protocol](protocol.md) | Original experimental design and research hypotheses |
| [Deviations log](deviations.md) | Changes, interruptions and methodological additions |
| [Mathematical model notes](model_notes.md) | Mathematical formulation and supporting calculations |
| [Stochastic programming notes](notes_stochastic_programming.md) | Supporting theoretical material |
| [Technical note](note.pdf) | Mathematical and computational documentation |
| [Generated report tables](report_tables.md) | Validated numerical summaries |
| [Repository README](../README.md) | Project overview and usage information |

The source code and associated repository documentation are distributed under the MIT License, as specified in the repository's [LICENSE](../LICENSE) file.

The preservation of the original experimental protocol, computational outputs and subsequent methodological additions provides a transparent record of how the investigation was conducted.

The distinction between the original experimental design and exploratory analyses is maintained throughout the documentation.

This is particularly important when interpreting statistical findings introduced after the main results had been examined.

### 13.18 Summary of reproducibility provisions

The computational investigation incorporates several complementary reproducibility mechanisms:

- A version-controlled experimental protocol established before the main experiments.
- Explicitly specified random-number seeds.
- Separate development, reference and final evaluation scenario sets.
- Recorded experimental configurations and solver termination information.
- Preservation of the original optimization outputs.
- Support for parallel execution and resumption of interrupted experiments.
- Independent out-of-sample evaluation of selected configurations.
- Automated mathematical and computational verification.
- Validated generation of statistical summaries and report tables.
- Documentation of deviations and exploratory methodological additions.
- Preservation of historical repository states through Git tags and commits.
- Publicly available source code and research documentation under the MIT License.

Together, these provisions establish a traceable computational record connecting the mathematical formulation, experimental procedures, numerical results and conclusions presented in this report.

The saved baseline results also provide a consistent comparison point for subsequent investigations into alternative scenario-generation and decision-stabilization methods.

Although the principal command-line interfaces and the existing computational environment have been verified, the complete end-to-end reproduction procedure has not yet been independently executed from a fresh repository checkout.

The reproducibility provisions described here therefore document the available computational framework and its verified components without claiming independent replication of the entire investigation.

---

## 14. Conclusion and future research directions

### 14.1 Conclusion

This investigation examined the effect of scenario sample size on the stability and economic performance of solutions to a two-stage capacitated stochastic facility location problem under spatially correlated demand uncertainty.

The computational study comprised 550 optimization runs across three synthetic city instances, with 50 independently generated training samples for each experimental setting. All optimization runs completed successfully within the specified solver tolerances. The resulting facility configurations were evaluated using independent final samples containing 10,000 demand scenarios per city.

The investigation was motivated by the need to understand not only whether scenario-based optimization produces economically favorable solutions, but also whether those solutions remain consistent when the training scenarios change.

Several conclusions emerge from the computational results.

#### Structural decision stability improves with scenario sample size

Increasing the number of training scenarios generally produces more consistent facility-opening decisions.

Across all three cities, the observed reference-selection proportions increase, while the number of distinct configurations and the mean Hamming distance from the reference configuration decrease or remain unchanged.

However, the rate of improvement differs considerably between instances.

At $N=100$, the reference-selection proportions are 56%, 66% and 98% in cities 2024, 2025 and 2026, respectively.

Even at $N=200$, 20% of the training repetitions in city 2024 select a configuration other than the reference.

These results indicate that increasing the scenario sample size improves structural stability without necessarily eliminating variation in facility-opening decisions over the investigated range.

They also demonstrate that the same scenario sample size can produce substantially different levels of structural stability in different facility location instances.

#### Economic stability can emerge before structural stability

The distinction between structural decision stability and economic stability is the central finding of this investigation.

Although different training samples can produce different facility configurations, the resulting configurations need not differ substantially in their estimated expected total costs.

City 2025 provides a particularly clear example. At $N=100$, 17 of the 50 repetitions select a configuration other than the reference. Nevertheless, the estimated expected cost difference between the two selected configurations is approximately 0.0043% of the reference cost.

The paired cost comparison does not establish formal equivalence, but the magnitude of the estimated difference indicates that substantial variation in facility-opening decisions can coexist with very small economic differences.

The mean relative excess cost decreases across the investigated scenario counts in all three cities.

At the largest investigated scenario count for each city, the mean relative excess costs are approximately:

| City seed | Largest investigated scenario count | Mean relative excess cost |
|---:|---:|---:|
| 2024 | 200 | 0.159% |
| 2025 | 100 | 0.0015% |
| 2026 | 100 | 0.036% |

These findings demonstrate the importance of evaluating the economic consequences of structural instability rather than treating every change in facility configuration as equally undesirable.

#### Small scenario samples produce optimistic objective estimates

The optimal objective value obtained from a sampled optimization problem is not necessarily a reliable estimate of the expected total cost of its selected configuration.

At $N=10$, the observed mean optimism gaps represent approximately 5.00%, 3.61% and 4.84% of the corresponding reference costs in cities 2024, 2025 and 2026.

The bootstrap confidence intervals for these mean gaps exclude zero in all three cities.

The observed mean gaps generally become smaller as the number of training scenarios increases, although the reductions are not strictly monotonic.

The variability of the optimal training objective also decreases with scenario sample size. Its observed standard deviation is broadly consistent with inverse square-root scaling over the investigated settings.

These findings emphasize the importance of independent out-of-sample evaluation.

A favorable objective value obtained during optimization may partly reflect favorable sampled demand realizations rather than superior expected performance of the selected facility configuration.

Consequently, the quality of a scenario-based solution should not be assessed solely through its optimal training objective.

#### Favorable typical performance does not eliminate unfavorable outcomes

The median relative excess cost remains below the pre-specified threshold of 2% at every investigated experimental setting.

However, relatively small scenario samples occasionally produce configurations with substantially higher estimated expected costs.

At $N=10$, the maximum observed relative excess costs range from approximately 6.97% to 9.34% across the three cities.

This distinction between typical and unfavorable outcomes is particularly relevant when facility-opening decisions involve substantial investment or are difficult to reverse.

The mean and median relative excess costs alone are therefore insufficient to characterize the reliability of a scenario-generation procedure.

Upper quantiles, observed unfavorable outcomes and the economic consequences of alternative facility configurations provide additional information about the risks associated with finite scenario samples.

#### Explicit representation of demand uncertainty provides economic benefits

The reference configurations obtained through scenario-based stochastic optimization have lower estimated expected total costs than both the mean-demand and greedy benchmark configurations in all three cities.

The mean-demand configurations have estimated costs between 6.32% and 10.43% above their corresponding reference costs.

The greedy configurations have estimated costs between 13.74% and 23.30% above their corresponding reference costs.

Furthermore, the average estimated realized cost of the scenario-based configurations is lower than the estimated cost of either benchmark at every investigated scenario count.

These results provide evidence of the economic benefits of explicitly representing demand uncertainty in the investigated facility location problems.

They do not imply that every individual scenario-based configuration outperforms the benchmarks, nor do they establish the exact value of the stochastic solution.

Nevertheless, they demonstrate that meaningful average economic improvements can be obtained even before strong structural decision stability is achieved.

### 14.2 Overall contribution of the investigation

The contribution of this investigation is a systematic computational examination of how finite scenario samples influence several distinct properties of stochastic facility location solutions.

Rather than assessing scenario-based solutions exclusively through their optimal training objective values, the investigation combines:

- Structural measures of facility-selection stability.
- Independent estimates of expected total cost.
- Analysis of the discrepancy between promised and realized costs.
- Distributional measures of relative excess cost.
- Paired comparisons of competing facility configurations.
- Comparisons with deterministic and heuristic benchmarks.

The combined analysis provides a more informative assessment of solution reliability than any individual measure considered in isolation.

In particular, the results show why reproducing a particular facility configuration is not always equivalent to obtaining a better economic solution.

They also show why favorable average economic performance does not necessarily imply that a scenario-generation procedure consistently produces reliable decisions.

The computational framework developed for the investigation provides a reproducible basis for examining these relationships. It includes a mathematical optimization model, controlled demand-generation procedures, automated verification, repeated optimization experiments, independent evaluation and validated statistical reporting.

The completed baseline investigation is preserved under the Git tag `baseline-v1`, with subsequent reporting additions maintained separately in the repository history.

The findings remain conditional on the three synthetic instances, the specified demand model and the investigated scenario sample sizes. The reference configurations are not certified global optima, and the exploratory statistical analyses do not constitute independent confirmatory evidence.

The contribution is therefore empirical and methodological rather than a claim of a new general convergence theorem or a universally optimal scenario-generation procedure.

### 14.3 Future research directions

The baseline investigation establishes the comparison framework for examining alternative scenario-generation and decision-stabilization methods.

The remaining research will investigate whether improvements in structural stability, economic performance and objective-value reliability can be achieved without relying solely on increasing the number of training scenarios.

#### 14.3.1 Review of relevant literature

The next research activity will be a focused review of the literature on scenario-based stochastic programming and solution stability.

The review will examine the theoretical and computational foundations of:

- Sample average approximation and statistical convergence.
- Scenario generation and scenario reduction.
- Stability of stochastic programming solutions.
- Sampling-induced bias and statistical optimality-gap estimation.
- Resampling and consensus-based decision procedures.
- Regularization in stochastic optimization.
- Risk-averse stochastic programming.

Particular attention will be given to the distinction between stability of optimal objective values and stability of optimal decisions.

The purpose of the review is to establish how the findings of the baseline investigation relate to existing research, identify suitable methods for further investigation and determine whether the proposed extensions address a meaningful research gap.

Claims of methodological novelty will depend on the outcome of this review.

#### 14.3.2 Comparison of scenario-generation methods

The baseline uses direct random sampling from a known spatially correlated lognormal demand distribution.

Subsequent investigations will examine whether alternative scenario-generation procedures can produce more reliable facility configurations at comparable scenario counts or computational budgets.

Candidate methods include:

- Independent sampling across demand zones.
- Sampling that preserves spatial demand dependence.
- Resampling from finite historical or synthetically generated demand observations.
- Clustering-based scenario reduction.

The comparison between independent and spatially correlated demand generation will examine the consequences of representing or omitting spatial dependence in the training scenarios.

When the evaluation distribution remains spatially correlated, independent sampling across demand zones represents a change in the assumed training distribution rather than merely a different sampling procedure.

This distinction will be maintained when designing and interpreting the experiments.

Resampling-based procedures will introduce a finite observed-data setting in which the training scenarios are constructed from an available demand sample rather than generated directly from a fully known distribution.

Clustering-based scenario reduction will investigate whether a larger initial scenario set can be represented by a smaller set of appropriately weighted scenarios while preserving information relevant to the facility location decisions.

For each method, the comparison will consider structural stability, expected-cost performance, optimism gaps, unfavorable economic outcomes and computational requirements.

The objective is to determine whether improved representation of uncertain demand translates into improved optimization decisions.

#### 14.3.3 Consensus-based decision stabilization

The variation in facility-opening decisions observed across independently generated training samples motivates the investigation of consensus-based stabilization methods.

Repeated scenario-based optimization problems provide information about the frequency with which particular facilities are selected.

For facility $i$, an empirical selection frequency can be expressed as


```math
\widehat{q}_i
=
\frac{1}{R}
\sum_{r=1}^{R}
\widehat{y}_{i,r},
```


where $R$ denotes the number of independently generated training repetitions and $\widehat{y}_{i,r}$ is the facility-opening decision obtained in repetition $r$.

These frequencies describe the consistency of individual facility selections across training samples.

However, selecting facilities solely according to their individual frequencies may ignore interactions between facilities, geographical coverage, opening costs and capacity requirements.

A consensus-based method must therefore account for the economic and operational consequences of the resulting configuration rather than rely exclusively on individual selection frequencies.

The investigation will examine whether information obtained from repeated sampled optimization problems can be used to construct configurations with improved structural reliability and favorable expected-cost performance.

The computational cost of obtaining the repeated solutions will be included in the comparison.

#### 14.3.4 Regularization-based stabilization

Regularization provides another possible approach to reducing sensitivity to changes in the training scenarios.

A general regularized formulation may be expressed as


```math
\min_{\boldsymbol{y}\in\mathcal{Y}}
\left\{
\widehat{F}_N(\boldsymbol{y})
+
\lambda R(\boldsymbol{y})
\right\},
```


where $R(\boldsymbol{y})$ is a regularization function and $\lambda\geq 0$ controls the strength of the regularization.

The choice of regularization function will depend on the particular form of instability being addressed.

For example, a regularization function could penalize deviations from a configuration obtained through a separate reference or consensus procedure.

However, increasing the regularization strength may improve structural consistency at the expense of expected-cost performance.

The investigation will therefore examine the relationship between the reduction in structural variability and any resulting economic loss.

Any configuration used to construct the regularization term, together with the regularization parameter, must be determined without using the final evaluation scenarios.

The effectiveness of regularization will be assessed against the unregularized SAA formulation rather than assumed in advance.

#### 14.3.5 Risk-averse stochastic optimization

The current facility location formulation minimizes expected total cost.

An extension involving Conditional Value-at-Risk (CVaR) will allow the optimization objective to place additional emphasis on unfavorable operating-cost outcomes.

One possible formulation is


```math
\min_{\boldsymbol{y}\in\mathcal{Y}}
\left\{
\sum_{i\in I}f_i y_i
+
(1-\lambda)
\mathbb{E}
\left[
Q(\boldsymbol{y},\boldsymbol{D})
\right]
+
\lambda
\mathrm{CVaR}_{\alpha}
\left[
Q(\boldsymbol{y},\boldsymbol{D})
\right]
\right\},
```


where:

- $\lambda\in[0,1]$ controls the relative importance of expected recourse cost and tail risk.
- $\alpha\in(0,1)$ specifies the CVaR confidence level.
- $Q(\boldsymbol{y},\boldsymbol{D})$ denotes the scenario-dependent recourse cost.

When $\lambda=0$, the formulation reduces to the risk-neutral expected-cost objective used in the baseline investigation.

Positive values of $\lambda$ introduce additional emphasis on unfavorable recourse-cost outcomes.

The proposed extension will investigate how risk aversion influences:

- Expected total cost.
- Upper-tail operating costs.
- Facility-opening decisions.
- Structural stability across training samples.
- Sensitivity to scenario sample size.
- Computational requirements.

An important distinction will be maintained between reducing operational demand risk and reducing sampling-induced decision instability.

A risk-averse objective may improve performance under unfavorable demand realizations without necessarily producing more consistent facility-opening decisions across training samples.

Whether these two forms of reliability improve together remains an open research question.

#### 14.3.6 Extension of the experimental design

The present findings are based on three synthetic instances generated under a common set of assumptions.

Further investigations should examine whether the observed relationships remain consistent when the characteristics of the facility location problem change.

Potential extensions include varying:

- The number of candidate facilities and demand zones.
- The coefficient of variation of demand.
- The spatial correlation length.
- Facility capacity relative to aggregate demand.
- The unmet-demand penalty.
- The geographical distribution of facilities and demand zones.

Additional training repetitions may also be necessary to estimate relatively small differences between competing methods and improve the precision of upper-tail performance measures.

Larger instances will require alternative reference-solution procedures because exhaustive screening of facility configurations grows exponentially with the number of candidate facilities.

These extensions will be selected according to their relevance to the research questions and the available computational resources.

### 14.4 Experimental principles for subsequent investigations

Before conducting further comparative experiments, a separate written experimental protocol will be established and preserved through version control.

The protocol will specify the methods being compared, the experimental settings, the parameter-selection procedures, the performance measures and the statistical analysis plan.

The following principles will be maintained:

- Final evaluation scenarios must remain separate from method development and parameter selection.
- Competing configurations must be evaluated using common demand scenarios wherever appropriate.
- Comparisons must account for the total computational effort required by each method.
- Structural stability and economic performance must be evaluated separately.
- Risk-averse methods must be assessed using both expected-cost and risk-related performance measures.
- Methodological changes and deviations must be documented.
- Exploratory findings must be distinguished from analyses specified before the experiments.

Where the previously examined baseline results are used to develop or select new methods, newly generated evaluation scenarios should be reserved for the final comparative assessment.

This separation will reduce the risk of adapting the proposed methods to characteristics of an evaluation sample that has already been examined.

The original baseline results will remain unchanged and will continue to serve as a documented point of comparison.

### 14.5 Final remarks

The baseline investigation shows that the reliability of scenario-based stochastic facility location solutions depends on more than the number of scenarios used in the optimization problem.

Larger scenario samples generally improve decision consistency and estimated economic performance. However, the relationship between these properties is influenced by the characteristics of the facility location instance and the economic differences between competing configurations.

A method that produces highly consistent facility-opening decisions is not necessarily economically superior to a method that produces several configurations with similar expected costs.

Likewise, a method that performs favorably on average may still produce undesirable outcomes for particular training samples.

The remaining research will therefore examine whether alternative scenario-generation and stabilization methods can improve decision reliability while maintaining favorable economic performance and reasonable computational requirements.

The objective is not simply to obtain more consistent facility configurations, but to understand when such consistency is economically valuable, how it can be achieved and what computational or economic trade-offs it introduces.
