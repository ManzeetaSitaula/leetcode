"""
LeetCode 1: Two Sum
https://leetcode.com/problems/two-sum/

Difficulty:
Easy

Primary Topic:
Hashing

Other Topic:
Arrays

Problem Summary:
Given an integer array `nums` and an integer `target`, return the
indices of two distinct elements whose values add up to `target`.

Approach:
Use a dictionary to store each number already visited and its index.

For each number:
1. Calculate the complement needed to reach the target:
       complement = target - number
2. Check whether that complement was seen earlier.
3. If it was, return its stored index and the current index.
4. Otherwise, store the current number and index.

Why This Works:
When processing the current number, the dictionary contains only
previously visited elements. Therefore, when its complement is found,
the two returned indices are automatically different.

Time Complexity:
O(n), because the array is traversed once.

Space Complexity:
O(n), because the dictionary may store up to n elements.

Why not brute force?
Brute force would use two loops:
for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
That takes O(n²) time. Your hash-map solution takes O(n), so it is better.
"""


class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        """Return the indices of two numbers whose sum equals target."""

        seen: dict[int, int] = {}

        for index, number in enumerate(nums):
            complement = target - number

            if complement in seen:
                return [seen[complement], index]

            seen[number] = index

        # The problem guarantees exactly one valid solution.
        return []