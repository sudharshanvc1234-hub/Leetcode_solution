# Date: 09-12-2026
# Problem Number: 1576
# Problem Title: Replace Question Marks to Prevent Adjacent Duplicate Characters.
# LeetCode Link: https://leetcode.com/problems/replace-all-s-to-avoid-consecutive-repeating-characters/description/
# Difficulty: Easy
# Topic: String
# Time Complexity: O(N)
# Space Complexity: O(N)


class Solution:
    def modifyString(self, s: str) -> str:
        s = list(s)

        for i in range(len(s)):
            if s[i] == '?':
                for ch in 'abc':
                    if (i == 0 or s[i-1] != ch) and (i == len(s)-1 or s[i+1] != ch):
                        s[i] = ch
                        break

        return ''.join(s)