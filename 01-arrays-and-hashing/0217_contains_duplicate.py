# LeetCode #217: Contains Duplicate
# Approach: Set
# Time Complexity: O(n) expected
# Space Complexity: O(n)

class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        unique = set(nums)
        return len(unique) != len(nums)
