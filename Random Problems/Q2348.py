class Solution:
    def zeroFilledSubarray(self, nums: list[int]) -> int:
        # count = 0

        # sum_of_sub_arrays = 0

        # for n in nums:
        #     if n == 0:
        #         count += 1

        #     if n != 0 and count > 0:
        #         sub_arrays = count * (count + 1) // 2
        #         sum_of_sub_arrays += sub_arrays
        #         count = 0

        # if count > 0 :
        #     sub_arrays = count * (count + 1) // 2
        #     sum_of_sub_arrays += sub_arrays
        #     count = 0

        # return sum_of_sub_arrays

        count = 0
        total = 0

        for n in nums:
            if n == 0:
                count += 1

            else:
                total += count * (count + 1) // 2
                count = 0

        return total + count * (count + 1) // 2
