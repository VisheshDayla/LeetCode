class Solution:
    def smallestEvenMultiple(self, n: int) -> int:
        # k = max(n,2)
        if n%2 == 0 :
            return n 
        else :
            return 2*n


        