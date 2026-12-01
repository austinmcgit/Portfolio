#Austins Algorithms

class algos():
    def permute(self, nums) -> list[list[int]]:
        n = len(nums)
        ans=[]

        def conquer(nums: list, perm: list) -> None:
            if len(perm)==n:
                ans.append(perm)
            else:
                for num in nums:
                    if num not in perm:
                        conquer(nums, perm+[num])
                        
        #conquer(nums, [])
        #return ans

        def divide(test:list, l:list) -> None:
            m = len(l)
            if m==1:
                nums = test[:]
                conquer(nums, l)
            else:
                sep = m//2
                divide(test, l[:sep])
                divide(test, l[sep:])
        
        divide(nums, nums)
        print(ans)
        return ans

a = algos()
test = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16]
test2 = [1,2,3,4]
a.permute(test2)


