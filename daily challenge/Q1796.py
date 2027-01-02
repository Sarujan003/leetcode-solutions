class Solution:
    def secondHighest(self, s: str) -> int:
        first = None
        second = None

        for ch in s:
            c = ord(ch)

            if 48 <= c <= 57:
                ch = int(ch)

                if first == None or ch > first:
                    second = first
                    first = ch

                elif (second == None or ch > second) and first != ch:
                    second = ch

        if second or second == 0:
            return second

        return -1
