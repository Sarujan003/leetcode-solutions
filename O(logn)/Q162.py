class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        l = 0
        r = len(nums) - 1

        while l <= r:
            mid = (l+r)//2

            # check the leftside
            if mid > 0 and nums[mid-1] > nums[mid]:
                r = mid - 1

            # check right side
            elif mid < len(nums) - 1 and nums[mid+1] > nums[mid]:
                l = mid + 1

            else:
                return mid