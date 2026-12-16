class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n=len(nums)
        pref=[nums[0]]
        for i in range(1,n):
            pref.append(nums[i]*pref[i-1])
        suf=[nums[n-1]]
        for i in range(n-2,-1,-1):
            suf.append(nums[i]*suf[n-i-2])
        suf=suf[::-1]
        ans=[suf[1]]
        for i in range(1,n-1):
            ans.append(pref[i-1]*suf[i+1])
        ans.append(pref[n-2])
        return ans 

