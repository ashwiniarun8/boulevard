# THE ART OF CHANCE
## Applied Mathematics — Probability Simulations and the Law of Large Numbers

### Objective

Build a rigorous, interactive computational exploration of probability through simulations, theoretical mathematics and visual interpretation.

Use Python, NumPy, Matplotlib and random.

### Mathematical Foundations

Study and explain:
- Sample spaces and events.
- Probability axioms.
- Conditional probability.
- Independence.
- Random variables.
- Expected value and variance.
- Bernoulli and binomial distributions.
- Empirical probability.
- Law of Large Numbers.
- Monte Carlo methods.
- Sampling variability and convergence.

### Simulation 1 — Coin Flips and Dice

- Simulate repeated coin flips and/or dice rolls.
- Calculate empirical probabilities.
- Compare empirical results with theoretical probabilities.
- Plot convergence as the number of trials increases.
- Explain why convergence is not necessarily monotonic.

### Simulation 2 — Birthday Problem

- Study group sizes from 1 to 80.
- Estimate the probability of at least two people sharing a birthday.
- Compare simulation results with the theoretical formula:

P(shared birthday) = 1 - product((365-k)/365)

for k = 0 to n-1, assuming independent uniformly distributed birthdays and ignoring leap years.

- Identify the approximate 50% threshold.
- Plot simulated and theoretical probabilities.

### Simulation 3 — Monte Carlo Estimation of Pi

- Generate random points in the unit square.
- Determine which points lie inside the quarter circle.
- Estimate pi using:

pi estimate = 4 * (points inside circle / total points)

- Investigate accuracy as sample size increases.
- Plot estimation error against sample size.
- Explain the geometric reasoning and sampling variability.

### Simulation 4 — Monty Hall Problem

- Simulate the three-door game.
- Compare always switching against always staying.
- Implement the host's informed door-opening rule correctly.
- Estimate win rates over many trials.
- Compare against theoretical probabilities:

Stay: 1/3
Switch: 2/3

- Explain conditional probability and why switching works.

### Visualisation Requirements

Every simulation must have at least one labelled plot.

Include:
- Descriptive titles.
- Labelled axes.
- Legends where appropriate.
- Clear theoretical reference lines.
- Readable annotations.
- Consistent visual styling.

### Interpretation

For every experiment explain:
1. What mathematical question is being investigated?
2. What is the theoretical prediction?
3. What does the simulation show?
4. Why might the observed result differ?
5. What happens as the number of trials increases?
6. What are the limitations?

### Engineering Standards

- Use reproducible random seeds.
- Separate simulation logic from plotting logic.
- Use functions and modular code.
- Include tests for important calculations.
- Validate theoretical values.
- Avoid unnecessary dependencies.

### Stretch Goals

Explore Gambler's Ruin, confidence intervals for simulated probabilities and convergence diagnostics.

### Final Deliverables

- Source code.
- Jupyter notebook or notebooks.
- Labelled plots.
- Mathematical explanations.
- Results and interpretation.
- README with execution instructions.
