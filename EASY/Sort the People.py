# Date: 18-12-2026
# Problem Number: 2418
# Problem Title: Sort the People
# LeetCode Link: https://leetcode.com/problems/sort-the-people/description/
# Difficulty: Easy
# Topic: Array, String
# Time Complexity: O(N log N)
# Space Complexity: O(N)
class Solution:
    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:
        people = list(zip(heights, names))

        people.sort(reverse=True)

        result = []

        for height, name in people:
            result.append(name)

        return result