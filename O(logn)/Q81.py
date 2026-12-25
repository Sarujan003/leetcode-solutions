class Solution:
    def search(self, nums: list[int], target: int) -> bool:
        # def is_sorted(l,r,nums):
        #     return nums[l] <= nums[r]

        # l = 0
        # r = len(nums) - 1

        # while l<=r:
        #     mid = (l+r)//2

        #     if nums[mid] == target:
        #         return True
            
        #     while l<len(nums) - 1 and nums[mid] == nums[l]:
        #         l += 1

        #     while r>0 and nums[mid] == nums[r]:
        #         r -= 1

        #     if l>r:
        #         break

        #     mid = (l+r)//2

        #     if nums[mid] == target:
        #         return True

        #     left = is_sorted(l,mid,nums)
        #     right = is_sorted(mid,r,nums)

        #     if left and right:
        #         if nums[mid] > target:
        #             r = mid - 1

        #         else:
        #             l = mid + 1

        #     elif not left and right:
        #         if nums[mid] > target:
        #             r = mid - 1

        #         else:
        #             if nums[r] < target:
        #                 r = mid - 1

        #             else:
        #                 l = mid + 1


        #     elif left and not right:
        #         if nums[mid] < target:
        #             l = mid + 1

        #         else:
        #             if nums[l] > target:
        #                 l = mid + 1

        #             else:
        #                 r = mid - 1

        # return False

        l = 0
        r = len(nums) - 1

        while l<=r:
            mid = (l+r)//2

            if nums[mid] == target:
                return True

            # There are 2 posibilities,
            # if take any of left side, it always increases then decreases
            # or just increases

            if nums[l] == nums[mid] == nums[r]:
                l += 1
                r -= 1
                continue

            elif nums[l] <= nums[mid]:
                # This is the case where the left half is sorted
                if nums[l] <= target <= nums[mid]:
                    r = mid - 1

                else:
                    l = mid + 1

            else:
                # If the left side is not sorted, right side is sorted
                if nums[mid] <= target <= nums[r]:
                    l = mid + 1

                else:
                    r = mid - 1

        return False