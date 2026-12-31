class Solution:
# Brute Force Approach                  Time Complexity: O(n1*n2)  Space Complexity: O(1)
    def findTheDistanceValue(self, arr1: list[int], arr2: list[int], d: int) -> int:
        n1,n2 = len(arr1),len(arr2)
        c = 0
        for i in range(n1):
            b = True
            for j in range(n2):
                if abs(arr1[i]-arr2[j]) <= d:
                    b = False
                    break
            if b:
                c += 1
        return c
# Optimal Approach -> Binary Search Sort arr2 and use binary search to find the closest element to arr1[i]. If the closest element is within distance d, we can skip that element. Otherwise, we can count it as a valid distance value.
# Time Complexity: O(n1*log(n2))  Space Complexity: O(1)
    def findTheDistanceValue1(self, arr1: list[int], arr2: list[int], d: int) -> int:
        arr2.sort()
        c = 0
        n = len(arr2)
        for num in arr1:
            l, r = 0, n
            while l < r:
                mid = (l + r) // 2
                if arr2[mid] < num:
                    l = mid + 1
                else:
                    r = mid

            if l < n and arr2[l] - num <= d:
                continue
            if l > 0 and num - arr2[l - 1] <= d:
                continue
            c += 1
        return c

# Example usage:
arr1 = [4, 5, 8]
arr2 = [10, 9, 1, 8]
d = 2
print(Solution().findTheDistanceValue(arr1, arr2, d))  # Output: 2