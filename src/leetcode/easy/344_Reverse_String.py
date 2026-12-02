class Solution:
    def reverseString(self, s: list[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        def reverse(left,right):

            if left >= right:
                return 

            s[left],s[right] = s[right] ,s[left]

            reverse(left + 1,right-1)

        reverse(0,len(s) - 1)

        print(s)
if __name__ == "__main__":
    sl = Solution()
    s = ["h","e","l","l","o"]
    ans = sl.reverseString(s)
    print(ans)