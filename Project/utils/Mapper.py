from utils.Nodes import Node

class Mapper:
    def __init__(self, nodes: list[Node]):
        self.nodes = nodes
        self.coNumber = 2   # if 2 word's position in the range of coNumber
                            # then they are connected

    def build_graph(self): # --> list[Node] (Node with added linked_node)
        pass