# Dynamic Programming — Quiz and Solutions

Solutions to the supplied 10-question quiz on overlapping subproblems, optimal substructure, memoization, tabulation, and complexity.

> **Study note:** These are independent study notes prepared from the supplied quiz and topic review. They are not an official freeCodeCamp answer key.

## Questions and explanations

### 1. What two properties make dynamic programming an effective approach?

**Correct answer:** Overlapping subproblems and optimal substructure.

Overlapping subproblems means the same smaller problems recur. Optimal substructure means an optimal overall solution can be built from optimal solutions to subproblems.

### 2. What is the main difference between memoization and tabulation?

**Correct answer:** Memoization is top-down and typically uses recursion with caching; tabulation is bottom-up and uses iteration.

Memoization computes needed subproblems on demand and stores their results. Tabulation fills a table from smaller cases toward the target.

### 3. Why do naive recursive solutions to dynamic-programming problems often have exponential time complexity?

**Correct answer:** They repeatedly recalculate the same subproblems as recursive calls branch.

Without caching, identical subproblems can be solved many times, causing redundant work.

### 4. What does optimal substructure mean?

**Correct answer:** An optimal solution can be constructed from optimal solutions to its subproblems.

This property allows a larger solution to be assembled from solutions to smaller parts.

### 5. What happens in memoization when a function is called with arguments that have already been computed?

**Correct answer:** The cached result is returned without recomputing the subproblem.

The cache stores previous results, allowing repeated calls to reuse them.

### 6. What is a key advantage of tabulation over memoization?

**Correct answer:** It avoids recursion overhead and provides predictable sequential execution.

Tabulation uses iteration to build results from base cases upward, so it does not need recursive function calls.

### 7. How does dynamic programming transform the time complexity of problems that have overlapping subproblems?

**Correct answer:** It can reduce exponential time to polynomial time by storing and reusing subproblem solutions.

The review's climbing-stairs example shows naive recursion repeatedly solving the same smaller cases, while dynamic programming computes and stores each needed result.

### 8. Why are base cases important in a bottom-up dynamic-programming solution?

**Correct answer:** They provide foundational values upon which larger subproblems are built.

Tabulation begins with known base-case values and uses them to calculate the remaining entries.

### 9. What trade-off does dynamic programming typically make to improve time complexity?

**Correct answer:** It uses additional space to store intermediate results.

A cache or DP table consumes memory but avoids repeated computation.

### 10. When is dynamic programming NOT appropriate?

**Correct answer:** When subproblems are independent and do not overlap.

Dynamic programming is most useful when subproblems overlap and optimal substructure is present. If subproblems are independent, caching repeated results offers little benefit.

## Answer summary

| Question | Answer |
|---:|---|
| 1 | Overlapping subproblems and optimal substructure. |
| 2 | Memoization is top-down and typically uses recursion with caching; tabulation is bottom-up and uses iteration. |
| 3 | They repeatedly recalculate the same subproblems as recursive calls branch. |
| 4 | An optimal solution can be constructed from optimal solutions to its subproblems. |
| 5 | The cached result is returned without recomputing the subproblem. |
| 6 | It avoids recursion overhead and provides predictable sequential execution. |
| 7 | It can reduce exponential time to polynomial time by storing and reusing subproblem solutions. |
| 8 | They provide foundational values upon which larger subproblems are built. |
| 9 | It uses additional space to store intermediate results. |
| 10 | When subproblems are independent and do not overlap. |

---

*Prepared for personal learning and revision.*
