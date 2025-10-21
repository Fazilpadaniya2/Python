class Solution:
    def threeSumClosest(self, nums: List[int], target: int) -> int:
        nums.sort()
        n = len(nums)
        nearest = nums[0] + nums[1] + nums[2]

        for i in range(n-2):
            l=i+1
            r = n-1
            
            while l<r:
                total = nums[i] + nums[l]+ nums[r]
                if(abs(total - target) < abs(nearest - target)):
                    nearest = total
                if total == target:
                    return target
                elif total < target:
                    l += 1
                else:  
                    r -= 1
                
        #the distance between twon number can be detrmined by the absolute value of them
        #three pointers again same as threeSum
        #remember to sort
        return nearest