from typing import List

class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        slow = 0
        fast = 0

        while (slow<len(nums)) & (fast < len(nums)):
            if nums[fast] != 0:
                nums[slow],nums[fast] = nums[fast],nums[slow]
                slow +=1
                fast += 1
            elif nums[fast] == 0:
                fast += 1

        print(nums)
        
        


if __name__ == "__main__":
    sl = Solution()
    #nums = [0,1,0,3,12]
    #nums = [0]
    #nums = [1]
    nums =[1,0]
    sl.moveZeroes(nums)