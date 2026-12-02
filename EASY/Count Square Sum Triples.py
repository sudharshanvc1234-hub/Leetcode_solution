# Date: 02-12-2026
# Problem Number: 1925
# Problem Title: Count Square Sum Triples
# LeetCode Link: https://leetcode.com/problems/count-square-sum-triples/
# Difficulty: Easy
# Topic: Loops,Math
# Time Complexity: O(N*N)
# Space Complexity: O(N)


class Solution:
    def countTriples(self, n: int) -> int:
        count = 0

        squares = set(i * i for i in range(1, n + 1))

        for a in range(1, n + 1):
            for b in range(1, n + 1):
                if a * a + b * b in squares:
                    count += 1

        return count