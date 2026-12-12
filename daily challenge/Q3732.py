class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # for i in range(len(nums)):
        #     nums[i] = abs(nums[i])


        # nums.sort()

        # nums[-3] = 10**5

        # return nums[-3] * nums[-2] * nums[-1]

        f,s,t = None, None, None

        for i in nums:
            i = abs(i)
            if f == None or i > f:
                t = s
                s = f
                f = i

            elif s == None or i > s:
                t = s
                s = i

            elif t == None or i > t:
                t = i

        t = 10**5

        return f*s*t