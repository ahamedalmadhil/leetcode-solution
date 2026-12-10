from collections import Counter


class Solution:
    def frequencySort(self, s: str) -> str:
        counts = Counter(s)
        n = len(s)

        # buckets[freq] stores characters that appear `freq` times
        buckets: list[list[str]] = [[] for _ in range(n + 1)]
        for ch, freq in counts.items():
            buckets[freq].append(ch)

        result: list[str] = []
        for freq in range(n, 0, -1):
            for ch in buckets[freq]:
                result.append(ch * freq)

        return "".join(result)