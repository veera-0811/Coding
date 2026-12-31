class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        s = list(set(nums))
        s.sort(reverse = True)
        if len(s) < 3:
            return s[0]
        return s[2]

nums = [3, 2, 1]                # Output : 1
print(Solution().thirdMax(nums))