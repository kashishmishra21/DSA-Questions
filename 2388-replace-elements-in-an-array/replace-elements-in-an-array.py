class Solution:
    def arrayChange(self, nums, operations):
        mp = {num: i for i, num in enumerate(nums)}

        for old, new in operations:
            idx = mp[old]

            nums[idx] = new

            mp[new] = idx
            del mp[old]

        return nums 