
# AIML Assignment 1 - Breadth First Search (BFS)

## Title

Write a Program to Implement Breadth First Search.

## Problem Statement

Write a Program to Implement Breadth First Search.

## Theory

### A) What is Breadth-First Search?

Breadth-First Search (BFS) is a traversing algorithm used to search a tree or graph data structure.

It belongs to uninformed or blind search AI algorithms because it operates based on the connectivity of nodes and does not use heuristic knowledge or additional domain-specific information.

It is optimal for unweighted graphs and is particularly suitable when all actions have the same cost.

### BFS for AI

Originally, BFS starts at the root node and expands all its successors. It systematically explores all neighbouring nodes before moving to the next level.

For example, consider a tree with nodes A, B, C, D, E, F and G.

BFS starts from root node A and explores:

- First, node A.
- Then its successors B and C.
- Next, it explores D, E, F and G.

The traversal continues until all reachable nodes have been visited or the required condition is met.

**BFS Traversal:**

A → B → C → D → E → F → G

### Key Features of BFS

1. **Level-by-Level Exploration:** BFS explores all nodes at the same depth before proceeding to deeper levels.

2. **Optimality:** BFS guarantees the shortest path in an unweighted graph when the solution lies at the shallowest level.

3. **Completeness:** If a solution exists in a finite graph, BFS will find it.

4. **Space Complexity:** BFS uses a queue to store nodes, leading to potentially high space complexity, especially in wide graphs.

5. **Time Complexity:** O(V + E), where:
   - V is the number of vertices.
   - E is the number of edges.

## Graph Representation

The graph is represented using an Adjacency List.

```text
A : B, C
B : A, D, E
C : A, F, G
D : B
E : B
F : C
G : C
```

Starting Node: A

Expected BFS Traversal:

```text
A -> B -> C -> D -> E -> F -> G
```

## Algorithm with Complexity Analysis

### Steps of BFS Algorithm

**1. Initialization:**
- Create a queue to store the nodes to be visited.
- Mark the starting node as visited and enqueue it.

**2. Process the Queue:**

While the queue is not empty:

1. Dequeue the front element (the current node).
2. Visit the node and process it.
3. For each unvisited neighbour of the current node:
   - Mark it as visited.
   - Enqueue it.

**3. Termination:**

The algorithm terminates when all nodes reachable from the starting node have been visited.

### BFS Pseudocode

```text
BFS(graph, start):

    create a queue Q
    create a set visited

    enqueue start into Q
    mark start as visited

    while Q is not empty:

        current_node = dequeue Q

        process current_node

        for each neighbor of current_node:

            if neighbor is not in visited:

                enqueue neighbor into Q

                mark neighbor as visited
```

## Complexity Analysis

### Time Complexity

The overall time complexity of BFS is:

**O(V + E)**

Where:

- V = Number of vertices.
- E = Number of edges.

Explanation:

1. Each vertex is enqueued and dequeued exactly once, contributing O(V).
2. Each edge is examined during neighbour exploration, contributing O(E).

Therefore, total time complexity is O(V + E).

### Space Complexity

The overall space complexity of BFS is:

**O(V)**

Explanation:

- Queue: Stores nodes waiting to be visited.
- Visited Set: Stores information about visited nodes.

Both can require O(V) space in the worst case.

## Acceptance Criteria

1. Problem Statement and Objectives.
2. Graph Representation.
3. Correct Implementation of BFS.
4. Input/Output Requirements.
5. Complexity Analysis.

## Libraries Used

- Python built-in collections module.
- deque for queue implementation.

No external libraries are required.

## Workflow

1. Represent the graph using an adjacency list.
2. Create a queue and visited set.
3. Take the starting node as input.
4. Apply BFS traversal.
5. Display the traversal order.
6. Display the number of visited nodes.
7. Analyse time and space complexity.

## Project Structure

```text
AIML_Assignment_1_Breadth_First_Search/
|
|-- main.py
|-- README.md
```

## Execution

Open the VS Code terminal and run:

```bash
python main.py
```

Enter the starting node when prompted.

Example:

```text
Enter the starting node (A-G): A
```

## Expected Output

```text
GRAPH REPRESENTATION:
A : ['B', 'C']
B : ['A', 'D', 'E']
C : ['A', 'F', 'G']
D : ['B']
E : ['B']
F : ['C']
G : ['C']

Enter the starting node (A-G): A

BFS TRAVERSAL:
A -> B -> C -> D -> E -> F -> G

Total Nodes Visited: 7

TIME COMPLEXITY: O(V + E)
SPACE COMPLEXITY: O(V)
```

## Viva Questions and Answers

### Q1. Define Breadth-First Search (BFS). Explain its working with a suitable example.

Breadth-First Search (BFS) is an uninformed search algorithm used to traverse a graph or tree level by level.

It uses a queue data structure.

Working:
1. Start from the source node.
2. Mark it as visited.
3. Add its neighbouring nodes to the queue.
4. Remove the front node from the queue.
5. Visit its unvisited neighbours.
6. Repeat until the queue becomes empty.

Example:

For the graph:

A → B, C

B → D, E

C → F, G

The BFS traversal starting from A is:

A → B → C → D → E → F → G

### Q2. Draw a graph of your choice and perform BFS traversal starting from a given source vertex.

Consider the following graph:

```text
        A
       / \
      B   C
     / \ / \
    D  E F  G
```

Starting vertex: A

BFS traversal:

1. Visit A.
2. Visit B and C.
3. Visit D and E.
4. Visit F and G.

Final traversal:

A → B → C → D → E → F → G

### Q3. Compare BFS implementation using an Adjacency List and an Adjacency Matrix.

**Adjacency List:**
- Stores each vertex with its neighbouring vertices.
- Requires less memory for sparse graphs.
- Neighbour exploration takes time proportional to the degree of the vertex.
- BFS complexity is O(V + E).

**Adjacency Matrix:**
- Uses a two-dimensional matrix to represent connections.
- Requires O(V²) memory.
- Checking all possible neighbours of a vertex takes O(V).
- BFS complexity is O(V²).

### Q4. Explain the differences between tree traversal using BFS and graph traversal using BFS.

**BFS in Trees:**
- Visits nodes level by level.
- A tree does not contain cycles.
- Each child has only one parent.
- A visited set is generally not required for a proper tree.

**BFS in Graphs:**
- Visits vertices level by level.
- Graphs may contain cycles.
- A vertex can have multiple connections.
- A visited set is required to avoid revisiting vertices.

Both use a queue for level-by-level traversal.

## Conclusion

In this experiment, we successfully implemented the Breadth-First Search (BFS) algorithm to traverse a graph.

The graph was represented using an adjacency list, and a queue was used to explore nodes level by level.

BFS visited all reachable nodes systematically, starting from the given source node.

The algorithm has a time complexity of O(V + E) and a space complexity of O(V).

This experiment demonstrates the practical use of BFS in graph traversal and uninformed search problems.

## Author

**Name:** Prabhav

**Branch:** B.Tech Computer Science and Engineering

**University:** MIT ADT University, Pune

**Assignment:** 1
