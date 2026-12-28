# Date: 28-12-2026
# Problem Number: 2778
# Problem Title: Sum of Squares of Special Elements 
# LeetCode Link: https://leetcode.com/problems/sum-of-squares-of-special-elements/
# Difficulty: Easy
# Topic: Array
# Time Complexity: O(N)
# Space Complexity: O(1)


class Solution:
    def sumOfSquares(self, nums: List[int]) -> int:
        total = 0
        n = len(nums)

        for i in range(1, n + 1):
            if n % i == 0:
                total += nums[i - 1] ** 2

        return total