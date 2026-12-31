class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)

        pf = [0]*n
        pf[0] = nums[0]
        for i in range(1,n):
            pf[i] = pf[i-1] + nums[i]
        
        sf = [0]*n
        sf[n-1] = nums[n-1]
        for i in range(n-2,-1,-1):
            sf[i] = sf[i+1] + nums[i]

        res_ind = 0
        mindiff = float('inf')
        for i in range(n):
            left = pf[i]//(i+1)
            right = 0 if i == n-1 else sf[i+1]//(n-i-1)
            diff = abs(left - right)
            if diff < mindiff:
                mindiff = diff
                res_ind = i
        return res_ind

# Example Output
nums = [2, 5, 3, 9, 5, 3]       # Output: 3
print(Solution().minimumAverageDifference(nums))