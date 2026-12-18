class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        sum_full = 0
        for num in range(len(nums) + 1):
            sum_full += num
        return sum_full - sum(nums)