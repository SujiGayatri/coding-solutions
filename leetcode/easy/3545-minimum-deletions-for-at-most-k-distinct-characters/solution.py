class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = {}

        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        distinct = len(freq)

        if distinct <= k:
            return 0

        counts = sorted(freq.values())

        return sum(counts[:distinct - k])
