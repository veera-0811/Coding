class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        res = [0]*n
        st = []
        for i in range(n):
            while st and temperatures[i] > temperatures[st[-1]]:
                res[st[-1]] = i - st[-1]
                st.pop()
            st.append(i)
        return res

# Both top and bottom soln are correct and alomost same, but bottom soln is more readable and easy to understand.

class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        n = len(temperatures)
        st = []
        ans = [0]*n
        for i in range(n):
            while st and temperatures[i] > temperatures[st[-1]]:
                temp = st.pop()
                ans[temp] = i - temp
            st.append(i)
        return ans

# Example Usage
temperatures = [73, 74, 75, 71, 69, 72, 76, 73]
print(Solution().dailyTemperatures(temperatures))  # Output: [1, 1, 4, 2, 1, 1, 0, 0]