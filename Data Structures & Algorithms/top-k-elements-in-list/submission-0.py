class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        i = 0
        while i < len(nums):
            num = nums[i]
            if num in counts:
                counts[num] = counts[num] + 1
            else:
                counts[num] = 1
            i = i + 1
        buckets = []
        idx = 0
        while idx <= len(nums):
            buckets.append([])
            idx = idx + 1
        for num in counts:
            freq = counts[num]
            buckets[freq].append(num)
        result = []
        freq = len(nums)
        while freq > 0 and len(result) < k:
          j = 0
          while j < len(buckets[freq]) and len(result) < k:
               result.append(buckets[freq][j])
               j = j + 1
          freq = freq - 1
        return result