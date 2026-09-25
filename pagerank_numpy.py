import numpy as np
def read_graph(filename):
   links ={}
   with open(filename, "r") as file:
    for line in file:
        parts = line.split()
        page = parts[0]
        outgoing_links = parts[1:]
        links[page] = outgoing_links
   return links
def create_transition_matrix(links):
    pages = list(links.keys())
    number_of_pages = len(pages)
    page_index = {}
    for i in range(number_of_pages):
        page_index[pages[i]] = i
    m = np.zeros((number_of_pages,number_of_pages))
    for source in links:
        source_index = page_index[source]
        if len(links[source]) ==0:
            m[:,source_index] = 1/number_of_pages
        else:
            probability = 1 / len(links[source])
            for destination in links[source]:
                destination_index = page_index[destination]
                m[destination_index,source_index] = probability
    return m
links = read_graph("graph.txt")
m = create_transition_matrix(links)
def pagerank(m,number_of_pages,damping_factor = 0.85,
tolerance = 0.0000001, max_iterations = 1000):
    rank = np.ones((number_of_pages,1))/number_of_pages
    random_jump = (1 - damping_factor)/number_of_pages
    for i in range(max_iterations):
        new_rank = damping_factor*(m @ rank) + random_jump
        change = np.abs(new_rank - rank)
        max_change = np.max(change)
        if max_change < tolerance:
            break
        rank = new_rank
    return rank
def save_results(results, filename):
    with open(filename,"w") as file:
        for page, score in results:
            file.write(f"{page}:{score:.6f}\n")
rank = pagerank(m, len(links))
results = []
pages = list(links.keys())
for i in range(len(pages)):
    results.append((pages[i],rank[i][0]))
    results.sort(key = lambda x:x[1], reverse = True)
top_page, top_score = results[0]
print(f"\nMost important page:{top_page}")
print(f"Pagerank:{top_score:.6f}")
for page, score in results:
        print(page,score)
save_results(results, "results.txt")
total = rank.sum()
print("sum of pagerank values:", round(total, 6))



