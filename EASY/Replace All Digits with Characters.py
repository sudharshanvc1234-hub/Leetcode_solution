# Date: 29-11-2026
# Problem Number: 1844
# Problem Title: Replace All Digits with Characters
# LeetCode Link: https://leetcode.com/problems/replace-all-digits-with-characters/description/
# Difficulty: Easy
# Topic: String
# Time Complexity: O(N)
# Space Complexity: O(N)
class Solution:
    def replaceDigits(self, s: str) -> str:
        result = ""
        for i in range(len(s)):
            if s[i].isdigit():
                val = ord(s[i-1]) + int(s[i])
                result += chr(val)
            else:
                result += s[i]

        return result