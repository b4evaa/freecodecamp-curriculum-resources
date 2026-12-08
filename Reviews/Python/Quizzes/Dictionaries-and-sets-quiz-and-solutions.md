# Dictionaries and Sets — Quiz and Solutions

Solutions to the supplied 20-question quiz on dictionaries, sets, view objects, set operations, and Python standard-library modules.

> **Study note:** These are independent study notes prepared from the supplied quiz and topic review. They are not an official freeCodeCamp answer key.

## Questions and explanations

### 1. What is a dictionary?

**Correct answer:** A data structure that stores a collection of key-value pairs.

Each key maps to an associated value.

### 2. What is the correct basic syntax for a dictionary?

**Correct answer:** `dictionary = {'key1': value1, 'key2': value2}`.

Dictionaries use curly braces. Each key-value pair uses a colon, and pairs are separated by commas.

### 3. Which statement about dictionary keys is true?

**Correct answer:** Keys must be unique.

A dictionary cannot contain two separate entries with the same key; assigning a value to an existing key updates that entry.

### 4. Which constructor can create a dictionary?

**Correct answer:** `dict()`.

dict() creates a dictionary and can also build one from suitable input.

### 5. How do you access a value from a dictionary using a key?

**Correct answer:** `dictionary[key]`.

Square brackets with the key retrieve the associated value. If the key is missing, this raises KeyError.

### 6. How do you update a dictionary value?

**Correct answer:** `pizza['name'] = 'Margherita'`.

Assigning a new value to an existing key updates its associated value.

### 7. Which method retrieves the value associated with a key without requiring direct indexing?

**Correct answer:** `get()`.

dictionary.get(key) returns the value if the key exists; it returns None by default if it does not.

### 8. What is a dictionary view object?

**Correct answer:** A way to view dictionary contents without creating a separate copy of the data.

Views such as keys(), values(), and items() are dynamic views that reflect changes to the dictionary.

### 9. Which method returns a view containing all key-value pairs?

**Correct answer:** `items()`.

items() returns a view of (key, value) pairs.

### 10. Which dictionary method removes all key-value pairs?

**Correct answer:** `clear()`.

clear() empties the dictionary in place.

### 11. What does iterating over `products.items()` produce?

**Correct answer:** A sequence of key-value tuples, such as `('Laptop', 990)`.

Each item returned by items() is a two-element tuple containing a key and its value.

### 12. Which statement about sets is true?

**Correct answer:** Sets are mutable and unordered.

A set can be changed after creation, but it does not provide positional indexing or a guaranteed order.

### 13. What is the correct way to create a set containing values?

**Correct answer:** Use curly braces with comma-separated elements, for example `{1, 2, 3}`.

A non-empty set literal uses curly braces. An empty pair of braces `{}` creates a dictionary, not a set.

### 14. Which function creates an empty set?

**Correct answer:** `set()`.

Use set() for an empty set because {} creates an empty dictionary.

### 15. What happens when you add an existing element to a set?

**Correct answer:** The set remains a collection of unique values; the duplicate is not added again.

The add() method has no effect if the element is already present.

### 16. Which method checks whether one set is a subset of another?

**Correct answer:** `issubset()`.

A.issubset(B) is true when every element of A is also in B.

### 17. Which method checks whether two sets are disjoint?

**Correct answer:** `isdisjoint()`.

Two sets are disjoint when they have no elements in common.

### 18. What does the symmetric difference operator `^` do?

**Correct answer:** Returns a new set containing elements that are in either set, but not in both.

The symmetric difference excludes the intersection and keeps elements unique to either side.

### 19. Which Python standard-library module generates random numbers?

**Correct answer:** `random`.

The random module provides functions for generating pseudo-random values and selecting or shuffling items.

### 20. Which Python standard-library module is used for regular expressions?

**Correct answer:** `re`.

The re module provides regular-expression operations such as search(), match(), findall(), and sub().

## Answer summary

| Question | Answer |
|---:|---|
| 1 | A data structure that stores a collection of key-value pairs. |
| 2 | `dictionary = {'key1': value1, 'key2': value2}`. |
| 3 | Keys must be unique. |
| 4 | `dict()`. |
| 5 | `dictionary[key]`. |
| 6 | `pizza['name'] = 'Margherita'`. |
| 7 | `get()`. |
| 8 | A way to view dictionary contents without creating a separate copy of the data. |
| 9 | `items()`. |
| 10 | `clear()`. |
| 11 | A sequence of key-value tuples, such as `('Laptop', 990)`. |
| 12 | Sets are mutable and unordered. |
| 13 | Use curly braces with comma-separated elements, for example `{1, 2, 3}`. |
| 14 | `set()`. |
| 15 | The set remains a collection of unique values; the duplicate is not added again. |
| 16 | `issubset()`. |
| 17 | `isdisjoint()`. |
| 18 | Returns a new set containing elements that are in either set, but not in both. |
| 19 | `random`. |
| 20 | `re`. |

---

*Prepared for personal learning and revision.*
