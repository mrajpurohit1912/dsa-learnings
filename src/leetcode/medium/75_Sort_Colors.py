
class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        # for i in range(len(nums)):
        #     swapped = False
        #     for j in range(i+1,len(nums)):
        #         if nums[i] > nums[j]:
        #             nums[i],nums[j] = nums[j],nums[i]
        #             swapped = True
        # print(nums)

        zero_counter = 0
        one_counter = 0
        two_counter = 0

        for num in nums:
            if num == 0:
                zero_counter += 1
            elif num == 1:
                one_counter += 1
            elif num == 2:
                two_counter += 1

        index = 0

        for _ in range(zero_counter):
            nums[index] = 0
            index += 1
        
        for _ in range(one_counter):
            nums[index] = 1
            index += 1
        
        for _ in range(two_counter):
            nums[index] = 2
            index += 1

        print(nums)


if __name__ == "__main__":
    sl = Solution()
    #nums = [2, 0, 2, 1, 1, 0]
    nums = [2,0,1]
    sl.sortColors(nums)