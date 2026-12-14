class Solution:
    def trap(self, height: List[int]) -> int:
        left, right = 0, len(height) - 1 # 2 pointers moving
        left_max, right_max = height[left], height[right] # max height on each side
        count = 0 # water trapped
        while left < right:
            if left_max < right_max:
                left += 1
                if height[left] >= left_max:
                    left_max = height[left]
                else:
                    count += left_max - height[left]
            else:
                right -= 1
                if height[right] >= right_max:
                    right_max = height[right]
                else:
                    count += right_max - height[right]

        return count