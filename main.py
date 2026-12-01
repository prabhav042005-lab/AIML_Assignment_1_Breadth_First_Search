
# AIML Assignment 1
# Implementation of Breadth First Search (BFS)

from collections import deque

# Step 1: Represent the graph using an adjacency list

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F', 'G'],
    'D': ['B'],
    'E': ['B'],
    'F': ['C'],
    'G': ['C']
}

# Step 2: Define the BFS function

def bfs(graph, start):

    # Create a queue
    queue = deque([start])

    # Create a visited set
    visited = set([start])

    # Store traversal order
    traversal = []

    # Process the queue
    while queue:

        # Remove the front element
        current_node = queue.popleft()

        # Visit the current node
        traversal.append(current_node)

        # Explore all neighboring nodes
        for neighbor in graph[current_node]:

            if neighbor not in visited:

                visited.add(neighbor)

                queue.append(neighbor)

    return traversal


# Step 3: Display the graph

print("GRAPH REPRESENTATION:")

for node, neighbors in graph.items():
    print(node, ":", neighbors)


# Step 4: Take starting node as input

start_node = input(
    "\nEnter the starting node (A-G): "
).strip().upper()


# Step 5: Validate input and perform BFS

if start_node in graph:

    result = bfs(graph, start_node)

    print("\nBFS TRAVERSAL:")
    print(" -> ".join(result))

    print("\nTotal Nodes Visited:", len(result))

else:

    print("\nInvalid starting node!")
    print("Please enter a node from A to G.")


# Step 6: Display complexity

print("\nTIME COMPLEXITY: O(V + E)")
print("SPACE COMPLEXITY: O(V)")
