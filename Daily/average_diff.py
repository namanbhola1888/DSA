class AverageDifference:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total = sum(nums)

        prefix_sum = 0
        mindiff = float('inf')
        result = 0

        for i in range(n):
            prefix_sum += nums[i]

            left_avg = prefix_sum // (i+1)
            right_sum = total - prefix_sum

            if i == n-1:
                right_avg = 0

            else:
                right_avg = right_sum // (n-i-1)

            diff = abs(left_avg - right_avg)

            if diff < mindiff:
                mindiff = diff
                result = i

        return result

    

nums = [2, 5, 3, 9, 5, 3]

obj = AverageDifference()
print(obj.minimumAverageDifference(nums))