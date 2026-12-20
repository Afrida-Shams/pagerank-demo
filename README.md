# PageRank using Markov Chain and Linear Algebra
## Project overview
This project is a demostartion of how Google's PgageRank algorithm works on a samll web network.In this project, many fascinating mathematical ideas from linear algebra,probability, and markov chain are used to model how a search engine can determine the relative importance of web pages.
## How it works
The program:
1.Reads a directed web graph from 'graph.txt'.
2.Represents the links using python dictionary.
3.Constracts a transition probability matrix.
4.Applies a damping factor of 0.85.
5.Uses iterative matrix multiplication  to calculate pageRank.
6.Repeats the calculation until the values converge.
7.Sorts the pages according to their pageRank.
8.Saves the results to 'results.txt'.
9.Visualizes the web graph using NetworkX and Matplotlab.
## Mathematics
The pageRank calculation is based on the equation:
r_new =dMr_old + (1-d)/N1
where:
- 'r' is the pageRank vector.
- 'M' is the transition matrix.
- 'd' is the damping factor.
- 'N' is the number of pages.
The damping factor used in this project is: 
d = 0.85
Initially, every page is assigned an equal pageRank of 1/N.Therefore,for a four page web, every page has a pageRank of 0.25. 
The pageRank vector is repeatedly updated using matrix multiplication. With each iteration, the values approach a stable distribution. Whwn the maximum change between successive iteration is below the chosen tolerance, the algorithm stops. This stable vector represents the final pageRank. The final pageRank vector is the dominant eigenvector of the transition matrix after incorporating the damping.
## Technologies used
-Python
-Numpy
-networkX
-Matplotlab
## Files
### 'pagerank_numpy.py'
Contains the main pagerank implementation.
### 'graph.txt'
Contains the directed graph used as input.
### 'visualize_graph.py'
Creates a visual representation of the web graph and displays pagerank values.
### 'results.txt'
Contains the final pagerank scores.
## Example Result
The program produces a ranking similar to:
C:0.383879
A:0.379734
B:0.198887
D:0.037500
The exact value depends on the input graph.
## Conclusion 
This project demostrate how pageRank can be implemented using transition matrices, iterative method, and probability.It connects mathematical concepts such as markov chains and eigenvectors with practical problems.
