class Solution:
    def findMin(self, nums: list[int]) -> int:
        l = 0
        r = len(nums) - 1

        while l<=r:
            mid = (l+r)//2

            if nums[mid] == nums[l] == nums[r]:
                l += 1
                r -= 1
                continue

            elif nums[l] <= nums[mid]:
                # left side is sorted
                if nums[l] >= nums[r]:
                    l = mid + 1

                else:
                    return nums[l]

            else:
                # right side is sorted
                r = mid

        return nums[mid]