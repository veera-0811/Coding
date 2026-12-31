class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        return len(set(sentence)) == 26

# Example Usage
sentence = "thequickbrownfoxjumpsoverthelazydog"            # output: true
print(Solution().checkIfPangram(sentence))
sentence = "leetcode"                                       # Output: false
print(Solution().checkIfPangram(sentence))
