class Solution(object):
    def findErrorNums(self, nums):
        n = len(nums)
        expected_sum = n * (n + 1) // 2
        actual_sum = sum(nums)
        unique_sum = sum(set(nums))
        
        return [actual_sum - unique_sum, expected_sum - unique_sum]