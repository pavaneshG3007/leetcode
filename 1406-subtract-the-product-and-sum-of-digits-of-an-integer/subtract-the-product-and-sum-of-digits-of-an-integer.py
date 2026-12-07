class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        digits=str(n)
        product=1
        total=0
      
        for i in digits:
            product*=int(i)
            total+=int(i)
        return product -total