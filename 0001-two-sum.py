# https://leetcode.com/problems/two-sum/
# AI-generated Python practice solution.
# Locally validated; LeetCode acceptance unverified.

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], i]
            seen[num] = i
        return []
