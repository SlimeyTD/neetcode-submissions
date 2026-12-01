class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        nums.sort()


        majority = len(nums) / 2

        for i in range(len(nums)):
            counter = 0 

            for value in nums:
             if nums[i] == value:
                counter += 1
                if counter >= majority:
                    return nums[i]