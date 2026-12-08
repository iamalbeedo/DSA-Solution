class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        p_cur = 0
        n = len(nums)
        total = sum(nums)
        res = float('inf')
        idx = -1

        for i, num in enumerate(nums):
            p_cur += num

            if i == n-1:
                rest = 0
            else:
                rest = (total-p_cur) // (n-i-1)

            avg_diff = abs(p_cur//(i+1) - rest)
            
            if avg_diff < res:
                res = avg_diff
                idx = i

            if res == 0:
                return idx
            
        return idx