class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        """
        Brute force: TC - O(N^2), SC - O(1)
        Hashmap: TC - O(N), SC - O(N)
        Optimization - We just need a set
        """
        seen = set()

        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        
        return False