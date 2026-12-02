from collections import defaultdict


class Solution(object):

  def smallestStringWithSwaps(self, s, pairs):
    n = len(s)
    parent = list(range(n))

    def find(i):
      if parent[i] != i:
        parent[i] = find(parent[i])
      return parent[i]

    def union(i, j):
      root_i, root_j = find(i), find(j)
      if root_i != root_j:
        parent[root_i] = root_j

    for a, b in pairs:
      union(a, b)

    comp_indices = defaultdict(list)
    comp_chars = defaultdict(list)

    for i, char in enumerate(s):
      root = find(i)
      comp_indices[root].append(i)
      comp_chars[root].append(char)

    res = list(s)
    for root in comp_indices:
      comp_chars[root].sort()
      for idx, char in zip(comp_indices[root], comp_chars[root]):
        res[idx] = char

    return "".join(res)