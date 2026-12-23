import ast
import argparse
import json
from pathlib import Path

def scan(root):
    nodes, edges = {}, []
    for path in sorted(root.rglob("*.py")):
        text = path.read_text(encoding="utf-8")
        tree = ast.parse(text, filename=str(path))
        module = ".".join(path.with_suffix("").relative_to(root).parts)
        nodes[module] = {"file": str(path), "functions": [], "imports": []}
        for item in ast.walk(tree):
            if isinstance(item, ast.FunctionDef):
                nodes[module]["functions"].append(item.name)
            elif isinstance(item, ast.Import):
                for name in item.names:
                    nodes[module]["imports"].append(name.name)
            elif isinstance(item, ast.ImportFrom) and item.module:
                nodes[module]["imports"].append(item.module)
        for target in nodes[module]["imports"]:
            edges.append({"source": module, "target": target})
    return {"nodes": nodes, "edges": edges}

parser = argparse.ArgumentParser(prog="tracelens")
parser.add_argument("root", type=Path)
parser.add_argument("--json", action="store_true")
parser.add_argument("--dot", action="store_true")
args = parser.parse_args()
graph = scan(args.root)
if args.dot:
    print("digraph TraceLens {")
    for edge in graph["edges"]:
        print(f'  "{edge["source"]}" -> "{edge["target"]}";')
    print("}")
else:
    print(json.dumps(graph, indent=2))
