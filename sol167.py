class Solution(object):
    def twoSum(self, numbers, target):

        # for i in range(len(numbers)):

            # required = target - numbers[i]

            # left = i+1
            # right = len(numbers)-1

            # while left<=right:

            #     mid = (left+right)//2

            #     if numbers[mid] == required:

            #         return [i+1, mid+1]

            #     elif numbers[mid]>required:

            #         right = mid-1

            #     else:
            #         left = mid+1


            left = 0
            right = len(numbers)-1

            while left<right:

                total = numbers[left]+numbers[right]

                if total == target:
                    return [left+1,right+1]

                elif total > target:
                    right-=1

                else:

                    left+=1 
