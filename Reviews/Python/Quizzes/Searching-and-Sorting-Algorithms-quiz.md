# Searching and Sorting Algorithms — Quiz and Solutions

Solutions to the 10-question quiz on linear search, binary search, divide-and-conquer, and merge sort.

> **Study note:** These are independent study notes prepared from the supplied quiz and topic review. They are not an official freeCodeCamp answer key.

## Questions and explanations

### 1. Which search algorithm checks each item from the beginning until the target is found?

**Correct answer:** Linear search.

Linear search examines items sequentially. It does not require the list to be sorted.

### 2. Which technique breaks a problem into smaller sub-problems?

**Correct answer:** Divide-and-conquer.

A divide-and-conquer algorithm splits a problem into smaller parts, solves those parts, and combines their results. Merge sort uses this approach.

### 3. What is the space complexity of linear search?

**Correct answer:** O(1).

The iterative linear-search approach uses a fixed amount of extra storage, regardless of list length. Its time complexity is O(n), but its auxiliary space complexity is O(1).

### 4. Which is more suitable for a larger list: binary search or linear search?

**Correct answer:** Binary search.

Binary search repeatedly halves the search range, giving O(log n) time. It requires the list to be sorted first.

### 5. What is the space complexity of binary search?

**Correct answer:** O(log n) for a recursive implementation.

A recursive binary search uses call-stack space for its recursive calls. An iterative implementation can use O(1) auxiliary space, so the implementation matters.

### 6. What does binary search return when it finds the target item?

**Correct answer:** The index of the target item.

The search identifies the position of the target in the list, rather than returning the list size or a Boolean value.

### 7. What does the quiz's linear-search implementation return if it does not find the target?

**Correct answer:** -1.

The accompanying topic review specifies -1 as the not-found result. Check for -1 before using the result as a list index, because Python interprets -1 as the last element.

### 8. How does merge sort work?

**Correct answer:** It recursively splits the list into smaller parts, then merges them in sorted order.

Merge sort divides the list, sorts the smaller lists recursively, and combines them by repeatedly selecting the next smallest item.

### 9. What condition must be met for binary search to work?

**Correct answer:** The list must be sorted.

Binary search decides which half can be discarded by comparing the target with the middle value. That decision is only reliable when the list is sorted.

### 10. Which computer-science approach does merge sort use?

**Correct answer:** Divide-and-conquer.

Merge sort divides the input into halves, solves each half recursively, and merges the sorted halves.

## Answer summary

| Question | Answer |
|---:|---|
| 1 | Linear search. |
| 2 | Divide-and-conquer. |
| 3 | O(1). |
| 4 | Binary search. |
| 5 | O(log n) for a recursive implementation. |
| 6 | The index of the target item. |
| 7 | -1. |
| 8 | It recursively splits the list into smaller parts, then merges them in sorted order. |
| 9 | The list must be sorted. |
| 10 | Divide-and-conquer. |

---

*Prepared for personal learning and revision.*
