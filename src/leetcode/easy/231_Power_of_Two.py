class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        
        if n == 1:
            return True

        while n > 0:
            if n // 2 == 2:
                return True
            
            n -= 1
        return False

    

if __name__ == "__main__":
    sl = Solution()
    n = 3
    ans = sl.isPowerOfTwo(n)
    print(ans)