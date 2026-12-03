class Solution:
    def countSubstrings(self, s: str) -> int:
        res = 0

        def expand(left,right):
            res = 0

            while left >= 0 and right < len(s) and s[left] == s[right]:
                left = left - 1
                right = right + 1
                res += 1

            return res

        for i in range(len(s)):
            left = i
            right = i

            # check odd palindrome
            res += expand(i,i)

            # check even palindrome
            res += expand(i,i+1)


        

        return res
