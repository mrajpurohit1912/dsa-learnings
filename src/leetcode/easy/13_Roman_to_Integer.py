# maintain a dictionary
# if I placed before V (5) and X  then consider
# IF X can be placed before L(50) and C(100)
# if C can be placed before D(500) and M(1000) to make
#  split the array by space
# iterate throught one of them and keep adding in counter variable


# its time complexity is O(n) as we are just iterating through the each element in the list
# its space complexity is O(n**2) as we are storing the orinal string in s variable and split by into a list
class Solution:
    def romanToInt(self, s: str) -> int:
        if not s:
            return 0
        roman_values = {
            "I": 1,
            "IV":4,
            "V": 5,
            "IX":9,
            "X": 10,
            "XL":40,
            "L": 50,
            "XC":90,
            "C": 100,
            "CD":400,
            "D": 500,
            "CM":900,
            "M": 1000
        }

        s_split = list(s)


        ans = 0
        previous = s_split[0]
        for i in s_split:
            if previous + i == "IV" or previous + i == "IX":
                ans -= roman_values[previous]
                ans +=  roman_values[previous + i]
                previous = i
            elif previous + i == "XL" or previous + i == "XC":
                ans -= roman_values[previous]
                ans +=  roman_values[previous + i]
                previous = i
            elif previous + i == "CD" or previous + i == "CM":
                ans -= roman_values[previous]
                ans +=  roman_values[previous + i]
                previous = i
            else:
                ans += roman_values[ i]
                previous = i

        return ans

if __name__ == "__main__":
    sl = Solution()
    #s = "III"
    #s = "LVIII"
    s = "MCMXCIV"
    ans = sl.romanToInt(s)
    print(ans)

