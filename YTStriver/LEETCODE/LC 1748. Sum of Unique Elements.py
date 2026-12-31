from collections import Counter
class Solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        d = Counter(nums)
        res = 0
        for num in nums:
            if d[num] == 1:
                res += num
        return res

# Example Usage
nums = [1, 2, 3, 2]              # Output: 4
print(Solution().sumOfUnique(nums))