from collections import defaultdict


class Graph:

    def __init__(self, vertices):
        self.graph = defaultdict(list)
        self.V = vertices

    def add_edge(self, u, v):
        self.graph[u].append(v)

    def dfs(self, v, visited, stack):
        visited[v] = True

        for neighbor in self.graph[v]:
            if not visited[neighbor]:
                self.dfs(neighbor, visited, stack)

        stack.append(v)

    def transpose(self):
        g_reversed = Graph(self.V)

        for node in self.graph:
            for neighbor in self.graph[node]:
                g_reversed.add_edge(neighbor, node)

        return g_reversed

    def dfs_util(self, v, visited, scc):
        visited[v] = True
        scc.append(v)

        for neighbor in self.graph[v]:
            if not visited[neighbor]:
                self.dfs_util(neighbor, visited, scc)

    def find_sccs(self, nodes):

        stack = []
        visited = {node: False for node in nodes}

        for node in nodes:
            if not visited[node]:
                self.dfs(node, visited, stack)

        g_reversed = self.transpose()

        visited = {node: False for node in nodes}

        sccs = []

        while stack:
            node = stack.pop()

            if not visited[node]:
                scc = []
                g_reversed.dfs_util(node, visited, scc)
                sccs.append(scc)

        return sccs


def main():

    nodes = [1, 2, 3, 4, 5, 6]

    g = Graph(len(nodes))

    g.add_edge(1, 2)
    g.add_edge(1, 3)
    g.add_edge(2, 4)
    g.add_edge(3, 4)
    g.add_edge(3, 5)
    g.add_edge(4, 1)
    g.add_edge(4, 6)
    g.add_edge(5, 6)

    sccs = g.find_sccs(nodes)

    output_lines = []

    output_lines.append("Strongly Connected Components (SCCs):")
    output_lines.append("-" * 40)

    sccs = [sorted(scc) for scc in sccs]

    for i, scc in enumerate(sccs, 1):
        scc_str = "{" + ", ".join(map(str, scc)) + "}"
        output_lines.append(f"SCC {i}: {scc_str}")

    output_lines.append("-" * 40)

    output_text = "\n".join(output_lines)

    print(output_text)

    filename = "scc_output.txt"

    try:
        with open(filename, "w") as file:
            file.write(output_text)

        print(f"\nResults successfully saved to '{filename}'.")

    except IOError:
        print("Error writing to file")


if __name__ == "__main__":
    main()