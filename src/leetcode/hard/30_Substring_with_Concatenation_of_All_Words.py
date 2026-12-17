# calculate permutaion and combination of al the words in combined_words
# then run a loop to check the occurence and store the index

from turtle import pos
from typing import Any, List


class Solution:
    def findSubstring(self, s: str, words: List[str]) :#-> List[int]
        combined_words = []    
        for i in range(len(words)):
            for j in range(len(words)):
                if words[i] != words[j]:
                    combined_words.append(words[i] + words[j])
        print(combined_words)
        response_list: list[str] = []  
        for each_combi in combined_words:
            print(each_combi)
            position = s.find(each_combi)
            if position != -1:
                response_list.append(position)


if __name__ == "__main__":
    sl = Solution()
    s = "barfoothefoobarman", 
    words = ["foo","bar"]
    # s = "barfoofoobarthefoobarman"
    # words = ["bar","foo","the"]

    response = sl.findSubstring(s,words)
    print(response)