class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res=[]
        nums.sort()
        #sorting so it is easy to see what side of the array we live in if it's getting to big we need a smaller number and if it's too small we need a biggere

        n= len(nums)
        for i in range(n-2):
            #starting at i+1 bacause all the combinations you can do with i-1 are done so you don't need i to consider any i - xyz numbers cause they have already been tried
            left = i+1
            right = n-1

            #if there are duplicate numbers you don't need to do search for the same numbers again 
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            
            while(left<right):
               
               
                total = nums[left]+nums[right]+nums[i]

               
                if(total>0):
                    right-=1
                elif(total<0):
                    left+=1
                else:
                    t = [nums[i], nums[left], nums[right]]
                    res.append(t)
                    right-=1
                    left+=1
                    
                    
                    #don't work for the same number repeteadly
                    #skip if it's repeating until you get a new number
                    #remeber this is sorted array so all the same numbers are sideby side
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1

            
        return res
    

    #ket take aways:
    #whenever there is an array keep sort as an option
    #two pointers can always be helpful
    #HASHMAPS to make life easier