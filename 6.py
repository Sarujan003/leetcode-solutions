class Solution:
    def convert(self, s: str, numRows: int) -> str:

        if numRows == 1:
            return s
        
        rows = [[] for i in range(numRows)]

        row = 0
        direction = 1
        for ch in s:
            rows[row].append(ch)
            row += direction

            if row == numRows - 1:
                direction = -1

            if row == 0:
                direction = 1

        res = ""

        for r in rows:
            res += "".join(r)

        return res

