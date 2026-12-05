# Date: 05-12-2026
# Problem Number: 1614
# Problem Title: Maximum Nesting Depth of the Parentheses
# LeetCode Link: https://leetcode.com/problems/maximum-nesting-depth-of-the-parentheses/description/
# Difficulty: Easy
# Topic: String
# Time Complexity: O(N)
# Space Complexity: O(1)

class Solution:
    def maxDepth(self, s: str) -> int:
        count = 0
        maximum = 0

        for ch in s:
            if ch == '(':
                count += 1
                maximum = max(maximum, count)

            elif ch == ')':
                count -= 1

        return maximum