class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        st = []
        next_greater = {}
        for num in nums2:
            while st and num > st[-1]:
                smaller = st.pop()
                next_greater[smaller] = num
            st.append(num)

        ans = []
        for num in nums1:
            if num in next_greater:
                ans.append(next_greater[num])
            else:
                ans.append(-1)
        return ans

# Example Usage
nums1 = [4, 1, 2]
nums2 = [1, 3, 4, 2]
print(Solution().nextGreaterElement(nums1, nums2))  # Output: [-1, 3, -1]