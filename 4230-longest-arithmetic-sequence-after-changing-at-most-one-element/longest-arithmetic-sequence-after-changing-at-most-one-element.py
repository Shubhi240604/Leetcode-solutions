class Solution:
    def longestArithmetic(self, nums):
        size = len(nums)
        pref = [1] + [2] * (size - 1)
        suff = [2] * (size - 1) + [1]
        for idx in range(2, size):
            if nums[idx] - nums[idx - 1] == nums[idx - 1] - nums[idx - 2]:
                pref[idx] = pref[idx - 1] + 1
        for idx in range(size - 3, -1, -1):
            if nums[idx + 1] - nums[idx] == nums[idx + 2] - nums[idx + 1]:
                suff[idx] = suff[idx + 1] + 1
        best = max(suff[1] + 1, pref[size - 2] + 1)
        for mid in range(1, size - 1):
            best = max(best, pref[mid - 1] + 1, suff[mid + 1] + 1)
            gap = nums[mid + 1] - nums[mid - 1]
            if gap % 2 == 0:
                step = gap // 2
                total = 3
                if mid >= 2 and nums[mid - 1] - nums[mid - 2] == step:
                    total += pref[mid - 1] - 1
                if mid + 2 < size and nums[mid + 2] - nums[mid + 1] == step:
                    total += suff[mid + 1] - 1
                best = max(best, total)
        return best
