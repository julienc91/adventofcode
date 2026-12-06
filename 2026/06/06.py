from dataclasses import dataclass

from utils.graph import get_shortest_path
from utils.parsing import parse_input


@dataclass
class Node:
    node_id: int
    neighbours: set[int]


def parse_graph() -> dict[int, Node]:
    graph = {}
    for line in parse_input():
        left, right = line.split("-")
        left_id = int(left)
        right_ids = {int(item) for item in right.split(",")}

        for node_id in (left_id, *right_ids):
            if node_id not in graph:
                graph[node_id] = Node(node_id, set())

        graph[left_id].neighbours |= right_ids
        for right_id in right_ids:
            graph[right_id].neighbours.add(left_id)
    return graph


def get_center_node(graph) -> Node:
    node_ids = set(graph.keys())
    while len(node_ids) > 1:
        node_ids_on_current_ring = set()
        for node_id in node_ids:
            node = graph[node_id]
            if len(node.neighbours & node_ids) <= 3:
                node_ids_on_current_ring.add(node_id)

        node_ids -= node_ids_on_current_ring
    return graph[node_ids.pop()]


def main1() -> int:
    graph = parse_graph()

    center_node = get_center_node(graph)
    return center_node.node_id


def get_shortest_path_length(graph, start: Node, finish: Node) -> int:
    path_len, _ = get_shortest_path(
        start=start.node_id,
        get_neighbours=lambda node_id, w: (
            (w + 1, neighbour_id) for neighbour_id in graph[node_id].neighbours
        ),
        is_over=lambda node_id: node_id == finish.node_id,
    )
    return path_len


def locate_target(graph, known_coordinates, target) -> tuple[int, int]:
    candidates: set[tuple[int, int]] | None = None
    for node_id, (x, y) in known_coordinates.items():
        node = graph[node_id]
        shortest_path_length = get_shortest_path_length(graph, node, target)
        node_candidates = set()
        for dx in range(shortest_path_length + 1):
            dy = shortest_path_length - dx
            node_candidates.add((x + dx, y + dy))
            node_candidates.add((x - dx, y - dy))
            node_candidates.add((x + dx, y - dy))
            node_candidates.add((x - dx, y + dy))

        if candidates is None:
            candidates = node_candidates
        else:
            candidates &= node_candidates

        assert candidates is not None
        if len(candidates) == 1:
            break

    assert candidates is not None and len(candidates) == 1
    return candidates.pop()


def main2() -> str:
    graph = parse_graph()

    known_coordinates = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

    while True:
        queue = [
            node for node in graph.values() if node.node_id not in known_coordinates
        ]
        for i, node in enumerate(queue):
            try:
                location = locate_target(graph, known_coordinates, node)
            except AssertionError:
                continue

            if node.node_id == 2026:
                return f"{location[0]},{location[1]}"

            known_coordinates[node.node_id] = location
