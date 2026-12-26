# Date: 26-12-2026
# Problem Number: 2729
# Problem Title: Check if The Number is Fascinating
# LeetCode Link: https://leetcode.com/problems/check-if-the-number-is-fascinating/
# Difficulty: Easy
# Topic: hash table
# Time Complexity: O(1)
# Space Complexity: O(1)

class Solution:
    def isFascinating(self, n: int) -> bool:
        s = str(n) + str(n * 2) + str(n * 3)

        return len(s) == 9 and len(set(s)) == 9 and '0' not in s
