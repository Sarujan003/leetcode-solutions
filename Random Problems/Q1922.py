class Solution:
    def countGoodNumbers(self, n: int) -> int:
        
        even_indices = n // 2 + n % 2
        odd_indices = n // 2
        MOD = 10**9 + 7
        x = pow(4, odd_indices, MOD)
        y = pow(5, even_indices, MOD)

        return (x * y) % MOD