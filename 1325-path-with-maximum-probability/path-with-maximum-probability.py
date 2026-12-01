from collections import defaultdict
import heapq


class Solution:
    def maxProbability(
        self,
        n: int,
        edges: list[list[int]],
        succProb: list[float],
        start_node: int,
        end_node: int,
    ) -> float:
        graph = defaultdict(list)
        for (u, v), prob in zip(edges, succProb):
            graph[u].append((v, prob))
            graph[v].append((u, prob))

        best = [0.0] * n
        best[start_node] = 1.0
        heap = [(-1.0, start_node)]

        while heap:
            neg_prob, node = heapq.heappop(heap)
            cur_prob = -neg_prob

            if node == end_node:
                return cur_prob

            if cur_prob < best[node]:
                continue

            for nxt, edge_prob in graph[node]:
                new_prob = cur_prob * edge_prob
                if new_prob > best[nxt]:
                    best[nxt] = new_prob
                    heapq.heappush(heap, (-new_prob, nxt))

        return 0.0