# Date: 17-12-2026
# Problem Number: 2399
# Problem Title: Check Distances Between Same Letters
# LeetCode Link: https://leetcode.com/problems/check-distances-between-same-letters/description/
# Difficulty: Easy
# Topic: Array, String
# Time Complexity: O(N)
# Space Complexity: O(1)


class Solution:
    def checkDistances(self, s: str, distance: List[int]) -> bool:
        seen = {}

        for i in range(len(s)):
            ch = s[i]

            if ch in seen:
                actual = i - seen[ch] - 1
                expected = distance[ord(ch) - ord('a')]

                if actual != expected:
                    return False
            else:
                seen[ch] = i

        return True