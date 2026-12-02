class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> list[str]:
        word_set = set(wordDict)
        n = len(s)
        max_len = max((len(w) for w in word_set), default=0)
        memo: dict[int, list[str]] = {}

        def backtrack(start: int) -> list[str]:
            if start == n:
                return [""]
            if start in memo:
                return memo[start]

            sentences: list[str] = []
            upper = min(n, start + max_len)

            for end in range(start + 1, upper + 1):
                word = s[start:end]
                if word in word_set:
                    for suffix in backtrack(end):
                        if suffix:
                            sentences.append(f"{word} {suffix}")
                        else:
                            sentences.append(word)

            memo[start] = sentences
            return sentences

        return backtrack(0)