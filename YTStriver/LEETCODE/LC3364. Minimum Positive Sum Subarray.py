class Solution:
    def minimumSumSubarray(self, nums: list[int], l: int, r: int) -> int:
        n = len(nums)
        mini = float('inf')
        for i in range(n):
            s = 0
            for j in range(i,n):
                s += nums[j]
                length = j - i + 1
                if l <= length <= r and s > 0:
                    mini = min(mini,s)
        return mini if mini!=float('inf') else -1

nums = [3, -2, 1, 4]
l = 2
r = 3
print(Solution().minimumSumSubarray(nums, l, r))  # Output: 1