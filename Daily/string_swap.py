from collections import defaultdict

class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = list(range(n))


    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])

        return self.parent[x]


    def union(self, x, y):
        root_x, root_y = self.find(x), self.find(y)

        if root_x != root_y:
            if self.rank[root_x] > self.rank[root_y]:
                self.parent[root_y] = root_x

            elif self.rank[root_x] < self.rank[root_y]:
                self.parent[root_x] = root_y

            else:
                self.parent[root_y] = root_x
                self.rank[root_x] += 1


    def connected(self, x, y):
        return self.find(x) == self.find(y)



class StringSwap:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        uf = UnionFind(len(s))

        for a,b in pairs:
            uf.union(a,b)

        alias = defaultdict(list)

        for i in range(len(s)):
            root = uf.find(i)
            alias[root].append(s[i])

        for i in alias:
            alias[i].sort(reverse=True)
                
        res = []
        for i in range(len(s)):
            res.append(alias[uf.find(i)].pop())
        
        return ''.join(res)



s = "dcab"
pairs = [[0, 3], [1, 2]]

obj = StringSwap()

print(obj.smallestStringWithSwaps(s, pairs))