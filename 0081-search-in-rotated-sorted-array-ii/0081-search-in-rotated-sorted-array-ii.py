class Solution(object):
    def search(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: bool
        """
        n=len(nums)
        low=0
        hi=n-1
        while(low<=hi):
            mid=(low+hi)//2
            if nums[mid]==target:
                return True
            if (nums[low]==nums[mid] and nums[mid]==nums[hi]):
                low+=1
                hi-=1
                continue    

            elif nums[low]<=nums[mid]:
                if (nums[low]<=target and nums[mid]>=target):
                    hi=mid-1
                else:
                    low=mid+1    
            else:
                if (nums[mid]<=target and nums[hi]>=target):
                    low=mid+1
                else:
                    hi=mid-1
        return False              