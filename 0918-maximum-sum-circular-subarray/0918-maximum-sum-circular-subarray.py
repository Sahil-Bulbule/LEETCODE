class Solution(object):
    def maxSubarraySumCircular(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        current_max = max_sum = nums[0]
        current_min = min_sum = nums[0]

        total = sum (nums)

        for i in range (1 , len(nums)) :

            current_max = max (current_max + nums[i] , nums[i])
            max_sum = max (max_sum , current_max)

            current_min = min (current_min + nums[i] , nums[i])
            min_sum = min (min_sum , current_min)

        if max_sum < 0 :
            return max_sum

        return max(max_sum , total - min_sum)
        