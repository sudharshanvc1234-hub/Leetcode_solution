# Date: 03-12-2026
# Problem Number: 1913
# Problem Title: Maximum Product Difference Between Two Pairs
# LeetCode Link: https://leetcode.com/problems/maximum-product-difference-between-two-pairs/description/
# Difficulty: Easy
# Topic: Array, Sort
# Time Complexity: O(N log N)
# Space Complexity: O(N)


class Solution:
    def maxProductDifference(self, nums: list[int]) -> int:
        nums.sort()
        return (nums[-1] * nums[-2]) - (nums[0] * nums[1])