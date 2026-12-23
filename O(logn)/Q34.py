class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        # if len(nums) == 0:
        #     return [-1,-1]

        # res = [-1,-1]

        # def binary_search(l,r,nums):
        #     while l <= r:
        #         mid = (l+r)//2

        #         if nums[mid] > target:
        #             r = mid - 1

        #         elif nums[mid] < target:
        #             l = mid + 1

        #         else:
        #             return mid

        #     return -1

        # l = 0
        # r = len(nums) - 1
        # mid = binary_search(l,r,nums)

        # if mid == -1:
        #     return [-1,-1]

        # start = mid
        # new_mid = mid

        # while new_mid > -1:
        #     start = new_mid
        #     new_mid = binary_search(0,new_mid-1,nums)

        # end = mid
        # new_mid = mid

        # while new_mid > -1:
        #     end = new_mid
        #     new_mid = binary_search(new_mid+1,len(nums)-1,nums)

        # return [start,end]

        def find_bound(find_first: bool) -> int:
            l, r = 0, len(nums) - 1
            bound = -1

            while l <= r:
                mid = (l + r) // 2

                if nums[mid] > target:
                    r = mid - 1
                elif nums[mid] < target:
                    l = mid + 1
                else:
                    bound = mid
                    if find_first:
                        r = mid - 1  # Keep searching left
                    else:
                        l = mid + 1  # Keep searching right

            return bound

        start = find_bound(True)
        if start == -1:
            return [-1, -1]

        end = find_bound(False)
        return [start, end]
