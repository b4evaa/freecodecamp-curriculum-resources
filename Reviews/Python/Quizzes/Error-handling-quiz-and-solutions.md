# Error Handling — Quiz and Solutions

Solutions to the supplied error-handling quiz, covering exceptions, debugging, and try/except/finally.

> **Study note:** These are independent study notes prepared from the supplied quiz and topic review. They are not an official freeCodeCamp answer key.

## Questions and explanations

### 1. What is printed by a try block that evaluates 22 / 0 and catches ZeroDivisionError by printing “You can't divide by zero!”?

**Correct answer:** You can't divide by zero!

Dividing by zero raises ZeroDivisionError. The matching except block handles it and prints the message instead of allowing the exception to terminate the program.

### 2. Which Python standard-library module provides an interactive debugger?

**Correct answer:** pdb.

pdb is Python's built-in debugger. The topic review describes using pdb.set_trace() to pause execution and open an interactive debugging prompt.

### 3. Which exception is raised when you use a method or attribute that does not exist for an object?

**Correct answer:** AttributeError.

Python raises AttributeError when an object does not provide the requested attribute or method.

### 4. Which Python function can you insert at different points in your code to see variable values while debugging?

**Correct answer:** `print()`.

The quiz's correct option is print(). Placing print() calls at selected points lets you inspect variable values and follow program flow.

### 5. Which statement lets you manually raise an exception?

**Correct answer:** `raise`.

The `raise` statement deliberately triggers an exception. For example, `raise ValueError('Invalid value')` raises a ValueError.

### 6. What error is raised by the incomplete statement print("Hello world"?

**Correct answer:** SyntaxError.

The closing parenthesis is missing, so the code does not follow Python's syntax rules.

### 7. What does try...except let you do?

**Correct answer:** Run code that might raise an exception and handle the exception if it occurs.

The try block contains code that may fail. A matching except block handles a specified exception.

### 8. Which object gives you access to the exception itself so you can inspect or print its message?

**Correct answer:** The exception object, commonly bound with `except SomeError as e:`.

The variable e refers to the exception instance. You can inspect or print it inside the except block. A traceback is different: it describes the call path that led to the error.

### 9. Which optional clauses can be added to a try...except statement?

**Correct answer:** else and finally.

The else block runs when the try block completes without an exception. The finally block runs whether an exception occurs or not.

### 10. Which block of a try statement runs whether or not an error occurs?

**Correct answer:** finally.

finally is intended for cleanup code that must run regardless of whether the try block succeeds or raises an exception.

## Answer summary

| Question | Answer |
|---:|---|
| 1 | You can't divide by zero! |
| 2 | pdb. |
| 3 | AttributeError. |
| 4 | `print()`. |
| 5 | `raise`. |
| 6 | SyntaxError. |
| 7 | Run code that might raise an exception and handle the exception if it occurs. |
| 8 | The exception object, commonly bound with `except SomeError as e:`. |
| 9 | else and finally. |
| 10 | finally. |

---

*Prepared for personal learning and revision.*
