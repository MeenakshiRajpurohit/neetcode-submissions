class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        res = 0
        nums.sort()

        curr, longest = nums[0], 0
        i = 0
        while i < len(nums):
            if curr != nums[i]:
                curr = nums[i]
                longest = 0
            while i < len(nums) and nums[i] == curr:
                 i = i + 1
            longest = longest + 1
            curr = curr + 1
            res = max(res, longest)
        return res

k = Solution()
p = k.longestConsecutive([1,2,4,5,6,8,9,0])
print(p)
        