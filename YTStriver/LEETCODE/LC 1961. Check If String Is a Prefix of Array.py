# Method 1: Concatenate words and check if it matches the string
class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        prefix = ""
        for word in words:
            prefix += word
            if prefix == s:
                return True
            if len(prefix) > len(s):
                return False
        return False

# Two Pointer Approach
class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        i = 0
        n = len(s)

        for word in words:
            for ch in word:
                if i == n or s[i] != ch:
                    return False
                i += 1
            if i == n:
                return True

        return False

# Example Usage
s = "iloveleetcode"                                 # Output: True
words = ["i","love","leetcode","apples"]
print(Solution().isPrefixString(s, words))