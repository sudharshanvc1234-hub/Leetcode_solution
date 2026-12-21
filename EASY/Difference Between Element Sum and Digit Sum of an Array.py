# Date: 21-12-2026
# Problem Number: 2535
# Problem Title: Difference Between Element Sum and Digit Sum of an Array
# LeetCode Link: https://leetcode.com/problems/difference-between-element-sum-and-digit-sum-of-an-array/description/
# Difficulty: Easy
# Topic: abs(),Array
# Time Complexity: O(N * D)
# Space Complexity: O(1)


class Solution:
    def differenceOfSum(self, nums: List[int]) -> int:
        element_sum = sum(nums)
        digit_sum = 0

        for num in nums:
            while num > 0:
                digit_sum += num % 10
                num //= 10

        return abs(element_sum - digit_sum)