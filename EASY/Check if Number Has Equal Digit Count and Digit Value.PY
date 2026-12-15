# Date: 15-12-2026
# Problem Number: 2283
# Problem Title: Check if Number Has Equal Digit Count and Digit Value
# LeetCode Link: https://leetcode.com/problems/check-if-number-has-equal-digit-count-and-digit-value/
# Difficulty: Easy
# Topic: String
# Time Complexity: O(N * N)
# Space Complexity: O(1)

class Solution:
    def digitCount(self, num: str) -> bool:
        for i in range(len(num)):
            count = num.count(str(i))

            if count != int(num[i]):
                return False

        return True
