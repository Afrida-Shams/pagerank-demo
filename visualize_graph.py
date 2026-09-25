import networkx as nx
import matplotlib.pyplot as plt
from pagerank_numpy import read_graph, create_transition_matrix,pagerank
links = read_graph("graph.txt")
m = create_transition_matrix(links)
rank = pagerank(m, len(links))
G = nx.DiGraph()
for source in links:
    for destination in links[source]:
        G.add_edge(source,destination)
pages = list(links.keys())
node_sizes = []
for i in range(len(pages)):
    node_sizes.append(rank[i][0] * 10000)
labels = {}
for i in range(len(pages)):
    labels[pages[i]] = f"{pages[i]}\n{rank[i][0]:.3f}"
pos = nx.spring_layout(G)
nx.draw_networkx(
    G,
    pos,
    labels= labels,
    node_size = node_sizes,
    arrows = True)
plt.title("Web Graph with pagerank")
plt.show()