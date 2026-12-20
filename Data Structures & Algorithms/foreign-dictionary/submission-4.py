from collections import defaultdict, deque

class Solution:
    def getEdge(self, s1: str, s2: str) -> str | None:
        # input two string output one string of two char
        # where char1 -> char2 make order
        
        n = len(s1)
        m = len(s2)

        # find first non matching char from start
        idx = -1
        for i in range(min(n, m)):
            if s1[i] != s2[i]:
                idx = i
                break
        
        if idx == -1:
            return None
        
        return s1[i] + s2[i]

    def foreignDictionary(self, words: List[str]) -> str:
        adj: dict[str, set[str]] = defaultdict(set)
        in_degree: dict[str, int] = defaultdict(int)
        n: int = len(words)
        # put all the vertex in the graph
        for word in words:
            for ch in word:
                adj[ch]
        
        # now put all the edges
        for i in range(n):
            for j in range(i + 1, n):
                edge = self.getEdge(words[i], words[j])
                if not edge:
                    if len(words[i]) > len(words[j]):
                        return ""
                    continue
                if edge[1] in adj[edge[0]]:
                    continue
                adj[edge[0]].add(edge[1])
                in_degree[edge[1]] += 1
        
        # print(adj)
        # nwo let's find the order alphabet using topology sort
        ans: list[str] = []
        q: deque[str] = deque()

        for k in adj.keys():
            if in_degree[k] == 0:
                q.append(k)
        
        while q:
            cur = q.popleft()
            ans.append(cur)
            for nbr in adj[cur]:
                # print(nbr, in_degree[nbr])
                in_degree[nbr] -= 1
                if in_degree[nbr] == 0:
                    q.append(nbr)
            # print(q)
        
        # print(ans)
        if len(ans) < len(adj):
            return ""
        return "".join(ans)


