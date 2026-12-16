# Date: 16-12-2026
# Problem Number: 000
# Problem Title: First Letter to Appear Twice
# LeetCode Link: https://leetcode.com/problems/first-letter-to-appear-twice/description/
# Difficulty: Easy
# Topic: Hash Table, String
# Time Complexity: O(N)
# Space Complexity: O(1)


class Solution:
    def repeatedCharacter(self, s: str) -> str:
        seen = set()

        for ch in s:
            if ch in seen:
                return ch

            seen.add(ch)