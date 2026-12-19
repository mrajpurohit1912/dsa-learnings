# #if

import re
from collections import Counter

class Solution:
    def findRepeatedDnaSequences(self, s: str) :#-> list[str]
        window_size = 10

        start = 0
        end = len(s)
        allowed_list = {'A','C','G','T'}    

        dna_sequence_list= []

        

        while start <= (end-window_size):
            current_window = s[start:start+window_size]


            if all(char in allowed_list for char in current_window):
                dna_sequence_list.append(current_window)
            
            start += 1

        counter_list = Counter(dna_sequence_list)
        

        print([index for index, item in dict(counter_list).items() if item > 1])

if __name__ == "__main__":
    sl = Solution()
    #s = "AAAAACCCCCAAAAACCCCCCAAAAAGGGTTT"
    s = "AAAAAAAAAAAAA"
    #print(sl.findRepeatedDnaSequences(s))
    sl.findRepeatedDnaSequences(s)




# s = "AAAAACCCCCAAAAACCCCCCAAAAAGGGTTT"
# allowed = {'A','C','G','T'}
# print('ANS: ',set(s) - allowed)