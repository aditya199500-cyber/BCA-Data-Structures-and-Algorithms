"""Smart Courier Planner | Aditya Shrivastava | Roll No. 2501201003"""
from dataclasses import dataclass
import heapq
import sys

INF = float('inf')

@dataclass
class Parcel:
    pid: str
    node: int
    weight: int
    priority: int
    deadline: int

    @property
    def value(self):
        return self.priority * 10 + max(0, 24 - self.deadline)

class Graph:
    def __init__(self, size):
        self.size = size
        self.adj = [[] for _ in range(size)]

    def add_road(self, u, v, km):
        if not (0 <= u < self.size and 0 <= v < self.size):
            raise ValueError('Road endpoint outside graph')
        if u == v or km < 0:
            raise ValueError('Road must connect two nodes with non-negative distance')
        self.adj[u].append((v, km))
        self.adj[v].append((u, km))

def merge_sort(items, key=lambda x: x):
    if len(items) <= 1:
        return items[:]
    mid = len(items) // 2
    left, right = merge_sort(items[:mid], key), merge_sort(items[mid:], key)
    result, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    return result + left[i:] + right[j:]

def knapsack(parcels, capacity):
    if capacity < 0:
        raise ValueError('Capacity cannot be negative')
    n = len(parcels)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i, parcel in enumerate(parcels, 1):
        for cap in range(capacity + 1):
            dp[i][cap] = dp[i-1][cap]
            if parcel.weight <= cap:
                dp[i][cap] = max(dp[i][cap], dp[i-1][cap-parcel.weight] + parcel.value)
    chosen, cap = [], capacity
    for i in range(n, 0, -1):
        if dp[i][cap] != dp[i-1][cap]:
            parcel = parcels[i-1]
            chosen.append(parcel)
            cap -= parcel.weight
    return dp[n][capacity], chosen[::-1]

def dijkstra(graph, source):
    dist = [INF] * graph.size
    prev = [None] * graph.size
    dist[source] = 0
    queue = [(0, source)]
    while queue:
        cost, node = heapq.heappop(queue)
        if cost != dist[node]:
            continue
        for nxt, weight in graph.adj[node]:
            candidate = cost + weight
            if candidate < dist[nxt]:
                dist[nxt], prev[nxt] = candidate, node
                heapq.heappush(queue, (candidate, nxt))
    return dist, prev

def reconstruct_path(prev, source, target):
    if source == target:
        return [source]
    if prev[target] is None:
        return []
    path = [target]
    while path[-1] != source:
        parent = prev[path[-1]]
        if parent is None:
            return []
        path.append(parent)
    return path[::-1]

def plan_route(graph, depot, stops):
    sources = set(stops) | {depot}
    paths = {s: dijkstra(graph, s) for s in sources}
    remaining, order, current, total = set(stops) - {depot}, [depot], depot, 0
    while remaining:
        reachable = [s for s in remaining if paths[current][0][s] < INF]
        if not reachable:
            raise ValueError('A delivery stop is unreachable from the current stop')
        nxt = min(reachable, key=lambda s: paths[current][0][s])
        total += paths[current][0][nxt]
        order.append(nxt); remaining.remove(nxt); current = nxt
    if paths[current][0][depot] == INF:
        raise ValueError('Cannot return to depot')
    total += paths[current][0][depot]
    order.append(depot)
    return order, total, paths

def demo():
    names = ['Depot', 'Rajiv Chowk', 'Sector 17', 'Model Town', 'Green Park', 'Civil Lines']
    roads = [(0,1,4),(0,2,7),(1,2,3),(1,3,6),(2,4,5),(3,4,2),(3,5,8),(4,5,7)]
    parcels = [Parcel('C01',1,3,5,2), Parcel('C02',4,6,5,3), Parcel('C03',3,5,3,6), Parcel('C04',5,4,4,5), Parcel('C05',2,2,3,8), Parcel('C06',4,9,2,12)]
    graph = Graph(len(names))
    for road in roads:
        graph.add_road(*road)
    ordered = merge_sort(parcels, key=lambda p: (p.deadline, -p.priority))
    value, chosen = knapsack(ordered, 15)
    stops = sorted({p.node for p in chosen})
    route, km, paths = plan_route(graph, 0, stops)
    print('SMART COURIER PLANNER — ADITYA SHRIVASTAVA')
    print('Prioritised parcels:', ', '.join(p.pid for p in ordered))
    print('Selected parcels:', ', '.join(p.pid for p in chosen))
    print(f'Van load: {sum(p.weight for p in chosen)} kg | Value: {value}')
    print('Delivery route:', ' -> '.join(names[n] for n in route))
    print('Total route distance:', km, 'km')
    for a, b in zip(route, route[1:]):
        segment = reconstruct_path(paths[a][1], a, b)
        if not segment:
            raise RuntimeError('Could not reconstruct a route segment')
        print('  Shortest road path:', ' -> '.join(names[n] for n in segment))

def run_tests():
    sample = [Parcel('A',1,4,3,5), Parcel('B',2,2,5,2), Parcel('C',1,3,4,4)]
    assert [p.pid for p in merge_sort(sample, key=lambda p:(p.deadline,-p.priority))] == ['B','C','A']
    best, chosen = knapsack(sample, 5)
    assert sum(p.weight for p in chosen) <= 5 and best > 0
    g = Graph(3); g.add_road(0,1,4); g.add_road(1,2,3)
    assert dijkstra(g,0)[0] == [0,4,7]
    assert reconstruct_path(dijkstra(g,0)[1],0,2) == [0,1,2]
    disconnected = Graph(3); disconnected.add_road(0,1,2)
    assert reconstruct_path(dijkstra(disconnected,0)[1],0,2) == []
    try:
        disconnected.add_road(1,2,-1)
        raise AssertionError('Negative road accepted')
    except ValueError:
        pass
    try:
        plan_route(disconnected,0,[1,2])
        raise AssertionError('Disconnected stop accepted')
    except ValueError:
        pass
    print('All 5 validation groups passed.')

if __name__ == '__main__':
    if '--test' in sys.argv:
        run_tests()
    else:
        demo()
