# Date: 30-11-2026
# Problem Number: 1812
# Problem Title: Determine Color of a Chessboard Square
# LeetCode Link: https://leetcode.com/problems/determine-color-of-a-chessboard-square/description/
# Difficulty: Easy
# Topic: Math, String
# Time Complexity: O(1)
# Space Complexity: O(1)


class Solution:
    def squareIsWhite(self, coordinates: str) -> bool:
        col=ord(coordinates[0])-ord('a')
        row=int(coordinates[1])
        if (col+row)%2 == 0:
            return True
        else:
            return False