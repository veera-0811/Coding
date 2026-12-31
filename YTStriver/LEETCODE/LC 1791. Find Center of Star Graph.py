# Optimised Solution
class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        return edges[0][1] if edges[0][1] in edges[1] else edges[0][0]

# My Solution
class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        deg = {}
        for edge in edges:
            deg[edge[0]] = deg.get(edge[0],0)+1
            deg[edge[1]] = deg.get(edge[1],0)+1

        for node,cnt in deg.items():
            if cnt == len(edges):
                return node
        return -1

# Example Usage
edges = [[1,2],[2,3],[4,2]]
print(Solution().findCenter(edges))  # Output: 2