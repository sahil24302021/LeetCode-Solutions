# Two Sum

**Easy** · [LeetCode problem](https://leetcode.com/problems/two-sum/) · [Python solution](0001-two-sum.py)
[Personal review](reviews/0001-two-sum.md)

AI-assisted Python solution for the 2026-12-01 UTC challenge. Local tests: 14/14 passed.
Official LeetCode judge result is unknown.

## Algorithm

Hash Map One-Pass Search

We iterate through the list while maintaining a dictionary mapping each number to its index. For each number, we compute its complement (target - num). If the complement is already in our dictionary, we have found the two indices and immediately return them. Otherwise, we store the current number and its index in the dictionary and continue.

## Steps

1. Initialize an empty hash map 'seen' to store numbers and their indices.
2. Loop through the array 'nums' using enumerate to get both index 'i' and value 'num'.
3. Calculate the 'complement' as 'target - num'.
4. Check if the 'complement' exists in the 'seen' map.
5. If it exists, return the index stored in 'seen\\\[complement\\\]' along with the current index 'i'.
6. If not, add 'num' with its index 'i' to the 'seen' map and proceed to the next iteration.

## Complexity

- Time \*\*O(N) where N is the number of elements in nums, since dictionary lookups take O(1) average time.\*\*
- Space \*\*O(N) to store up to N elements in the hash map.\*\*

## Edge cases

- Negative numbers in the array
- Zeroes and mixed positive/negative targets
- Duplicate numbers forming the target (e.g. \\\[3, 3\\\], target 6)

## Alternative approach

A brute-force approach would use nested loops to check every possible pair of numbers. That would take O(N^2) time and O(1) space, which is less efficient than the hash map method.
