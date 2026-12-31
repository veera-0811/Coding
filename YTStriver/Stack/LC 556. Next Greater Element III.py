# Use same logic as next permutation problem in leetcode with the exception of two edge cases, if the number is already the largest possible number with those digits, return -1 and if the next greater number is larger than 2^31 - 1, return -1 as well.
class Solution:
    def nextGreaterElement(self, n: int) -> int:
        overflow = 2**31 - 1
        digits = list(str(n))
        m = len(digits)

        idx = -1
        for i in range(m-2,-1,-1):
            if digits[i] < digits[i+1]:
                idx = i
                break
        if idx == -1:
            return -1
        
        for i in range(m-1,idx,-1):
            if digits[i] > digits[idx]:
                digits[i],digits[idx] = digits[idx],digits[i]
                break
        
        l,r = idx+1,m-1
        while l < r:
            digits[l],digits[r] = digits[r],digits[l]
            l += 1
            r -= 1
        
        ans = int("".join(digits))
        return ans if ans <= overflow else -1

# Example Usage
n = 12
print(Solution().nextGreaterElement(n))  # Output: 21