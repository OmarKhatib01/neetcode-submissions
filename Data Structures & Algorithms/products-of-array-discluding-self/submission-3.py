class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = [1] * len(nums)

        prev = 1
        for i in range(len(nums)):
            n = nums[i]
            output[i] *= prev
            prev *= n

        prev = 1
        for i in range(len(nums)-1, -1, -1):
            n = nums[i]
            output[i] *= prev
            prev *= n
        return output
