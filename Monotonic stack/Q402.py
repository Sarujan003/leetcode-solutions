class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        stack = []

        if len(num) <= k:
            return "0"

        for i in num:

            while stack and int(stack[-1]) > int(i) and k>0:
                stack.pop()
                k = k - 1

            stack.append(i)

        if k > 0:
            stack = stack[:-k]

        res = "".join(stack).lstrip("0")

        return res if res else "0"