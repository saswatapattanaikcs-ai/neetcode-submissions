class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        checker = {}               
        for num in nums:
            if num in checker:
                checker[num] += 1
            else:
                checker[num] = 1
        for val in checker.values():
            if val > 1:
                return True
        return False