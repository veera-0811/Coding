class Solution:
    def countHomogenous(self, s: str) -> int:
        MOD = 10**9+7
        tot = streak = 0
        prev = ""
        for ch in s:
            if prev == ch:
                streak += 1
            else:
                streak = 1
                prev = ch
            tot = (tot + streak) % MOD
        return tot
    
# Example Usage
s = "abbcccaa"
print(Solution().countHomogenous(s))  # Output: 13