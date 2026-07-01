from collections import deque

# 1. Representing the updated map as an adjacency list
mumbai_map = {
    'Versova': ['DN Nagar', 'Seven Bungalows', 'Yari Road / RTO', 'Juhu-Versova Link Road'],
    
    # Route 1 (Metro)
    'DN Nagar': ['Azad Nagar'],
    'Azad Nagar': ['Andheri Station'],
    
    # Route 2 & 2A (Central Arteries - The Fork)
    'Seven Bungalows': ['JP Road', 'Four Bungalows'],
    'JP Road': ['Navrang Cinema'],
    'Four Bungalows': ['Lallubhai Park'],
    'Navrang Cinema': ['Andheri Station'],
    'Lallubhai Park': ['Andheri Station'],
    
    # Route 3 (North via Veera Desai)
    'Yari Road / RTO': ['Veera Desai Road'],
    'Veera Desai Road': ['Amboli Junction'],
    'Amboli Junction': ['Andheri Station'],
    
    # Route 4 (South via JVPD)
    'Juhu-Versova Link Road': ['Juhu Circle'],
    'Juhu Circle': ['CD Barfiwala Flyover'],
    'CD Barfiwala Flyover': ['Andheri Station'],
    
    # Destination
    'Andheri Station': []
}

# A) Breadth First Search (BFS) Implementation
def bfs_shortest_path(graph, start, destination):
    queue = deque([(start, [start])])
    visited = set([start])
    nodes_explored_count = 0
    
    while queue:
        current, path = queue.popleft()
        nodes_explored_count += 1
        
        if current == destination:
            return path, nodes_explored_count
            
        for neighbor in graph.get(current, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))
                
    return None, nodes_explored_count

#B) Iterative Depth First Search (DFS) Implementation

def iterative_dfs_path(graph, start, destination):
    stack = [(start, [start])]
    visited = set()
    nodes_explored_count = 0
    
    while stack:
        current, path = stack.pop()
        nodes_explored_count += 1
        
        if current == destination:
            return path, nodes_explored_count
            
        if current not in visited:
            visited.add(current)
            # Pushing neighbors onto the stack 
            # (Standard iteration pushes Route 4 to the top of the stack)
            for neighbor in graph.get(current, []):
                if neighbor not in visited:
                    stack.append((neighbor, path + [neighbor]))
                    
    return None, nodes_explored_count

#Execution
start_node = 'Versova'
end_node = 'Andheri Station'

bfs_path, bfs_count = bfs_shortest_path(mumbai_map, start_node, end_node)
dfs_path, dfs_count = iterative_dfs_path(mumbai_map, start_node, end_node)

print("--- BFS Results ---")
print(f"Path Found: {' -> '.join(bfs_path)}")
print(f"Total Steps (Edges): {len(bfs_path) - 1}")
print(f"Total Nodes Visited/Checked: {bfs_count}\n")

print("--- Iterative DFS Results ---")
print(f"Path Found: {' -> '.join(dfs_path)}")
print(f"Total Steps (Edges): {len(dfs_path) - 1}")
print(f"Total Nodes Visited/Checked: {dfs_count}")
