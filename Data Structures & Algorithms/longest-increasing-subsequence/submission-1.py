class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        dp = [1] * len(nums)

        for i in range(1, len(nums)):
            max_so_far = 0

            for j in range(i -1, -1, -1):
                if nums[j] < nums[i]:
                    max_so_far = max(max_so_far, 1 + dp[j])
                    dp[i] = max_so_far
        
        return max(dp)

        # TC = O(n^2)
        # SC = O(n)

            