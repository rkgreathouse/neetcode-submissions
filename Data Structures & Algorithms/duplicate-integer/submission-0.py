class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = Counter(nums)

        for num in nums:
            if seen[num] > 1:
                return True
                
        return False