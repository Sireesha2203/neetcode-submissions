class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n=len(nums)
        for i in range(n):
            for j in range(n):
                if target == nums[i]+nums[j] and i!=j :
                    return [i,j]



        # i,j=0,len(nums)-1 
        # while i<j :
        #     if nums[i]+nums[j] == target :
        #         return [i,j]
        #     elif nums[i]+nums[j]>target :
        #         j-=1 
        #     else:
        #         i+=1 
        # return [i,j]