class Solution:
    def checkString(self, s: str) -> bool:
        if "ba" in s:
            return False
        return True

    def checkString1(self, s: str) -> bool:
        i = 0
        for ch in s:
            if ch == 'b':
                break
            i += 1
        
        while i < len(s):
            if s[i] == 'a':
                return False
            i += 1
        return True

s = "aaabbb"                # Output: true
print(Solution().checkString(s))