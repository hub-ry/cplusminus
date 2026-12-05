class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        # g is the array of children
        # s is the array of cookeis

        g = sorted(g)
        s = sorted(s)
        children = len(g)
        j = 0

        for cookie in s:
            if j < children and cookie >= g[j]:
                j += 1

        return j