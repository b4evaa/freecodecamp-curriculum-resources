# Loops and Sequences — Quiz and Solutions

Solutions to the supplied 20-question quiz on lists, iterables, tuples, loops, and sequence functions.

> **Study note:** These are independent study notes prepared from the supplied quiz and topic review. They are not an official freeCodeCamp answer key.

## Questions and explanations

### 1. Which is the correct syntax for a list containing 'Los Angeles'?

**Correct answer:** `cities = ['Los Angeles']`.

Lists use square brackets, with items separated by commas.

### 2. What is printed by `cities = ['Los Angeles', 'London', 'Tokyo']; print(cities[-1])`?

**Correct answer:** `Tokyo`.

Negative index -1 refers to the final item in a sequence.

### 3. What is an iterable?

**Correct answer:** An object that can be looped over one item at a time.

Strings, lists, and tuples are examples of iterables.

### 4. What does `print(list('Jessica'))` display?

**Correct answer:** `['J', 'e', 's', 's', 'i', 'c', 'a']`.

The list() constructor converts the string iterable into a list of its individual characters.

### 5. Which function returns the number of elements in a list?

**Correct answer:** `len()`.

len(sequence) returns the number of elements in the sequence.

### 6. What happens when you access a list index that is out of bounds?

**Correct answer:** Python raises `IndexError`.

An index must refer to an existing position. An invalid positive or negative index raises IndexError.

### 7. What is printed by `desserts = ['Cake', 'Cookies', 'Ice Cream', 'Pie']; print(desserts[1:3])`?

**Correct answer:** `['Cookies', 'Ice Cream']`.

A slice includes the start index and excludes the stop index. Index 1 is included; index 3 is not.

### 8. Which list method adds an item to the end of a list?

**Correct answer:** `append()`.

append(item) adds one item to the end of the list.

### 9. What is printed after `numbers = [1, 2, 3, 4, 5]`; `even_numbers = [6, 8, 10]`; `numbers.extend(even_numbers)`; `print(numbers)`?

**Correct answer:** `[1, 2, 3, 4, 5, 6, 8, 10]`.

extend() adds each element from the supplied iterable to the end of the existing list.

### 10. Which list method inserts an element at a specific index?

**Correct answer:** `insert()`.

insert(index, item) places an item at the specified position and shifts later elements.

### 11. What is printed after `numbers = [1, 2, 3, 4, 5, 5, 5]`; `numbers.remove(5)`; `print(numbers)`?

**Correct answer:** `[1, 2, 3, 4, 5, 5]`.

remove(value) removes the first matching occurrence, not every occurrence.

### 12. Which method empties a list?

**Correct answer:** `clear()`.

clear() removes all elements from the list in place.

### 13. What is a tuple?

**Correct answer:** An immutable, ordered sequence of values.

Tuples preserve order but cannot be changed after creation.

### 14. How do you unpack `developer = ('Alice', 34, 'Rust Developer')` into name, age, and job?

**Correct answer:** `name, age, job = developer`.

Tuple unpacking assigns each element to the corresponding variable in order. The number of variables must match the number of values.

### 15. What happens when you run `del developer[1]` on a tuple?

**Correct answer:** It raises `TypeError`.

Tuples are immutable, so an individual element cannot be deleted.

### 16. What does `programming_languages.index('Python', 3)` do?

**Correct answer:** It searches for 'Python' starting at index 3; if no match is found at or after that position, it raises `ValueError`.

The optional second argument sets the starting position for the search. The quiz's displayed tuple includes 'Python' before index 3, so this call does not find it in the searched portion.

### 17. Which function creates and returns a new list of sorted values?

**Correct answer:** `sorted()`.

sorted(iterable) returns a new sorted list and leaves the original iterable unchanged.

### 18. Which is the correct basic syntax for a for loop over a list?

**Correct answer:** `for language in programming_languages:` followed by an indented body such as `print(language)`.

A for loop takes a variable, the word in, an iterable, and a colon. Its body must be indented.

### 19. Which function generates a sequence of integers?

**Correct answer:** `range()`.

range() produces an immutable sequence of integers, commonly used in for loops.

### 20. Which function iterates over multiple iterables in parallel?

**Correct answer:** `zip()`.

zip() groups corresponding items from multiple iterables together, stopping when the shortest iterable is exhausted.

## Answer summary

| Question | Answer |
|---:|---|
| 1 | `cities = ['Los Angeles']`. |
| 2 | `Tokyo`. |
| 3 | An object that can be looped over one item at a time. |
| 4 | `['J', 'e', 's', 's', 'i', 'c', 'a']`. |
| 5 | `len()`. |
| 6 | Python raises `IndexError`. |
| 7 | `['Cookies', 'Ice Cream']`. |
| 8 | `append()`. |
| 9 | `[1, 2, 3, 4, 5, 6, 8, 10]`. |
| 10 | `insert()`. |
| 11 | `[1, 2, 3, 4, 5, 5]`. |
| 12 | `clear()`. |
| 13 | An immutable, ordered sequence of values. |
| 14 | `name, age, job = developer`. |
| 15 | It raises `TypeError`. |
| 16 | It searches for 'Python' starting at index 3; if no match is found at or after that position, it raises `ValueError`. |
| 17 | `sorted()`. |
| 18 | `for language in programming_languages:` followed by an indented body such as `print(language)`. |
| 19 | `range()`. |
| 20 | `zip()`. |

---

*Prepared for personal learning and revision.*
