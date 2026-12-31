class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        n = len(nums)
        st = []
        ans = [-1]*n
        for i in range(2*n):
            while st and nums[i%n] > nums[st[-1]]:
                ele = st.pop()
                ans[ele] = nums[i%n]
            st.append(i%n)
        return ans        

# Example Usage
nums = [1, 2, 1]
print(Solution().nextGreaterElements(nums))  # Output: [2, -1, 2]