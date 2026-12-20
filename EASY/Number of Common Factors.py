# Date: 20-12-2026
# Problem Number: 2427
# Problem Title: Number of Common Factors
# LeetCode Link: https://leetcode.com/problems/number-of-common-factors/description/
# Difficulty: Easy
# Topic: Loops
# Time Complexity: O(min(N,M))
# Space Complexity: O(1)
class Solution:
    def commonFactors(self, a: int, b: int) -> int:
        count = 0

        for i in range(1, min(a, b) + 1):
            if a % i == 0 and b % i == 0:
                count += 1

        return count