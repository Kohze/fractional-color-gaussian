# Review notes for version 2

This record describes internal adversarial checks, including independent AI review passes. It is not a report of external peer review or certification of priority.

## Tail bounds

- The exponent in the independent-sum inequality must retain the Gaussian factor 1/2. Using the exponential parameter capped at six times the logarithmic cutoff leaves a squared polynomial error. Integration at the moment endpoint then avoids a logarithmic loss.
- The weighted color argument with fixed slack proves an order bound. Lemma 4 separately recovers coefficient one by counting rare events within each independent set. It uses no independence between colors.
- In the third-moment extension the weight cancels the set size for the cubic input. The estimate controls a positive excess over a threshold. It does not bound the full cubic mass of all blocks that cross that threshold by e.

## Fourier and cell arguments

- Equation (12) includes the subtraction of the squared characteristic-function deviations. Its first two derivatives are negligible because the maximal block variance is little-oh of the squared error scale. A limiting variance atom at zero removes all nonzero resonances.
- A counterexample on page 5 shows how first moments escape at p = 3. The proof tracks the truncated cubic budget independently of weak convergence. The finite checks use square values of k so all example parameters are rational.
- The proof of Lemma 10 explicitly assumes a shrinking scale. A grid approximation on cells does not hold as stated without that hypothesis. For the aligned marks in Proposition 11 the mark variance can exceed the error scale. All factors are compared to Gaussians of matching variances before Fourier inversion.

## Extremal construction

- The conditional main-side distributions use split atoms. A random permutation restores identical marginal laws, and lifting the sums restores each entire product distribution. No joint product law across sides is required.
- The outlier pair has the correct expected number of slots. Rational enumeration checks all quantile intervals in 27 finite models and reconstructs the exact original marginal including outliers. The discrete rotation tests separately check both endpoints and difference counts. These tests do not certify the continuous Gaussian kernel.
- The four Gaussian coordinates for the correction are sampled conditional on the desired sum. Their specified Gaussian distributions are unconditional. Sampling independent Gaussian coordinates in their place would destroy the exact grid.
- In Proposition 11 an integer number of spacings defines each mark size throughout the variance adjustment. This avoids presupposing a spacing before the Bernoulli parameter is chosen.

## Unequal sides in version 2

- The aligned construction uses a fixed integer multiple of the spacing. The mark variance tends to a positive constant here. Retuning the background variance uses a different parameter interval from the small-mark construction of Section 8.
- In the two-group construction one approaches the largest positive root from below while keeping the jump size strictly positive. The full moment constraint includes the extra variance factor before scaling down.
- The singleton removes the centered excess count exactly. Convexity controls its moment without independence across sides, using the unconditional binomial tail on each side. The Gaussian correction handles the residual error of the capped counts.
- Rational examples test both contact values, the strict comparisons and the derivative sign. These checks cover selected parameter values only. They are separate from the proof for real p in the paper.

## Limits

The nine Lean declarations check finite inequalities and identities described in Section 10. The formal file does not encode Theorem 1 or Proposition 11. The unresolved leading constant at comparable scales for p at least three, fixed color budgets, higher-dimensional transport and graph-specific attainment lie outside the proved assertions. The literature comparison is targeted and cannot exclude an earlier equivalent result.
