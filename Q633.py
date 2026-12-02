class Solution:
    def judgeSquareSum(self, c: int) -> bool:
        i = 0
        j = int(c ** (1/2))

        while i <= j:
            square = i*i + j*j
            if square > c:
                j -= 1

            elif square < c:
                i += 1

            else:
                return True

        return False 