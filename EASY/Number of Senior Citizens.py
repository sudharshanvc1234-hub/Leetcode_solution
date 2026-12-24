# Date: 24-12-2026
# Problem Number: 2678
# Problem Title: Number of Senior Citizens
# LeetCode Link: https://leetcode.com/problems/number-of-senior-citizens/description/
# Difficulty: Easy
# Topic: Array, String
# Time Complexity: O(N)
# Space Complexity: O(1)


class Solution:
    def countSeniors(self, details: List[str]) -> int:
        count = 0

        for person in details:
            age = int(person[11:13])

            if age > 60:
                count += 1

        return count