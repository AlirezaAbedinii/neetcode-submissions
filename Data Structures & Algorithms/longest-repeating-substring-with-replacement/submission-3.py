from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        best = k
        end = 0
        freq = defaultdict(int)
        max_freq = 0
        n = len(s)
        j=0
        for i in range(n):

            while j < n:
                freq[s[j]] += 1
                max_freq = max(max_freq, freq[s[j]])
                if j-i+1 - max_freq > k:
                    j+=1
                    break
                else:
                    best = max(best, j - i+1)
                    j+=1
                
            freq[s[i]] -= 1
            max_freq = 0
        
        return best










