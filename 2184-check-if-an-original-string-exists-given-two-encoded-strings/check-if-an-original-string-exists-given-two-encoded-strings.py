from functools import cache

class Solution:
    def possiblyEquals(self, first, second):
        left_len, right_len = len(first), len(second)
        @cache
        def solve(a, b, gap):
            if a == left_len and b == right_len:
                return gap == 0
            if gap <= 0:
                val = 0
                for k in range(a, min(a + 3, left_len)):
                    if not first[k].isdigit():
                        break
                    val = val * 10 + int(first[k])
                    if solve(k + 1, b, gap + val):
                        return True
            if gap >= 0:
                val = 0
                for k in range(b, min(b + 3, right_len)):
                    if not second[k].isdigit():
                        break
                    val = val * 10 + int(second[k])
                    if solve(a, k + 1, gap - val):
                        return True
            if gap < 0 and a < left_len and first[a].isalpha():
                return solve(a + 1, b, gap + 1)
            if gap > 0 and b < right_len and second[b].isalpha():
                return solve(a, b + 1, gap - 1)
            if gap == 0 and a < left_len and b < right_len and first[a] == second[b]:
                return solve(a + 1, b + 1, 0)
            return False
        return solve(0, 0, 0)
