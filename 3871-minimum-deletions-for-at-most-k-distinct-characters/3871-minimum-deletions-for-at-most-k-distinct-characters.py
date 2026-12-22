from collections import Counter
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        counts  = Counter(s)
        counts = list(reversed(counts.most_common()))
        d = len(counts)-k
        add=0
        if d<=0:
            return 0
        else:
            add = sum(counts[i][1] for i in range(d))
        return add


        