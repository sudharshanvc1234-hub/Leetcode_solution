# Date: 23-12-2026
# Problem Number: 2609
# Problem Title: Find the Longest Balanced Substring of a Binary String
# LeetCode Link: https://leetcode.com/problems/find-the-longest-balanced-substring-of-a-binary-string/description/
# Difficulty: Easy
# Topic: loops,conditional statements
# Time Complexity: O(N)
# Space Complexity: O(1)
class Solution:
    def findTheLongestBalancedSubstring(self, s: str) -> int:
        max_length = 0
        zeros = 0
        ones = 0

        for i in range(len(s)):
            if s[i] == '0':
                if i == 0 or s[i - 1] == '1':
                    zeros = 0
                    ones = 0

                zeros += 1

            else:
                ones += 1
                max_length = max(max_length, 2 * min(zeros, ones))

        return max_length