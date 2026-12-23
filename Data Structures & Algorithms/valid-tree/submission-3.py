from collections import deque, defaultdict

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # make adj list graph
        adj: dict[int, list[int]]= defaultdict(list)

        for edge in edges:
            adj[edge[0]].append(edge[1])
            adj[edge[1]].append(edge[0])
        
        # now use BFS
        q: deque[tuple[int, int]]= deque()
        visited: set[int]= set()

        q.append((-1, 0))

        while q:
            parent, cur = q.popleft()
            # print(cur, visited, q)
            if cur in visited:
                # print("not acyclic")
                return False # graph is not acyclic
            visited.add(cur)
            
            for nbr in adj[cur]:
                if nbr == parent:
                    continue
                q.append((cur, nbr))
        
        if len(visited) != n:
            # print("not connected graph")
            return False # graph is not connected
        
        return True


