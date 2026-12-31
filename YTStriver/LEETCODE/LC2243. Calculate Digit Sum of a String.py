class Solution:
    def digitSum(self, s: str, k: int) -> str:
        while len(s) > k:
            l = []
            c = 0
            for i in range(len(s)):
                c += int(s[i])
                if (i+1)%k == 0 or i == len(s)-1:
                    l.append(str(c))
                    c = 0
            s = ''.join(l)
        return s

s = "11111222223"                   # Output: "135"
k = 3
print(Solution().digitSum(s, k))