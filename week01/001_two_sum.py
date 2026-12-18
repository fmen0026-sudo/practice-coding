"""
LeetCode 1. Two Sum
思路：两层循环枚举所有组合，检查是否等于 target。
时间复杂度：O(n^2)
空间复杂度：O(1)
"""


def two_sum(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]
    return []


if __name__ == "__main__":
    print(two_sum([2, 7, 11, 15], 9))
