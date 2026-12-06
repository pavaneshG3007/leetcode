class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        adeline=[]
        for i in nums:
            adeline.append(i*i)
            adeline.sort()
        return adeline