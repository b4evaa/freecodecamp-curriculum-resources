# Graphs and Trees — Quiz and Solutions

Solutions to the supplied 20-question quiz on graph terminology, traversals, representations, trees, tries, queues, and heaps.

> **Study note:** These are independent study notes prepared from the supplied quiz and topic review. They are not an official freeCodeCamp answer key.

## Questions and explanations

### 1. What is a graph?

**Correct answer:** A data structure that represents connections or relationships between objects or entities.

A graph consists of nodes (vertices) connected by edges.

### 2. Which is NOT a typical graph-network scenario in the quiz: transportation networks, temperature measurement over time, social networks, or communications networks?

**Correct answer:** Temperature measurement over time.

The quiz is distinguishing network relationships from a time-series measurement. Graphs can model networks such as transport, social, and communications systems.

### 3. What is an object or entity in a graph called?

**Correct answer:** A node (also called a vertex).

Nodes represent the entities in the network.

### 4. What are the connections between nodes called?

**Correct answer:** Edges.

Edges represent relationships or connections between nodes.

### 5. What is an undirected graph?

**Correct answer:** A graph whose edges do not have a specific direction.

An undirected edge represents a two-way connection rather than an arrow from one node to another.

### 6. What is a vertex-labeled graph?

**Correct answer:** A graph in which each vertex has a label or identifier in addition to its data.

The label helps identify or describe each vertex.

### 7. What is a directed graph with at least one cycle called?

**Correct answer:** A cyclic directed graph.

A cycle is a path that starts and ends at the same vertex. The quiz's intended term is cyclic graph.

### 8. What is a weighted graph?

**Correct answer:** A graph whose edges have weights or values that can be compared and used in arithmetic.

Weights can represent quantities such as distance, cost, or time.

### 9. What is a directed acyclic graph (DAG)?

**Correct answer:** A directed graph with no cycles.

Its edges have direction, but there is no directed cycle.

### 10. What is a graph with two or more groups of nodes that are not connected by edges called?

**Correct answer:** A disconnected graph.

A disconnected graph has components that cannot all be reached from one another.

### 11. What is breadth-first search (BFS)?

**Correct answer:** A traversal that visits neighboring nodes before moving to the next level.

BFS explores level by level and typically uses a queue.

### 12. Which algorithm follows a branch as deeply as possible before backtracking?

**Correct answer:** Depth-first search (DFS).

DFS explores down a path before returning to explore another branch. It can use a stack or recursion.

### 13. What is the two-dimensional representation whose rows and columns represent graph vertices?

**Correct answer:** An adjacency matrix.

An adjacency matrix records whether an edge exists between each pair of vertices.

### 14. What structure stores each node's neighbors in an array or dictionary?

**Correct answer:** An adjacency list.

An adjacency list stores the neighbors associated with each node.

### 15. What must be true for a graph to be a tree?

**Correct answer:** It must be connected and have no cycles.

The quiz option focuses on the absence of loops or cycles. The complete definition also requires the graph to be connected.

### 16. What type of tree allows each node to have at most two children?

**Correct answer:** A binary tree.

A binary tree has at most two children per node, commonly called left and right children.

### 17. What is a Trie?

**Correct answer:** A tree data structure used to store a set of strings.

A Trie, or prefix tree, organizes strings by shared prefixes.

### 18. How does a priority queue differ from a regular queue?

**Correct answer:** It processes elements according to priority.

A regular queue is FIFO. A priority queue selects the next item based on its priority.

### 19. What are the two types of heaps?

**Correct answer:** Max-heap and min-heap.

A max-heap places the largest value at the root; a min-heap places the smallest value at the root.

### 20. What is the typical time complexity for inserting into a heap and extracting its minimum or maximum value?

**Correct answer:** O(log n).

In a binary heap, insertion and removal of the root require restoring the heap property along a height proportional to log n.

## Answer summary

| Question | Answer |
|---:|---|
| 1 | A data structure that represents connections or relationships between objects or entities. |
| 2 | Temperature measurement over time. |
| 3 | A node (also called a vertex). |
| 4 | Edges. |
| 5 | A graph whose edges do not have a specific direction. |
| 6 | A graph in which each vertex has a label or identifier in addition to its data. |
| 7 | A cyclic directed graph. |
| 8 | A graph whose edges have weights or values that can be compared and used in arithmetic. |
| 9 | A directed graph with no cycles. |
| 10 | A disconnected graph. |
| 11 | A traversal that visits neighboring nodes before moving to the next level. |
| 12 | Depth-first search (DFS). |
| 13 | An adjacency matrix. |
| 14 | An adjacency list. |
| 15 | It must be connected and have no cycles. |
| 16 | A binary tree. |
| 17 | A tree data structure used to store a set of strings. |
| 18 | It processes elements according to priority. |
| 19 | Max-heap and min-heap. |
| 20 | O(log n). |

---

*Prepared for personal learning and revision.*
