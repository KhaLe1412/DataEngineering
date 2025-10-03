class Node:
    def __init__(self, word: str, position=None):
        self.word = word        # type: str, contain the word
        self.linked_node = []   # type: List[Node], contain the linked node (connected node)
        self.position = position if position is not None else [] # type: List[int], contain the position of the word in the text
        self.point = 1          # type: int, contain the point of the node, use for TexRank algorithm
        self.factor = 0.85   

    def add_node(self, node: 'Node'):
        if node not in self.linked_node:
            self.linked_node.append(node)

    def add_position(self, pos: int):
        self.position.append(pos)

    def calculate_point(self):
        self.point = (1 - self.factor) + self.factor * sum(n.point / len(n.linked_node) for n in self.linked_node)

    def __str__(self):
        return f"Node(word={self.word}, position={self.position}, point={self.point}, linked_node={[n.word for n in self.linked_node]})"
