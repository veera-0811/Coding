# Hashmap + String Manipulation
class Solution:
    def numUniqueEmails(self, emails: list[str]) -> int:
        h = {}
        for email in emails:
            res = ""
            ind = email.find("@")
            for i in range(0,ind):
                if email[i] == ".":
                    continue
                elif email[i] == "+":
                    break
                else:
                    res += email[i]
            res += "@"
            res += email[ind+1:]
            h[res] = h.get(res,0)+1
        return len(h)

# Optimised Version
class Solution:
    def numUniqueEmails(self, emails: list[str]) -> int:
        unique = set()
        for email in emails:
            local, domain = email.split('@')
            local = local.split('+')[0]
            local = local.replace('.','')
            unique.add(local + '@' + domain)
        return len(unique)

# Example Usage
emails = ["test.email+alex@leetcode.com", "test.e.mail+bob.cathy@leetcode.com", "testemail+david@lee.tcode.com"]
print(Solution().numUniqueEmails(emails))  # Output: 2