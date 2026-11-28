# Date: 28-11-2026
# Problem Number: 1528
# Problem Title: Shuffle String
# LeetCode Link: https://leetcode.com/problems/shuffle-string/description/
# Difficulty: Easy
# Topic: Array, String
# Time Complexity: O(N)
# Space Complexity: O(N)
class Solution:
    def restoreString(self, s: str, indices: list[int]) -> str:
        result = [""] * len(s)

        for i in range(len(s)):
            result[indices[i]] = s[i]

        return "".join(result)