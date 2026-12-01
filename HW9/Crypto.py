## Get info from https://api.coingecko.com/api/v3/simple/price?ids=ethereum,bitcoin&vs_currencies=eth,btc
## You will lose points if you don't pull Cardano, use Try and Except to handle when Cardano isn't there
## "Cardano will have edges coming from it, but no edges going to it"

import networkx as nx
from networkx.classes.function import path_weight

import json
import time
from requests import get, post

##add "Cardano" and "ada" back to the three variables below in the second position
url = "https://api.coingecko.com/api/v3/simple/price?ids=ripple,bitcoin-cash,eos,bitcoin,litecoin,ethereum,&vs_currencies=xrp,bch,eos,btc,ltc,eth"
ids_list = ["ripple", "bitcoin-cash", "eos", "bitcoin", "litecoin", "ethereum"]
currencies_list = ("xrp", "bch", "eos", "btc", "ltc", "eth")
# url = "https://api.coingecko.com/api/v3/simple/price?ids=litecoin,ethereum,bitcoin&vs_currencies=ltc,eth,btc"
# ids_list = ["litecoin", "ethereum", "bitcoin"]
# currencies_list = ["ltc", "eth", "btc"]

results = get(url)
json_results = results.json()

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
    print()

g = nx.DiGraph()
edges = []

i = 0
for c1 in currencies_list:
    j = 0
    for c2 in currencies_list:
        if c1 != c2:
            edges.append((c1, c2, rates[i][j]))
        j +=1
    i += 1

g.add_weighted_edges_from(edges)
print(rates)

i = 0
for c1 in currencies_list:
    j = 0
    for c2 in currencies_list:
        if c1 != c2:
            exchange_rate_paths = nx.all_simple_paths(g, source=c1, target=c2)
            print(f"All paths from {c1} to {c2}")


            greatest_path_to = 0.0
            path_weight_to = 1.0
            for path in exchange_rate_paths:
                print("path: ", path, end=" ")
                i = 0
                for i in range(len(path)-1):
                    # print(path[i],path[i+1],end=" ")
                    # print(g[path[i]] [path[i+1]] ['weight'])
                    path_weight_to *= g[path[i]] [path[i+1]] ['weight']
                    i += 1
                print(path_weight_to)
                if path_weight_to > greatest_path_to:
                    greatest_path_to = path_weight_to
                path_weight_to = 1.0

            exchange_rate_paths = nx.all_simple_paths(g, source=c2, target=c1)
            print(f"All paths from {c2} to {c1}")

            greatest_path_from = 1.0
            path_weight_from = 1.0
            for path in exchange_rate_paths:
                print("path: ", path, end=" ")
                i = 0
                for i in range(len(path)-1):
                    # print(path[i],path[i+1],end=" ")
                    # print(g[path[i]] [path[i+1]] ['weight'])
                    path_weight_from *= g[path[i]] [path[i+1]] ['weight']
                    i += 1
                print(path_weight_from)
                if path_weight_from > greatest_path_from:
                    greatest_path_from = path_weight_from
                path_weight_from = 1.0             

greatest_cycle = greatest_path_from * greatest_path_to
print("Greatest path to: ", greatest_path_to)
print("Greatest path from: ", greatest_path_from)
print("Greatest cycle: ", greatest_cycle)