#while loop from 2 to len(nums)


### for loop for a window of the above while loop

class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        window_size= 0
        min_window_list = []

        while window_size < len(nums) - 1:
            

        # while window_size <= len(nums):
        #     for i in range(window_size,len(nums)+1):
        #         window = nums[i-1:i]
        #         if ((sum(window) == target) or (sum(window) > target)):
        #             min_window_list.append(len(window))
        #     window_size += 1

        # if min_window_list:
        #     return min(min_window_list)

        # return 0

if __name__ == "__main__":
    sl = Solution()
    target = 7
    nums = [2,3,1,2,4,3]
    ans = sl.minSubArrayLen(target,nums)
    print(ans)