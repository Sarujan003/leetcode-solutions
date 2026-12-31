class Solution:
    def sortArray(self, nums: list[int]) -> list[int]:
        def merge(a,b):
            n = len(a)
            m = len(b)

            i = 0
            j = 0

            res = []

            while i < n and j < m:
                if a[i] < b[j]:
                    res.append(a[i])
                    i += 1

                else:
                    res.append(b[j])
                    j += 1

            if i < n:
                res.extend(a[i:])

            if j < m:
                res.extend(b[j:])

            return res

        def merge_sort(nums):
            if len(nums) <= 1:
                return nums

            mid = len(nums) // 2
            left = merge_sort(nums[:mid])
            right = merge_sort(nums[mid:])

            return merge(left,right)

        return merge_sort(nums)
