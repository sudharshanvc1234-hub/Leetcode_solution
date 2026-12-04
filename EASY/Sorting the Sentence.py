# Date: 04-12-2026
# Problem Number: 1859
# Problem Title: Sorting the Sentence
# LeetCode Link: https://leetcode.com/problems/slug/
# Difficulty: Easy
# Topic: Array, String
# Time Complexity: O(N)
# Space Complexity: O(1)
class Solution:
    def sortSentence(self, s: str) -> str:
        words = s.split()
        result = [""] * len(words)

        for word in words:
            position = int(word[-1])
            actual_word = word[:-1]

            result[position - 1] = actual_word

        return " ".join(result)       