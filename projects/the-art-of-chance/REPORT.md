# The Art of Chance
**VITMAS · Applied Mathematics · ASHWINI ARUNKUMAR**

## Abstract

How much precision does another thousand trials buy? Four experiments express a probability as an average of zeros and ones. A fair coin produced a head proportion of 0.50225 after 100,000 flips. Across repeated experiments, increasing the sample size from 100 to 10,000 reduced typical error roughly tenfold. The same reasoning connects birthday collisions, area estimation and informed decision making.

## Model and design

A probability space assigns nonnegative probabilities to events in a sample space, with total mass one and additive probabilities for disjoint events. For an event A define X = 1 if A occurs and 0 otherwise. This Bernoulli variable has expectation p = P(A). Since X² = X, its variance is p − p². For n independent trials with common p the sum is binomial and the proportion is its value divided by n.

**Var(proportion) = p(1 − p)/n.** Independence removes cross-covariances. Chebyshev's inequality bounds the probability of an error of at least ε by p(1 − p)/(nε²). For any fixed ε > 0 this tends to zero, giving the weak Law of Large Numbers. A plotted path illustrates this theorem but cannot prove it.

Seed 3112 initialises separate NumPy streams for the coin, birthdays, coordinates and repeated precision study. Python's random.Random drives the door game. Values below describe the default run.

## 01 · Does the next flip always help?

For a fair coin the sample space is heads and tails with equal weight. Among 100,000 flips, 50,225 were heads. The discrepancy of 0.00225 is about 1.42 theoretical standard errors.

![Running estimate and error for a fair coin](figures/coin.png)

The path sometimes moves away from one half. For example, a head immediately after a balanced pair changes the estimate from 1/2 to 2/3. Zero errors cannot appear on a logarithmic error axis. The dashed error line shows a typical scale, not an upper bound.

### Repeating the experiment

At each budget, 2,000 independent binomial counts reproduce the distribution of the number of heads without storing every flip. Root mean squared error (RMSE) is the square root of the average squared discrepancy from 0.5.

| Flips per experiment | Simulated RMSE | Theoretical standard error |
|---:|---:|---:|
| 100 | 0.050129 | 0.050000 |
| 1,000 | 0.015683 | 0.015811 |
| 10,000 | 0.005161 | 0.005000 |
| 100,000 | 0.001559 | 0.001581 |

Because standard error scales as 1/√n, halving it requires four times the sample size. The empirical RMSE itself has sampling error.

## 02 · How many people make a match likely?

Assume independent birthdays, 365 equally likely days and no leap day. After k different birthdays, the next person avoids those days with probability (365 − k)/365. Multiplying these conditional probabilities and taking the complement gives

**P(match) = 1 − ∏ [(365 − k)/365]**, with k from 0 through n − 1 for 1 ≤ n ≤ 365.

At 365 the no-match probability is still positive, although floating-point subtraction rounds the collision probability to one. From 366 onward a collision is certain by the pigeonhole principle. With 23 people there are 253 possible pairs. These pair events cannot all be treated as independent.

![Changing group size versus repeating fixed groups](figures/birthdays.png)

**Left.** Each of 30,000 independent rows has 80 birthdays. Each prefix represents one group of the indicated size. Adjacent estimates share rows and are correlated. Both curves first exceed 50% at 23 people.

**Right.** Holding size fixed at 23 and accumulating independent groups gives 0.50893 versus 0.50730 theoretically. Only this panel increases the number of trials for a fixed event. Real birthday seasonality and dependence could shift the curve.

## 03 · Estimating π by area

Independent uniform coordinates in the unit square place a point inside the quarter disk when x² + y² ≤ 1. Its area is π/4 and the square has area one. Four times the hit rate therefore estimates π without using π in the hit test.

![Quarter-circle sampling and absolute estimation error](figures/pi.png)

Of 100,000 points, 78,573 were inside. The estimate 3.14292 differs from π by 0.00132735. The diagram shows the first 2,000 points for readability. Scaling a Bernoulli average by four gives standard error √[π(4 − π)/n]. The error dips and rebounds, so one particularly accurate sample size need not remain best.

## 04 · What does the host know?

The prize and initial pick are independent and uniform over three doors. The informed host always reveals an unchosen goat, breaks eligible ties uniformly and always offers a switch. Conditional on an incorrect pick the switch wins with certainty. Conditional on a correct pick it loses. Hence P(switch wins) = 1 × 2/3 + 0 × 1/3.

![Paired strategy win rates](figures/doors.png)

The same 100,000 games yielded 33,360 stay wins and 66,640 switch wins. The rates 0.33360 and 0.66640 approach 1/3 and 2/3. The outcomes within each game are complementary. A host who sometimes reveals a prize or selectively offers switches changes the model.

## Conclusion and limits

Each experiment averages a bounded indicator over independent trials. Increasing n reduces random uncertainty but cannot repair a biased generator, an incorrect host rule or a poor model of birthdays. Seeded pseudorandom replay gives an audit trail. Tests check exact cases and game rules alongside statistical agreement.

## References

- Blitzstein and Hwang, *Introduction to Probability*, 2nd ed., 2019. Counting, conditioning and limit theorems.
- [NumPy random sampling](https://numpy.org/doc/stable/reference/random/) and [Python random](https://docs.python.org/3/library/random.html).
