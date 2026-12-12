# Date: 12-12-2026
# Problem Number: 2185
# Problem Title: Counting Words With a Given Prefix
# LeetCode Link: https://leetcode.com/problems/counting-words-with-a-given-prefix/
# Difficulty: Easy
# Topic: Array, String
# Time Complexity: O(N * K)
# Space Complexity: O(1)


class Solution:
    def prefixCount(self, words: List[str], pref: str) -> int:
        count = 0

        for word in words:
            if word.startswith(pref):
                count += 1

        return count