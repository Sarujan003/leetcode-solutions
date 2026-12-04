class Solution:
    def minimumSteps(self, s: str) -> int:
        # left = -1

        # swaps = 0

        # n = len(s)

        # if len(s) == 1:
        #     return 0

        # while left+1 < n and s[left+1] == '0':
        #         left += 1

        # if left == n - 1:
        #     return 0

        # right = left

        # while right+1 < n and s[right+1] != '0':
        #     right += 1

        # if right == n - 1:
        #     return 0

        # # Now left is poiting the index of the 1 and right is pointing the index of zero 
        # left = left + 1
        # right = right + 1

        # while right  < n:
        #     swaps += right - left

        #     while right+1 < n and s[right+1] != '0':
        #       right += 1

        #     right += 1
        #     left += 1


        # return swaps

        swaps = 0
        ones = 0

        for char in s:
            if char == '1':
                ones += 1

            else:
                swaps += ones

        return swaps


