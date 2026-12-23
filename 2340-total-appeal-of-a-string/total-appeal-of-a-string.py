class Solution:
    def appealSum(self, s):
        total_appeal = 0
        current_appeal = 0
        last_seen = {}

        for i, char in enumerate(s):
           
            current_appeal += i - last_seen.get(char, -1)
            total_appeal += current_appeal
            last_seen[char] = i

        return total_appeal
