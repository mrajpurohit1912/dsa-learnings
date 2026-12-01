
class Solution:
    def isMatch(self, s: str, p: str) -> bool:

        s_index = 0
        p_index = 0
        star_idx = -1
        s_tmp_index = -1

        while s_index < len(s):
            if p_index < len(p) and (s[s_index] == p[p_index] or  p[p_index] =="?"):
                p_index += 1 
                s_index += 1 

            if p_index < len(p) and p[p_index] == "*":
                star_idx = p_index
                s_tmp_index = s_index
                p_index +=1 

            elif star_idx == -1:
                return False

            else:
                p_index = star_idx + 1
                s_tmp_index += 1


        while p_index < len(p) and p[p_index] == "*":
            p_index += 1

        return p_index == len(p)

if __name__ == "__main__":
    sl = Solution()
    s = "aa"
    p = "*"
    ans = sl.isMatch(s,p)
    print(ans)