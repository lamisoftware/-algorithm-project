from collections import deque

# Graph class for base communication
class MilitaryGraph:
    def __init__(self):
        self.graph = {}

    def add_base(self, base):
        if base not in self.graph:
            self.graph[base] = []

    def add_connection(self, base1, base2):
        if base1 in self.graph and base2 in self.graph:
            self.graph[base1].append(base2)
            self.graph[base2].append(base1)

    def display_connections(self):
        print("\nConnections:")
        for base in self.graph:
            print(base, "->", self.graph[base])

    def bfs(self, start, goal):
        visited = set()
        queue = deque([(start, [start])])
        while queue:
            node, path = queue.popleft()
            if node == goal:
                return path
            for neighbor in self.graph.get(node, []):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, path + [neighbor]))
        return None

    def dfs(self, start, goal, visited=None, path=None):
        if visited is None:
            visited = set()
        if path is None:
            path = []
        visited.add(start)
        path.append(start)
        if start == goal:
            return path
        for neighbor in self.graph.get(start, []):
            if neighbor not in visited:
                result = self.dfs(neighbor, goal, visited, path[:])
                if result:
                    return result
        return None

    def merge_sort(self, bases):
        if len(bases) <= 1:
            return bases
        mid = len(bases) // 2
        left = self.merge_sort(bases[:mid])
        right = self.merge_sort(bases[mid:])
        return self.merge(left, right)

    def merge(self, left, right):
        result = []
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        result.extend(left[i:])
        result.extend(right[j:])
        return result


# ----------- Auto Demo Function -----------
def run_demo():
    g = MilitaryGraph()
    # Add some bases
    g.add_base("BaseA")
    g.add_base("BaseB")
    g.add_base("BaseC")
    g.add_base("BaseD")

    # Add connections
    g.add_connection("BaseA", "BaseB")
    g.add_connection("BaseA", "BaseC")
    g.add_connection("BaseB", "BaseD")
    g.add_connection("BaseC", "BaseD")

    # Show connections
    g.display_connections()

    # BFS & DFS example
    print("\nBFS Path from BaseA to BaseD:", " -> ".join(g.bfs("BaseA", "BaseD")))
    print("DFS Path from BaseA to BaseD:", " -> ".join(g.dfs("BaseA", "BaseD")))

    # Merge Sort example
    sorted_bases = g.merge_sort(list(g.graph.keys()))
    print("Sorted Bases:", sorted_bases)


# ----------- User Input Function -----------
def main():
    g = MilitaryGraph()
    while True:
        cmd = input("\nEnter command (add, connect, show, bfs, dfs, sort, exit): ").strip().lower()
        if cmd == "add":
            base = input("Enter base name: ")
            g.add_base(base)
        elif cmd == "connect":
            b1 = input("Enter first base: ")
            b2 = input("Enter second base: ")
            g.add_connection(b1, b2)
        elif cmd == "show":
            g.display_connections()
        elif cmd == "bfs":
            start = input("Start base: ")
            goal = input("Goal base: ")
            path = g.bfs(start, goal)
            print("BFS Path:", " -> ".join(path) if path else "No path found")
        elif cmd == "dfs":
            start = input("Start base: ")
            goal = input("Goal base: ")
            path = g.dfs(start, goal)
            print("DFS Path:", " -> ".join(path) if path else "No path found")
        elif cmd == "sort":
            sorted_bases = g.merge_sort(list(g.graph.keys()))
            print("Sorted Bases:", sorted_bases)
        elif cmd == "exit":
            print("Exiting program.")
            break
        else:
            print("Invalid command.")


# ----------- Program Start -----------
if __name__ == "__main__":
    print("\n=== Military Base Communication & Movement Planner ===")
    print("\nDemo Output First:\n")
    run_demo()   # auto demo দেখাবে
    print("\nNow you can try with your own input:\n")
    main()       # user input নেওয়া শুরু হবে
