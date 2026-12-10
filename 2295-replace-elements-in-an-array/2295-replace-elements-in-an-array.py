class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        pos = [0] * 1_000_001
        for i, v in enumerate(nums):
            pos[v] = i
        for old, new in operations:
            i = pos[old]
            nums[i] = new
            pos[new] = i
        return nums