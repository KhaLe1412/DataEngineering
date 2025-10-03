from Data import Data
from utils.Nodes import Node
from utils.Lexer import Lexer
from utils.Mapper import Mapper
from utils.Runner import Runner

# a = Node("example", [1,2,3])
# b = Node("example2", [4,5,6])
# a.add_node(b)
# print(a)

data = Data()
for idx in range(2):
    print(f"Paper {idx}:")
    print(data.get_data(idx))
    print("-----")

    nodes = Lexer(data.get_data(idx)).tokenize()    # list of Node (only word and position)
    for node in nodes:
        print(node)

    nodes = Mapper(nodes).build_graph()  # list of Node (Node with added link_node)
    for node in nodes:
        print(node)

    nodes = Runner(nodes).run(25)     # list of Node (has run Textrank and sorted by point)
    for node in nodes:
        print(node)


    


