class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [1] * n

        # pass 1: store the product of everything to the left
        left = 1
        for i in range(n):
            res[i] = left
            left *= nums[i]

        # pass 2: multiply by the product of everything to the right
        right = 1
        for i in range(n - 1, -1, -1):
            res[i] *= right
            right *= nums[i]

        return res