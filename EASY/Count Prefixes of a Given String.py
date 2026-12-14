# Date: 14-12-2026
# Problem Number: 2255
# Problem Title: Count Prefixes of a Given String
# LeetCode Link: https://leetcode.com/problems/count-prefixes-of-a-given-string/
# Difficulty: Easy
# Topic: Array, String
# Time Complexity: O(N * K)
# Space Complexity: O(1)


class Solution:
    def countPrefixes(self, words: List[str], s: str) -> int:
        count = 0

        for word in words:
            if s.startswith(word):
                count += 1

        return count