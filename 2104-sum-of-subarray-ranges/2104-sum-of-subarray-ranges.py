class Solution(object):
    def subArrayRanges(self, nums):
        n = len(nums)
        
        def sum_subarray_max():
            stack = []
            total = 0
            for i in range(n + 1):
                cur = float('inf') if i == n else nums[i]
                while stack and nums[stack[-1]] <= cur:
                    mid = stack.pop()
                    left = stack[-1] if stack else -1
                    total += nums[mid] * (mid - left) * (i - mid)
                stack.append(i)
            return total

        def sum_subarray_min():
            stack = []
            total = 0
            for i in range(n + 1):
                cur = float('-inf') if i == n else nums[i]
                while stack and nums[stack[-1]] >= cur:
                    mid = stack.pop()
                    left = stack[-1] if stack else -1
                    total += nums[mid] * (mid - left) * (i - mid)
                stack.append(i)
            return total

        return sum_subarray_max() - sum_subarray_min()