class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        l = 0
        curr_avg = 0
        count = 0
        for r in range(len(arr)):
            curr_avg += arr[r] / k
            if r - l + 1 > k:
                curr_avg -= arr[l] / k
                l += 1
            if not r - l + 1 < k:
                count += 1 if curr_avg >= threshold else 0
        return count