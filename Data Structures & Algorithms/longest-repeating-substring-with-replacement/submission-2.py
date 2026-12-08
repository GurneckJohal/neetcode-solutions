class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts = defaultdict(int)
        longest = 0

        l = 0

        for r, char in enumerate(s):
            counts[char] += 1
            max_count = -1
            for letter, count in counts.items():
                if count > max_count:
                    max_count = count
            while r - l + 1 - max_count > k:
                counts[s[l]] -= 1
                l += 1
                for letter, count in counts.items():
                    if count > max_count:
                        max_count = count
            longest = max(longest, r - l + 1)
            
        return longest