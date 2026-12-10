class Solution(object):
    def arrayChange(self, nums, operations):

        mp = {}

        for i in range(len(nums)):
            mp[nums[i]] = i

        for old, new in operations:
            idx = mp[old]

            nums[idx] = new

            del mp[old]
            mp[new] = idx

        return nums