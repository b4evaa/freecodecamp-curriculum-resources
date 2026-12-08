# Data Structures — Quiz and Solutions

Solutions to the supplied 20-question quiz on algorithm analysis, arrays, linked lists, stacks, queues, hash maps, and sets.

> **Study note:** These are independent study notes prepared from the supplied quiz and topic review. They are not an official freeCodeCamp answer key.

## Questions and explanations

### 1. What does Big O notation describe in algorithm analysis?

**Correct answer:** How time or space grows relative to input size (an upper bound).

Big O describes the growth rate of resource use as input size increases; it is not the exact runtime in seconds on one computer.

### 2. What is the best first step when starting an algorithmic challenge?

**Correct answer:** Clarify the problem and constraints using examples and edge cases.

Understanding expected inputs, outputs, constraints, and edge cases helps prevent solving the wrong problem.

### 3. What is the key difference between dynamic and static arrays?

**Correct answer:** Dynamic arrays can grow or shrink by resizing; static arrays have a fixed size.

A dynamic array manages capacity so it can accommodate changes in the number of elements.

### 4. What typically happens when you append to a full dynamic array?

**Correct answer:** The array is resized to a larger block; that append can take linear time.

When capacity is exhausted, a larger underlying block is allocated and elements are copied. Individual appends are not always linear; appends are typically amortized O(1).

### 5. Why does accessing the k-th element of a singly linked list take O(n) time?

**Correct answer:** You must traverse from the head node to the k-th node one by one.

Linked-list nodes are connected by references rather than stored in a directly indexable contiguous block.

### 6. What feature does a doubly linked list have that a singly linked list does not?

**Correct answer:** Pointers to both the next and previous nodes, enabling backward traversal.

A doubly linked node links in both directions.

### 7. What best describes a stack?

**Correct answer:** Last In, First Out (LIFO), with push and pop at the top.

The most recently added item is the first one removed.

### 8. Which operation removes the element at the front of a queue?

**Correct answer:** `dequeue`.

A queue is FIFO: enqueue adds at the back and dequeue removes from the front.

### 9. What is the average-case time complexity for looking up a value by key in a hash map?

**Correct answer:** O(1), assuming a good hash function and normal collision behavior.

Hashing usually maps a key directly to a bucket, giving constant average lookup time. Worst-case behavior can be O(n).

### 10. What guarantee does a set provide?

**Correct answer:** It stores only unique elements; duplicates are not retained.

Sets are useful when uniqueness and membership testing matter.

### 11. What is the worst-case time complexity of inserting an element at an arbitrary index in a dynamic array?

**Correct answer:** O(n).

Elements after the insertion position may need to shift to make room. The quiz's visible answer choices appear incomplete, but O(n) is the correct worst-case complexity.

### 12. What is the time complexity of inserting a new node at the head of a singly linked list?

**Correct answer:** O(1).

Only the new node's next reference and the list head need to be updated.

### 13. Which operation removes an element from a stack?

**Correct answer:** `pop()`.

pop() removes and returns the top item.

### 14. What best describes a queue?

**Correct answer:** First In, First Out (FIFO), with enqueue at the back and dequeue at the front.

The earliest item added is the first item removed.

### 15. What is a hash collision?

**Correct answer:** When two different keys produce the same hash-table index.

A collision occurs when distinct keys map to the same bucket or index; a hash map needs a collision-resolution strategy.

### 16. How does resizing a hash map affect memory usage?

**Correct answer:** It requires additional space for the larger underlying table.

A larger table must be allocated during resizing, so memory usage can temporarily increase.

### 17. What is the average-case time complexity of set membership testing?

**Correct answer:** O(1).

Sets use hashing for average constant-time membership tests. Worst-case performance can degrade to O(n) due to collisions.

### 18. Which complexity grows faster than O(n log n) as n becomes large?

**Correct answer:** O(n²).

Quadratic growth eventually outpaces n log n growth as input size increases.

### 19. After implementing a brute-force solution, what is a good next step?

**Correct answer:** Analyze time and space complexity, then optimize identified bottlenecks.

Measure and reason about the solution before making targeted improvements.

### 20. What does space complexity measure?

**Correct answer:** How memory usage grows relative to input size.

Space complexity concerns memory requirements, including the extra storage used as the input grows.

## Answer summary

| Question | Answer |
|---:|---|
| 1 | How time or space grows relative to input size (an upper bound). |
| 2 | Clarify the problem and constraints using examples and edge cases. |
| 3 | Dynamic arrays can grow or shrink by resizing; static arrays have a fixed size. |
| 4 | The array is resized to a larger block; that append can take linear time. |
| 5 | You must traverse from the head node to the k-th node one by one. |
| 6 | Pointers to both the next and previous nodes, enabling backward traversal. |
| 7 | Last In, First Out (LIFO), with push and pop at the top. |
| 8 | `dequeue`. |
| 9 | O(1), assuming a good hash function and normal collision behavior. |
| 10 | It stores only unique elements; duplicates are not retained. |
| 11 | O(n). |
| 12 | O(1). |
| 13 | `pop()`. |
| 14 | First In, First Out (FIFO), with enqueue at the back and dequeue at the front. |
| 15 | When two different keys produce the same hash-table index. |
| 16 | It requires additional space for the larger underlying table. |
| 17 | O(1). |
| 18 | O(n²). |
| 19 | Analyze time and space complexity, then optimize identified bottlenecks. |
| 20 | How memory usage grows relative to input size. |

---

*Prepared for personal learning and revision.* 
