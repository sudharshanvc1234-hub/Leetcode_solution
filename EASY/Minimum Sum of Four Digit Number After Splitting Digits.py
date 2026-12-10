# Date: 10-12-2026
# Problem Number: 2160
# Problem Title: Minimum Sum of Four Digit Number After Splitting Digits
# LeetCode Link: https://leetcode.com/problems/minimum-sum-of-four-digit-number-after-splitting-digits/
# Difficulty: Easy
# Topic: Sorting , String
# Time Complexity: O(1)
# Space Complexity: O(1)


class Solution:
    def minimumSum(self, num: int) -> int:
        digits = sorted(str(num))

        num1 = int(digits[0] + digits[2])
        num2 = int(digits[1] + digits[3])

        return num1 + num2