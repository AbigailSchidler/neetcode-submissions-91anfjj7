class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod = 1
        count_zeros = 0
        for num in nums:
            if num == 0:
                count_zeros += 1
                if count_zeros >= 2:
                    return ([0] * len(nums))
            else:
                prod *= num
        
        output = [prod] * len(nums)
        if count_zeros == 1:
            for i in range(len(nums)):
                if nums[i] != 0:
                    output[i] = 0
        else:
            for i in range(len(nums)):
                output[i] //= nums[i]
        return output