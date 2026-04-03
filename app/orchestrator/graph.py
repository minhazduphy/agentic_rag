from dataclasses import dataclass, field


@dataclass
class Node:
    name: str
    next_nodes: list[str] = field(default_factory=list)


class SimpleExecutionGraph:
    """Lightweight stand-in for a graph framework."""

    def __init__(self) -> None:
        self.nodes = {
            "researcher": Node(name="researcher", next_nodes=["analyst"]),
            "analyst": Node(name="analyst", next_nodes=["writer"]),
            "writer": Node(name="writer", next_nodes=[]),
        }

    def as_dict(self) -> dict[str, list[str]]:
        return {name: node.next_nodes for name, node in self.nodes.items()}
