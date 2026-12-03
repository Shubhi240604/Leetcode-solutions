from collections import deque
from typing import List


class Solution:

  def sortItems(
      self, n: int, m: int, group: List[int], beforeItems: List[List[int]]
  ) -> List[int]:
    
    group_id = m
    for i in range(n):
      if group[i] == -1:
        group[i] = group_id
        group_id += 1

    
    item_graph = [[] for _ in range(n)]
    item_indegree = [0] * n

    group_graph = [[] for _ in range(group_id)]
    group_indegree = [0] * group_id

    for curr_item in range(n):
      curr_group = group[curr_item]
      for prev_item in beforeItems[curr_item]:
        prev_group = group[prev_item]

        
        item_graph[prev_item].append(curr_item)
        item_indegree[curr_item] += 1

        
        if prev_group != curr_group:
          group_graph[prev_group].append(curr_group)
          group_indegree[curr_group] += 1

    
    def topological_sort(graph: List[List[int]], indegree: List[int]) -> List[int]:
      queue = deque([node for node in range(len(indegree)) if indegree[node] == 0])
      sorted_order = []

      while queue:
        node = queue.popleft()
        sorted_order.append(node)
        for neighbor in graph[node]:
          indegree[neighbor] -= 1
          if indegree[neighbor] == 0:
            queue.append(neighbor)

      return sorted_order if len(sorted_order) == len(indegree) else []

    
    sorted_items = topological_sort(item_graph, item_indegree)
    sorted_groups = topological_sort(group_graph, group_indegree)

    
    if not sorted_items or not sorted_groups:
      return []

    
    grouped_items = [[] for _ in range(group_id)]
    for item in sorted_items:
      grouped_items[group[item]].append(item)

    
    result = []
    for grp in sorted_groups:
      result.extend(grouped_items[grp])

    return result
