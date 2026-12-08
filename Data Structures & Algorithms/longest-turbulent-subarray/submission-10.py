class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        if len(arr) == 1: return 1

        expected_sign = ""
        l = 0
        max_length = 0

        expect_more = arr[0] < arr[1]

        for r in range(1, len(arr)):
            if arr[r-1] < arr[r] and expect_more:
                expect_more = False
            elif arr[r-1] > arr[r] and not expect_more:
                expect_more = True
            else:
                if arr[r-1] == arr[r]:
                    l = r
                else:
                    expect_more = not (arr[r-1] < arr[r])
                    l = r-1

            max_length = max(max_length, r-l+1)
        
        

        return max_length
            
            