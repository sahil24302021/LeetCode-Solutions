
# Two Sum

**Easy** · [LeetCode Problem](https://leetcode.com/problems/two-sum/) · [Python Solution](0001-two-sum.py)

[Personal Review](reviews/0001-two-sum.md)

## Approach

**Using Hash Map (Dictionary)**

I solved this problem using a Python dictionary. The idea is to store the numbers that we have already visited along with their indexes.

While going through the array, I check which number is needed to make the target sum. If that number is already in the dictionary, I return both indexes. Otherwise, I store the current number and move to the next one.

This way, I don't have to check every possible pair.

## Steps

1. First, I create an empty dictionary called `seen`.
2. I use `enumerate()` to get both the index and value from the array.
3. For each number, I calculate the required number using `target - num`.
4. Then I check if that number is already present in the dictionary.
5. If it is present, I return its index and the current index.
6. If it is not present, I store the current number and its index in the dictionary.

## Complexity

- **Time Complexity: O(N)** – We go through the array only once. Dictionary lookup takes O(1) time on average.
- **Space Complexity: O(N)** – We use a dictionary to store the numbers and their indexes.

## Edge Cases

I also considered a few cases:

- Array containing negative numbers.
- Array containing zeroes.
- Mix of positive and negative numbers.
- Duplicate numbers, for example `[3, 3]` with target `6`.

## Another Approach

We can also solve this problem using two nested loops. In that approach, we check every possible pair of numbers to see if their sum matches the target.

But this takes O(N²) time because we have to check multiple pairs. Using a dictionary is faster and more efficient, so I went with the hash map approach.
