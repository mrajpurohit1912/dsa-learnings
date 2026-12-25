
class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        for i in range(len(nums)):
            swapped = False
            for j in range(i+1,len(nums)):
                if nums[i] > nums[j]:
                    nums[i],nums[j] = nums[j],nums[i]
                    swapped = True
        print(nums)


             

if __name__ == "__main__":
    sl = Solution()
    #nums = [2, 0, 2, 1, 1, 0]
    nums = [2,0,1]
    sl.sortColors(nums)