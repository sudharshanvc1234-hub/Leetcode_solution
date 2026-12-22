# Date: 22-12-2026
# Problem Number: 2586
# Problem Title: Count the Number of Vowel Strings in Range
# LeetCode Link: https://leetcode.com/problems/count-the-number-of-vowel-strings-in-range/description/
# Difficulty: Easy
# Topic: Array, String
# Time Complexity: O(N * K)
# Space Complexity: O(1)

class Solution:
    def vowelStrings(self, words: List[str], left: int, right: int) -> int:
        count = 0
        vowels = "aeiou"

        for i in range(left, right + 1):
            if words[i][0] in vowels and words[i][-1] in vowels:
                count += 1

        return count
