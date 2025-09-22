# example heuristic
# replace it with your own heuristic designed by EoH
# import numpy as np
# def select_next_node(current_node, destination_node, unvisited_nodes, distance_matrix):
#     next_node_id = np.argmin([distance_matrix[current_node][i] for i in unvisited_nodes if i != current_node])
#     next_node = unvisited_nodes[next_node_id]
#     return next_node
# Best heuristic evolved by EoH (Generation 19)
# This heuristic balances current distance and destination guidance
import numpy as np

def select_next_node(current_node, destination_node, unvisited_nodes, distance_matrix):
    if len(unvisited_nodes) == 0:
        return destination_node
    
    current_distances = distance_matrix[current_node, unvisited_nodes]
    destination_distances = distance_matrix[destination_node, unvisited_nodes]
    
    weighted_scores = current_distances - 0.5 * destination_distances
    
    min_index = np.argmin(weighted_scores)
    next_node = unvisited_nodes[min_index]
    
    return next_node