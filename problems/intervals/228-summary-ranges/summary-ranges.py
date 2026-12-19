class Solution:
    def summaryRanges(self, nums: list[int]) -> list[str]:
        if not nums:
            return []
        start = nums[0]
        end = nums[0]
        result = []
        for num in nums[1:]:
            target = end + 1
            if num == target:
                end = num
                continue
            else:
                if start == end:
                    result.append(str(start))
                else:
                    rng = f"{start}->{end}"
                    result.append(rng)
                start = num
                end = num

        if start == end:
            result.append(str(start))
        else:
            rng = f"{start}->{end}"
            result.append(rng)

        return result
