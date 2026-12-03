class Solution(object):
    def subarraySum(self, nums, k):

        prefix = 0
        count = 0
        prefix_map = {0:1}

        for i in range(len(nums)):

            prefix += nums[i]
            required = prefix - k

            if required in prefix_map:

                count += prefix_map[required]

            prefix_map[prefix] = prefix_map.get(prefix, 0) + 1

        return count