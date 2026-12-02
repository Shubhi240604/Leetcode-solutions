from collections import defaultdict
from typing import List


class Solution:

  def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
    n = len(s)
    parent = list(range(n))

    def find(i: int) -> int:
      if parent[i] != i:
        parent[i] = find(parent[i])
      return parent[i]

    def union(i: int, j: int) -> None:
      root_i, root_j = find(i), find(j)
      if root_i != root_j:
        parent[root_i] = root_j

    
    for a, b in pairs:
      union(a, b)

    
    groups = defaultdict(list)
    for i, char in enumerate(s):
      groups[find(i)].append(char)

    
    for root in groups:
      groups[root].sort(reverse=True)

    
    res = []
    for i in range(n):
      res.append(groups[find(i)].pop())

    return "".join(res)
