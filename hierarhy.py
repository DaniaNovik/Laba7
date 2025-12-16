from dataclasses import dataclass
from typing import Dict, Optional, List


# 1. Список смежных вершин (Adjacency List)
@dataclass
class AdjacencyList:
    """Список смежных вершин: parent[node] = parent_node"""
    parent: Dict[str, Optional[str]]  # None = корень

    def get_children(self, node: str) -> List[str]:
        return [n for n, p in self.parent.items() if p == node]

    def root(self) -> str:
        roots = [n for n, p in self.parent.items() if p is None]
        if len(roots) != 1:
            raise ValueError("Ожидается ровно один корень")
        return roots[0]

# 2. Материализованный путь (Materialized Path)
@dataclass
class MaterializedPath:
    """path[node] = 'корень/.../node'"""
    path: Dict[str, str]

    def root(self) -> str:
        for n, p in self.path.items():
            if "/" not in p:  # корень имеет путь без '/'
                return n
        raise ValueError("Корень не найден")

# Конвертация AdjacencyList → MaterializedPath
def adjacency_to_path(tree: AdjacencyList) -> MaterializedPath:
    root = tree.root()
    path = {}

    def build_path(node: str, current_path: str):
        path[node] = current_path
        for child in tree.get_children(node):
            build_path(child, f"{current_path}/{child}")

    build_path(root, root)
    return MaterializedPath(path)



# Конвертация MaterializedPath - AdjacencyList
def path_to_adjacency(tree: MaterializedPath) -> AdjacencyList:
    parent = {}
    for node, full_path in tree.path.items():
        if "/" not in full_path:
            parent[node] = None  # корень
        else:
            parent[node] = full_path.split("/")[-2]  # предпоследний элемент пути
    return AdjacencyList(parent)



# Пример использования
if __name__ == "__main__":
    # Иерархия: A -> (B, C), B -> (D, E)
    adj = AdjacencyList(parent={
        "A": None,
        "B": "A",
        "C": "A",
        "D": "B",
        "E": "B"
    })

    path = adjacency_to_path(adj)
    print("Материализованный путь:")
    for node, p in path.path.items():
        print(f"{node}: {p}")

    adj2 = path_to_adjacency(path)
    print("\nСписок смежных вершин (обратно):")
    for node, parent in adj2.parent.items():
        print(f"{node}: {parent}")