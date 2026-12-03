class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        curr_min_sum = 0
        curr_max_sum = 0
        max_sum = nums[0]
        min_sum = nums[0]
        total_sum = 0

        for n in nums:
            total_sum += n
            curr_max_sum = max(curr_max_sum, 0) + n
            curr_min_sum = min(curr_min_sum, 0) + n
            max_sum = max(max_sum, curr_max_sum)
            min_sum = min(min_sum, curr_min_sum)
        
        if total_sum == min_sum:
            return max_sum

        return max(max_sum, total_sum - min_sum)