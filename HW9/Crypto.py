##Imports
import networkx as nx
from networkx.classes.function import path_weight

import json
import time
from requests import get, post

##For real Variables
url = "https://api.coingecko.com/api/v3/simple/price?ids=ripple,bitcoin-cash,eos,bitcoin,litecoin,ethereum,cardano&vs_currencies=xrp,bch,eos,btc,ltc,eth,ada"
ids_list = ["ripple", "bitcoin-cash", "eos", "bitcoin", "litecoin", "ethereum", "cardano"]
currencies_list = ("xrp", "bch", "eos", "btc", "ltc", "eth", "ada")

##Testing Variables
# url = "https://api.coingecko.com/api/v3/simple/price?ids=litecoin,ethereum,bitcoin&vs_currencies=ltc,eth,btc"
# ids_list = ["litecoin", "ethereum", "bitcoin"]
# currencies_list = ["ltc", "eth", "btc"]

##Puts results in a dictionary
results = get(url)
json_results = results.json()

##Iterates through the dictionary to make a list of lists that contain all exchange rates
rates = []

i = 0
for row in json_results:
    j = 0
    exchanges = []
    for token in json_results[row]:
        exchanges.append(json_results[row][token])
        j += 1
    i += 1
    rates.append(exchanges)

##Creates actual graph
g = nx.DiGraph()
edges = []

i = 0
for c1 in currencies_list:
    j = 0
    for c2 in currencies_list:
        if c1 != c2:
            try:
                edges.append((c1, c2, rates[i][j]))
            except:
                print("No edges to add")
        j +=1
    i += 1

g.add_weighted_edges_from(edges)


##Variables needed for final output
path_factor_list = []
best_path = ""
best_reverse = ""
worst_path = ""
worst_reverse = ""

##Full analysis
i = 0
for c1 in currencies_list:
    j = 0
    for c2 in currencies_list:
        if c1 != c2:
            try:
                exchange_rate_paths = nx.all_simple_paths(g, source=c1, target=c2)
                print(f"All paths from {c1} to {c2}")

                path_weight_to = 1.0
                path_weight_from = 1.0
                for path in exchange_rate_paths:
                    print(path, end=" ")
                    i = 0
                    for i in range(len(path)-1):
                        path_weight_to *= g[path[i]] [path[i+1]] ['weight']
                        i += 1
                    print(path_weight_to)

                    reverse = path[::-1]
                    print(reverse, end=" ")
                    i = 0
                    for i in range(len(reverse)-1):
                        path_weight_from *= g[reverse[i]] [reverse[i+1]] ['weight']
                        i += 1
                    print(path_weight_from)
                    path_factor = path_weight_to * path_weight_from
                    print(path_factor)
                    path_factor_list.append(path_factor)
                    if path_factor == max(path_factor_list):
                        best_path = path
                        best_reverse = reverse
                    if path_factor == min(path_factor_list):
                        worst_path = path
                        worst_reverse = reverse
                    print()
            except:
                print("No edges to find")

##FINAL OUTPUT
print()
print("Highest Paths Weight Factor: ", max(path_factor_list))
print("Paths: ", best_path, best_reverse)
print()
print("Lowest Paths Weight Factor: ", min(path_factor_list))
print("Paths: ", worst_path, worst_reverse)