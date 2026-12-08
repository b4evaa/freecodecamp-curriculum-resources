# Recursion — Quiz and Solutions

Solutions to the supplied 10-question quiz on recursive functions, base cases, call stacks, and recursive string/list behavior.

> **Study note:** These are independent study notes prepared from the supplied quiz and topic review. They are not an official freeCodeCamp answer key.

## Questions and explanations

### 1. What is recursion in programming?

**Correct answer:** A process in which a function calls itself.

A recursive function solves a problem by calling itself on a smaller or simpler version of the problem.

### 2. Which example shows recursion?

**Correct answer:** A factorial function that calls `factorial(n - 1)` from inside `factorial(n)` and includes a base case.

The defining feature is the function calling itself. An iterative factorial using a loop is not recursive.

### 3. What does `sum_numbers(3)` return if the function uses a base case at zero and returns `n + sum_numbers(n - 1)`?

**Correct answer:** 6.

The calls add 3 + 2 + 1, then stop at the base case: 0.

### 4. How many times is `mystery` called by `mystery(5)` if it returns 1 when n <= 1 and otherwise calls `mystery(n - 2)`?

**Correct answer:** Three times.

The calls are mystery(5), mystery(3), and mystery(1). The third call reaches the base case.

### 5. Which statement about recursion is true?

**Correct answer:** A recursive function should always have a base case.

The base case stops further recursive calls. Without a reachable stopping condition, calls can continue until Python raises RecursionError.

### 6. What is an appropriate base case for a recursive countdown function?

**Correct answer:** Stop when the number reaches the stopping threshold, such as `if number <= 0: return`.

The base case must match the problem's stopping condition and must be reachable as the recursive argument changes.

### 7. Why must recursion have a base case?

**Correct answer:** To stop recursive calls and avoid a `RecursionError`.

The base case ends the chain of calls so earlier calls can resume and return.

### 8. What happens if `repeat_string` returns `string + repeat_string(string)` without a base case?

**Correct answer:** It eventually raises `RecursionError`.

The function calls itself with the same argument forever in principle, until Python's recursion limit is reached.

### 9. What is a call stack?

**Correct answer:** A data structure that tracks function calls and their execution order.

Each active call has a stack frame containing information such as arguments and local variables. Calls return in last-in, first-out order.

### 10. What does a recursive function that calls itself with `string[1:]` and then appends `string[0]` do?

**Correct answer:** Reverses the string.

It processes the rest of the string first, then appends the first character while the recursive calls return, reversing the character order.

## Answer summary

| Question | Answer |
|---:|---|
| 1 | A process in which a function calls itself. |
| 2 | A factorial function that calls `factorial(n - 1)` from inside `factorial(n)` and includes a base case. |
| 3 | 6. |
| 4 | Three times. |
| 5 | A recursive function should always have a base case. |
| 6 | Stop when the number reaches the stopping threshold, such as `if number <= 0: return`. |
| 7 | To stop recursive calls and avoid a `RecursionError`. |
| 8 | It eventually raises `RecursionError`. |
| 9 | A data structure that tracks function calls and their execution order. |
| 10 | Reverses the string. |

---

*Prepared for personal learning and revision.*
