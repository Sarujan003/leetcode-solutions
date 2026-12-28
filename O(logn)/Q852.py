class Solution:
    def peakIndexInMountainArray(self, arr: list[int]) -> int:
        
        # O(n) time complexity
        # index = 0

        # for i in range(len(arr)):
        #     if arr[index] < arr[i]:
        #         index = i

        # return index

        l = 0
        r = len(arr) - 1

        while l <= r:
            mid = (l+r)//2

            if mid > 0 and mid < len(arr) - 1 and arr[mid-1] < arr[mid] > arr[mid+1]:
                return mid

            elif mid > 0 and mid < len(arr) - 1 and arr[mid-1] > arr[mid] > arr[mid+1]:
                r = mid

            elif mid > 0 and mid < len(arr) - 1 and arr[mid-1] < arr[mid] < arr[mid+1]:
                l = mid
        