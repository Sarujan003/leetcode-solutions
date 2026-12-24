class Solution:
    def findMin(self, nums: list[int]) -> int:
        def is_sorted(l,r,nums):
            # if nums[l] <= nums[r]:
            #     return True

            # return False

            return nums[l] <= nums[r]

        # Modified Binary search
        def binary_search(l,r,nums):
            while l <= r:
                mid = (l+r)//2

                left_sorted = is_sorted(l,mid,nums)
                right_sorted = is_sorted(mid,r,nums)

                # If both sides are sorted, left side first element will be the minimum value
                if left_sorted and right_sorted:
                    return l
                
                # If the left side is only sorted
                # left side elements are continuesly increasing
                # right side decreases then increases
                # so there is a chance, the less value element is present in the right side
                elif left_sorted and not right_sorted:
                        l = mid + 1

                # if the right side is sorted, every element in the right side are greater than mid
                # so there is a chance, the less value is present in the left side
                # therefore move the right pointer to mid
                elif not left_sorted and right_sorted:
                    r = mid

        small_index = binary_search(0,len(nums)-1,nums)

        return nums[small_index]