# TraceLens

TraceLens turns a Python codebase into a local, queryable dependency map.

Unlike a static file list, it extracts Python function and import relationships and exports a clean JSON graph for agents, CI jobs, and documentation tools.

```bash
python tracelens.py ./src --json
python tracelens.py ./src --dot
```
