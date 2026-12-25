# Date: 25-12-2026
# Problem Number: 2716
# Problem Title: Minimize String Length
# LeetCode Link: https://leetcode.com/problems/minimize-string-length/description/
# Difficulty: Easy
# Topic: String
# Time Complexity: O(N)
# Space Complexity: O(N)


class Solution:
    def minimizedStringLength(self, s: str) -> int:
        return len(set(s))