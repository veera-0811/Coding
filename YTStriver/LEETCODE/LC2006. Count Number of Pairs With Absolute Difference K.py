class Solution:
    def countKDifference(self, nums: list[int], k: int) -> int:
        n = len(nums)
        res = 0
        for i in range(n):
            for j in range(i+1,n):
                if abs(nums[i]-nums[j]) == k:
                    res += 1
        return res

nums = [1,2,2,1]
k = 1                   # Output: 4
print(Solution().countKDifference(nums, k))