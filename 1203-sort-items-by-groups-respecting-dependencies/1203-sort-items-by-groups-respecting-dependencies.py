
from collections import deque

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:

        # Give every ungrouped item a unique group
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Create graphs
        groupGraph = [[] for _ in range(m)]
        itemGraph = [[] for _ in range(n)]

        groupIndegree = [0] * m
        itemIndegree = [0] * n

        # Build dependency graphs
        for i in range(n):
            for prev in beforeItems[i]:

                if group[prev] == group[i]:
                    itemGraph[prev].append(i)
                    itemIndegree[i] += 1

                else:
                    groupGraph[group[prev]].append(group[i])
                    groupIndegree[group[i]] += 1

        # Topological sort function
        def topoSort(graph, indegree):

            q = deque()

            for i in range(len(indegree)):
                if indegree[i] == 0:
                    q.append(i)

            result = []

            while q:
                node = q.popleft()
                result.append(node)

                for neighbor in graph[node]:
                    indegree[neighbor] -= 1

                    if indegree[neighbor] == 0:
                        q.append(neighbor)

            if len(result) == len(graph):
                return result

            return []

        # Sort groups
        sortedGroups = topoSort(groupGraph, groupIndegree)

        if not sortedGroups:
            return []

        # Sort all items
        sortedItems = topoSort(itemGraph, itemIndegree)

        if not sortedItems:
            return []

        # Collect items group by group
        groupItems = [[] for _ in range(m)]

        for item in sortedItems:
            groupItems[group[item]].append(item)

        # Build final answer
        answer = []

        for g in sortedGroups:
            answer.extend(groupItems[g])

        return answer
