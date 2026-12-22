from collections import defaultdict

class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        freq = defaultdict(int)
        for char in s:
            freq[char] += 1
        
        distinct_chars = len(freq)
        if distinct_chars <= k:
            return 0
        frequencies = sorted(freq.values())
        deletions = 0
        for i in range(distinct_chars - k):
            deletions += frequencies[i]
        
        return deletions