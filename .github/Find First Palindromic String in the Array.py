# Date: 07-12-2026
# Problem Number: 2108
# Problem Title: Find First Palindromic String in the Array
# LeetCode Link: https://leetcode.com/problems/find-first-palindromic-string-in-the-array/description/
# Difficulty: Easy
# Topic: Array, 2 pointers
# Time Complexity: O(N*K)
# Space Complexity: O(K)
class Solution:
    def firstPalindrome(self, words: List[str]) -> str:
        for word in words:
            if word == word[::-1]:
                return word

        return ""