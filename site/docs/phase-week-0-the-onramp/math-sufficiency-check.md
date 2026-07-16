---
sidebar_position: 5
---

# Math Sufficiency Check

**Difficulty:** ★★☆☆☆
**Time:** 3-5 days

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- You won't prove theorems; you WILL read math symbols in ML papers and security proofs without freezing
- Linear algebra: vector (1D array), matrix (2D), dot product (sum of element-wise products), matrix multiplication (rows × columns); used in every neural network
- Geometric intuition: vectors as arrows in space, matrices as transformations of space, eigenvectors as directions a transformation preserves
- Norms: L1 (sum of |x|), L2 (sqrt of sum of x²), L∞ (max of |x|); used in regularization and adversarial examples
- Probability: distribution (function over possible outcomes), expectation (mean), variance, conditional probability P(A|B), Bayes' rule P(A|B) = P(B|A)P(A)/P(B)
- Key distributions: uniform, normal/Gaussian, Bernoulli, categorical/multinomial; these appear everywhere in ML
- Calculus: derivative (rate of change), partial derivative (rate of change with respect to one variable), gradient (vector of all partials), chain rule (derivative of composed functions)
- The chain rule IS backpropagation; once it clicks, neural network training stops being magic
- Information theory basics: entropy H(X) = -Σ p(x)log p(x) (measure of uncertainty), cross-entropy (loss function in classification), KL divergence
- Read symbols: Σ (sum), Π (product), ∇ (gradient), ∂ (partial derivative), ∈ (in set), ∀ (for all), ∃ (exists), || x || (norm)
- Modular arithmetic for crypto/security: mod, GCD, exponentiation, Fermat's little theorem; needed Week 9 onward
- Linear algebra for ML in particular: matmul cost is O(n³) naive, much better with optimized BLAS; why GPU matters
- Optional but useful: discrete math (logic, sets, graphs) — Phase 1 doesn't strictly need it, but later weeks do
- Tools: use NumPy to TOUCH every concept; computing a dot product by hand is fine but seeing np.dot(a, b) work makes it real
