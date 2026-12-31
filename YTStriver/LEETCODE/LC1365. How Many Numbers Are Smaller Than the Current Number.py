class Solution:
# Brute Force Approach             Time Complexity: O(n^2)  Space Complexity: O(1)
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        n = len(nums)
        res = []
        for i in range(n):
            c = 0
            for j in range(n):
                if nums[i] > nums[j]:
                    c += 1
            res.append(c)
        return res
# Optimised Approach -> Counting + sorting
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        n = len(nums)
        sorted_arr = sorted(nums)
        d = {}
        for i,num in enumerate(sorted_arr):
            if num not in d:
                d[num] = i
        
        res = []
        for num in nums:
            res.append(d[num])
        return res

# Even more Optimised -> Frequency array + Counting numbers
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        count = [0] * 101
        for num in nums:
            count[num] += 1
        for i in range(1, 101):
            count[i] += count[i - 1]

        res = []
        for num in nums:
            if num == 0:
                res.append(0)
            else:
                res.append(count[num - 1])
        return res

# Example usage:
nums = [8, 1, 2, 2, 3]                  # Output: [4,0,1,1,3]
print(Solution().smallerNumbersThanCurrent(nums))