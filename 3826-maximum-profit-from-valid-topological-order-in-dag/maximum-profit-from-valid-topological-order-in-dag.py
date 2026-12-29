from typing import List


class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        need = [0] * n
        for u, v in edges:
            need[v] |= 1 << u

        full_mask = 1 << n
        dp = [-10**18] * full_mask
        dp[0] = 0

        for mask in range(full_mask):
            cur = dp[mask]
            if cur < 0:
                continue
            pos = mask.bit_count() + 1
            for i in range(n):
                if (mask >> i) & 1:
                    continue
                if (mask & need[i]) == need[i]:
                    nxt = mask | (1 << i)
                    cand = cur + score[i] * pos
                    if cand > dp[nxt]:
                        dp[nxt] = cand

        return dp[full_mask - 1]
