# Date: 01-12-2026
# Problem Number: 1684
# Problem Title: Count the Number of Consistent Strings
# LeetCode Link: https://leetcode.com/problems/count-the-number-of-consistent-strings/description/
# Difficulty: Easy
# Topic: Array, String
# Time Complexity: O(M + N)
# Space Complexity: O(M)


#M = length of allowed
#N = total number of characters across all words

class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        allowed_set = set(allowed)
        count = 0 
        for word in words:
            if all(ch in allowed_set for ch in word):
                count +=1
        return count