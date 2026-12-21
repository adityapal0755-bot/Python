class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        even_count = 0
        for i in nums:
            digit_len = len(str(i))
            if digit_len%2==0:
                even_count += 1
        return even_count        
        