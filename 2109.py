class Solution:
    def addSpaces(self, s: str, spaces: list[int]) -> str:
        stack = []
        curr = 0
        for r in spaces:
            stack.append(s[curr:r])
            curr = r

        return " ".join(stack) + " " + s[curr:]