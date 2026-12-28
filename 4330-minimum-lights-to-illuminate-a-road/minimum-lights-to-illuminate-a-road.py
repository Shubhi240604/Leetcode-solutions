from typing import List


class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1

        active_bulbs = 0
        unlit_run = 0
        ans = 0

        for i in range(n):
            active_bulbs += diff[i]
            if active_bulbs == 0:
                unlit_run += 1
            else:
                ans += (unlit_run + 2) // 3
                unlit_run = 0

        ans += (unlit_run + 2) // 3
        return ans
