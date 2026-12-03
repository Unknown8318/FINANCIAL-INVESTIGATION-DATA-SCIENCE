import csv
import networkx as nx
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "datasets" / "sample"
CASE = ROOT / "investigations" / "operation-paper-trail" / "evidence"

graph=nx.DiGraph()
with (CASE/"case_transactions.csv").open(newline="",encoding="utf-8") as f:
    for row in csv.DictReader(f):
        u,v=row["source_account"],row["destination_account"]
        amount=int(row["amount_usd"])
        previous=graph.get_edge_data(u,v,default={"volume":0,"count":0})
        graph.add_edge(u,v,volume=previous["volume"]+amount,count=previous["count"]+1)
for node in sorted(graph):
    incoming=graph.in_degree(node,weight="volume")
    outgoing=graph.out_degree(node,weight="volume")
    print(node,"in",incoming,"out",outgoing,"net",incoming-outgoing)
print("Directed cycles (topology only):",list(nx.simple_cycles(graph)))
assert sum(dict(graph.in_degree(weight="volume")).values()) == sum(dict(graph.out_degree(weight="volume")).values())
