# Mathematical Models — Week 1 Lecture Notes
**Course:** Mathematical Models
**Instructor:** Prof. Dr. Marlene Müller (Room A126)
**Email:** marlene.mueller@bht-berlin.de
**Institution:** BHT Berlin, Master Data Science, Winter 2026/27
**Moodle:** https://lms.bht-berlin.de/course/view.php?id=38604

---

## Assessment
- **Written exam** at end of semester (see Moodle for dates)
- Up to **6 pts** from online quizzes during semester
- Up to **94 pts** from written exam
- **50 pts needed to pass**, but at least **45 must come from the written exam**

**Allowed in exam:**
- Printed "Formulae, R Reference and Tables" (color marking OK, no extra text/formulas)
- One A4 page (both sides) **hand-written personal notes**
- Scientific calculator (not programmable, no graphics)

**Literature:** Schaum's Outlines — Probability (Lipschutz), Calculus (Ayres), Linear Algebra (Lipschutz)

---

## Course Topics Overview
1. **Introduction & Basic Maths** — logic, sets, combinatorics ← *Week 1*
2. **Elementary Probability** — Laplace, Kolmogorov, Bayes
3. **Random Variables & Vectors** — distributions, expectation, variance
4. **Linear Algebra** — vectors, matrices, eigenvalues, SVD
5. **Calculus** — derivatives, integrals, multidimensional functions

---

## Week 1 Content: Basic Maths & Probability Foundations

### Propositional Calculus
Logical operations on propositions (true/false statements):

| Symbol | Operation | Example |
|---|---|---|
| ¬ | NOT | ¬a |
| ∧ | AND | a ∧ b |
| ∨ | OR | a ∨ b |
| → | implication (if...then) | a → b |
| ↔ | equivalence (XNOR) | a ↔ b |

**Truth table key facts:**
- a ∧ b = 1 only when both are 1
- a ∨ b = 0 only when both are 0
- a → b = 0 only when a=1 and b=0 (true implies false = false)

**De Morgan's Laws:**
- ¬(a ∨ b) ⟺ ¬a ∧ ¬b
- ¬(a ∧ b) ⟺ ¬a ∨ ¬b

---

### Sets
A set is a collection of objects (elements).

**Key operations:**
| Operation | Symbol | Meaning |
|---|---|---|
| Intersection | A ∩ B | elements in both A and B |
| Union | A ∪ B | elements in A or B (or both) |
| Difference | A \ B | elements in A but not B |
| Complement | A^C | elements not in A (= Ω \ A) |

**Subset:** A ⊆ B means every element of A is in B
**Disjoint:** A ∩ B = ∅ (no common elements)

**Algebra of Sets (same structure as propositional calculus):**
- Commutative, Associative, Distributive, Absorption, Complement, Identity, Idempotent laws
- **De Morgan's:** (A ∪ B)^C = A^C ∩ B^C

---

### Quantifiers
- **∀x:** "for all x" — universal quantifier
- **∃x:** "there exists at least one x" — existential quantifier

Example: ∀n ∈ ℕ: n > 0 = "all natural numbers are positive"

---

### Counting Principles
**Inclusion-Exclusion:** |A ∪ B| = |A| + |B| - |A ∩ B|

**Power Set** P(Ω): the set of all subsets of Ω
- If |Ω| = n, then |P(Ω)| = 2^n

**Cartesian Product:** A × B = {(a,b) | a ∈ A, b ∈ B}
- |A × B| = |A| · |B|

---

### Combinatorics

|  | Without repetition | With repetition |
|---|---|---|
| k-permutation (ordered) | P(n,k) = n!/(n-k)! | n^k |
| k-combination (unordered) | C(n,k) = n!/(k!·(n-k)!) | C(n+k-1, k) |

**Factorial:** n! = n · (n-1) · ... · 1, with 0! = 1

**Binomial coefficient:** C(n,k) = n! / (k! · (n-k)!)
- Pascal's triangle: C(n,k) + C(n,k-1) = C(n+1,k)

**Binomial theorem:** (a+b)^n = Σ C(n,k) · a^k · b^(n-k)

---

### Probability — Foundations

**Random experiment:** repeatable, at least 2 possible outcomes
**Sample space Ω:** set of all elementary outcomes
**Event:** any subset of Ω

**Classical (Laplace) Definition:**
P(A) = |A| / |Ω| — assumes all outcomes equally likely

**Kolmogorov Axioms:**
1. P(A) ≥ 0 for any event A
2. P(Ω) = 1
3. P(A ∪ B) = P(A) + P(B) for disjoint A, B

**Derived properties:**
- P(A^C) = 1 - P(A)
- P(∅) = 0
- A ⊆ B ⟹ P(A) ≤ P(B)
- P(A ∪ B) = P(A) + P(B) - P(A ∩ B) ← inclusion-exclusion

---

### Conditional Probability & Independence

**Conditional probability:** P(B|A) = P(A ∩ B) / P(A), if P(A) > 0

**Independence:** A and B are independent iff P(A ∩ B) = P(A) · P(B)
- Equivalently: P(B|A) = P(B)

**2×2 Table:**
```
        B       B^C
A    P(A∩B)  P(A∩B^C)  | P(A)
A^C  P(A^C∩B) P(A^C∩B^C) | P(A^C)
     P(B)    P(B^C)      1
```

**Law of Total Probability:** P(B) = Σ P(B|Ai) · P(Ai)
(where A1,...,An partition Ω)

**Bayes' Theorem:** P(Ak|B) = P(B|Ak) · P(Ak) / Σ P(B|Ai) · P(Ai)

---

## Week 1 Exercises (Sheet 1)

**Exercise 1** — Set operations on A={1,4,5}, B={1,2,3,4,5,7,8,9,10}, Ω={1,...,10}
Compute: A∪B, A∩B, A\B, B\A, (A∩B)^C, A^C\B, (B∩A^C)^C∪A + Venn diagrams

**Exercise 2** — Check set relations (=, ⊆, ⊂) for integer sets defined by conditions

**Exercise 3** — Check set relations for sets defined over ℝ and ℕ

**Exercise 4** — Real intervals: A=(-∞,2), B=[-4,5], C=(0,∞) — compute unions, intersections, complements

**Exercise 5** — Cartesian product of A and B^C from Exercise 1

**Exercise 6** — Power sets and Cartesian products for A={u,v,w}, B={u,v,w,x}

**Exercise 7** — Survey problem: 85 use R, 68 use Python, 49 use both out of 100. Is this possible?
(Use inclusion-exclusion: 85 + 68 - 49 = 104 > 100 → **Not possible**)
