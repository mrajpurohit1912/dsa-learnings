#start by maintaining an window size of 2
# run a while loop that till the window size is less then size(nums)
# after going till the end of the array increase the window size
# and check both the conditions


import re


class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        # window_size = 2

        # start = 0
        # end = len(nums)

        # while window_size<end:
        #     while start < end-window_size:
        #         window = nums[start:end-window_size]

        #         if ((window[0] == window[-1]) & (abs(start - window_size))):
        #             return True
        #         start += 1
        # window_size += 1

        # return False 
 

        index_map = {}

        for current_index,value in enumerate(nums):
            
            if current_index in index_map and current_index - index_map[value] <= k:
                return True 

            index_map[value] = current_index
        return False

if __name__ == "__main__":
    sl = Solution()

    # nums = [1,2,3,1]
    # k = 3

    #nums = [1,0,1,1]
    #k = 1
    nums = [1,2,3,1,2,3]
    k = 2

    print(sl.containsNearbyDuplicate(nums,k))