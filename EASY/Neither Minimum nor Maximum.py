# Date: 27-12-2026
# Problem Number: 2733
# Problem Title: Neither Minimum nor Maximum
# LeetCode Link: https://leetcode.com/problems/neither-minimum-nor-maximum/description/
# Difficulty: Easy
# Topic: Array, Sorting
# Time Complexity: O(N log N)
# Space Complexity: O(N)


class Solution:
    def findNonMinOrMax(self, nums: List[int]) -> int:
        if len(nums) < 3:
            return -1

        x = sorted(nums)
        return x[1]