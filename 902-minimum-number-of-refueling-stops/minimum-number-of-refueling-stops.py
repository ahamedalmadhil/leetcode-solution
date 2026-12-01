import heapq


class Solution:
    def minRefuelStops(self, target: int, startFuel: int, stations: list[list[int]]) -> int:
        max_reach = startFuel
        stops = 0
        i = 0
        n = len(stations)
        max_heap: list[int] = []

        while max_reach < target:
            while i < n and stations[i][0] <= max_reach:
                heapq.heappush(max_heap, -stations[i][1])
                i += 1

            if not max_heap:
                return -1

            max_reach += -heapq.heappop(max_heap)
            stops += 1

        return stops