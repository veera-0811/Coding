class Solution:
    def arithmeticTriplets(self, nums: list[int], diff: int) -> int:
        n = len(nums)
        d = {}
        for i in range(n-2):
            for j in range(i+1,n-1):
                for k in range(j+1,n):
                    if nums[j] - nums[i] == diff and nums[k] - nums[j] == diff:
                        d[(i,j,k)] = d.get((i,j,k),0)+1
        return len(d)

# Example Usage
nums = [0, 1, 4, 6, 7, 10]              # Output: 2
diff = 3
print(Solution().arithmeticTriplets(nums, diff))