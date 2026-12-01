class Solution:
    def deleteAndEarn(self, nums: List[int]) -> int:
        total = [0] * (max(nums) + 1)
        for x in nums:
            total[x] += x

        take, skip = 0, 0
        for v in total:
            take, skip = skip + v, max(take, skip)
        return max(take, skip)
