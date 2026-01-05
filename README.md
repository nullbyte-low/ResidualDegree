# ResidualDegree: Structural Invariants in Polynomial Collapse

This project provides a computational and theoretical exploration of the **Residual Degree**—a fundamental invariant found at the intersection of continuous calculus and discrete operator theory.

## 1. Theoretical Foundation

When a monomial $x^n$ is subjected to a degree-lowering operator repeatedly, it undergoes a "structural collapse." Regardless of the domain—be it the smooth manifolds of calculus or the discrete grids of finite differences—the process terminates at the same constant: **$n!$**.

### The Dual Operator Symmetry
This project demonstrates the isomorphism between two seemingly disparate operations:

* **Continuous Differentiation ($D$):** $\frac{d^n}{dx^n} x^n = n!$
* **Discrete Forward Difference ($\Delta$):** $\Delta^n k^n = n!$

The "Residual Degree" is the essence of the polynomial that remains after its variable structure is annihilated.

---

## 2. The Numerical Pyramid

Using the forward difference operator $\Delta a_k = a_{k+1} - a_k$, we can construct a **Difference Pyramid**. For a sequence $a_k = k^5$, the collapse looks like this:



Each successive row represents a "loss of information" until only the **factorial backbone** ($n!$) remains.

---

## 3. Why it Matters
The existence of this invariant is the mathematical "glue" behind:
* **Taylor Series Expansion:** Why we divide by $n!$ to normalize derivatives.
* **Newton Form Interpolation:** The basis for estimating values between discrete data points.
* **Numerical Differentiation:** Predicting rates of change from raw data.

---

## 4. Implementation

The core engine, `main.py`, computes these collapses dynamically for any arbitrary degree $n$.

### Features:
- Recursive generation of Difference Pyramids.
- Verification of the Factorial Invariant.
- Visualization of the numerical collapse.

```bash
python main.py