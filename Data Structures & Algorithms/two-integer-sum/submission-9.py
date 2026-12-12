class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        count = {}

        for i,num in enumerate(nums):
            diff = target - num
            if diff in count.keys() and count[diff] != i:
                return [count[diff], i]
            count[nums[i]] = i
        return []
