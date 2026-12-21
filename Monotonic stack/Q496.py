class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        # Monotonic decreasing stack
        stack = []

        # Hash map for keeping the next greater element
        next_greater = {}

        for i in nums2:
            while stack and stack[-1] < i :
                next_greater[stack.pop()] = i

            stack.append(i)

        res = [-1] * len(nums1)

        for i in range(len(nums1)):
            if nums1[i] in next_greater:
                res[i] = next_greater[nums1[i]]

        return res
