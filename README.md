<div align="center">

# 🏙️ Smart City Route Planner

**A command-driven routing engine that finds the best path through a city by balancing distance *and* live traffic.**

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![Algorithm](https://img.shields.io/badge/Algorithm-Dijkstra-orange)
![Graph](https://img.shields.io/badge/Data%20Structure-Weighted%20Directed%20Graph-blueviolet)
![License](https://img.shields.io/badge/License-MIT-green)

</div>

---

## 📖 About

Real navigation apps don't just pick the *shortest* road, they pick the *best* one, which depends on traffic too. This project models a city as a **weighted directed graph** and answers routing questions with a customised **Dijkstra's algorithm**.

You can tune how much traffic matters with two parameters (`alpha` and `beta`), update traffic in real time, close and reopen roads, and visualise the whole city map.

## ✨ Features

- 🚗 **Combined routing**: cost = `alpha × distance + beta × traffic`
- 📏 **Distance-only** and 🚦 **traffic-only** routing modes
- 🛑 **Traffic limit**: skip any road busier than a threshold
- 🔄 **Live updates**: change a road's traffic at any time
- 🚧 **Road closures**: block and unblock roads on the fly
- 🔥 **Top-K congestion**: list the busiest roads
- 🔍 **Reachability check** between any two intersections
- 🗺️ **Graph visualisation** with NetworkX + Matplotlib
- ↔️ Supports both **one-way** and **two-way** streets

## 🚀 Getting Started

### Requirements

- Python 3.8+
- `networkx` and `matplotlib` (only needed for `SHOW_CITY`, but imported at startup)

### Installation

```bash
git clone https://github.com/<your-username>/algorithm-project.git
cd algorithm-project
pip install -r requirements.txt
```

### Run

Interactive:

```bash
python main.py
```

Or feed it a file:

```bash
python main.py < examples/sample_input.txt
```

## 📝 Input Format

```
alpha beta                  # weights for the combined cost
n m k                       # number of nodes, number of edges, top-k default
u v d t dir                 # (repeated m times) one road per line
<command>                   # (repeated) queries, finish with an empty line
...
```

| Field | Meaning |
|-------|---------|
| `u`, `v` | Intersection IDs (integers) the road connects |
| `d` | Distance of the road |
| `t` | Current traffic level of the road |
| `dir` | `1` = two-way street, `0` = one-way (`u → v` only) |

## 🎮 Commands

| Command | Description |
|---------|-------------|
| `PATH a b` | Best path using `alpha·distance + beta·traffic` |
| `PATH_DISTANCE a b` | Shortest path by distance only |
| `PATH_TRAFFIC a b` | Least congested path by traffic only |
| `PATH_LIMIT a b L` | Best combined path, ignoring roads with traffic `> L` |
| `UPDATE_TRAFFIC u v t` | Set the traffic of road `u → v` to `t` |
| `BLOCK u v` | Close road `u → v` |
| `UNBLOCK u v` | Reopen road `u → v` (restores its original distance) |
| `TOP_TRAFFIC k` | Print the `k` busiest roads as `(u, v, traffic)` |
| `IS_REACHABLE a b` | Print `YES` / `NO` |
| `SHOW_CITY` | Open a visual map of the city graph |

Path commands print the route followed by its total cost, or `No path`.

## 💡 Example

**Input** (`examples/sample_input.txt`)

```
1.0 2.0
5 6 3
1 2 10 5 1
2 3 10 1 1
1 3 25 2 0
3 4 5 8 0
4 5 7 3 1
2 5 30 1 0
PATH 1 5
PATH_DISTANCE 1 5
PATH_TRAFFIC 1 5
PATH_LIMIT 1 5 3
UPDATE_TRAFFIC 2 3 20
TOP_TRAFFIC 3
IS_REACHABLE 5 1
IS_REACHABLE 1 5
```

**Output**

```
1 2 5 52          <- best balance of distance and traffic
1 2 3 4 5 32      <- shortest by distance
1 3 2 5 4         <- least traffic
1 3 2 5 73        <- avoiding roads with traffic > 3
(2, 3, 20)        <- busiest roads
(3, 4, 8)
(1, 2, 5)
NO                <- 5 cannot reach 1 (one-way streets)
YES
```

Notice how the **same pair of intersections gives three different routes** depending on what you optimise for.

## 🧠 How It Works

### The city as a graph

- **Nodes** are intersections.
- **Edges** are roads, each carrying `[distance, traffic, direction]`.
- Roads are stored in two structures: an **edge table** (`(u, v) → [d, t, dir]`) for fast attribute lookup, and an **adjacency list** (`u → [neighbours]`) for fast traversal.
- A two-way street is stored as two directed edges.

### Dijkstra with a priority queue

```
1. Put (cost=0, start) in a min-heap
2. Pop the cheapest unvisited node
3. If it's the destination → done
4. For each neighbour: skip blocked roads, skip roads over the traffic limit,
   compute the edge weight, push (cost + weight, neighbour)
5. Heap empty → no path exists
```

The edge weight depends on the mode:

| Mode | Weight |
|------|--------|
| combined | `alpha × distance + beta × traffic` |
| distance | `distance` |
| traffic | `traffic` |

### Road closures

`BLOCK` sets a road's distance to infinity, so Dijkstra simply skips it. `UNBLOCK` restores the original distance that was saved at block time.

### Reachability

`IS_REACHABLE` uses an iterative **depth-first search**, which is faster than computing a full shortest path when you only need a yes/no answer.

## 📂 Project Structure

```
algorithm-project/
├── graph.py              # SmartCityGraph class (graph + algorithms)
├── main.py               # CLI: input parsing and command processing
├── examples/
│   └── sample_input.txt  # ready-to-run example
├── requirements.txt
├── LICENSE
└── README.md
```

## ⏱️ Complexity

| Operation | Time |
|-----------|------|
| `add_edge`, `update_traffic`, `block_edge`, `unblock_edge` | O(1) |
| `dijkstra` | O(E log V) (see roadmap note) |
| `is_reachable` | O(V + E) |
| `top_traffic` | O(E log E) |

## ⚠️ Known Limitations

- `BLOCK`, `UNBLOCK` and `UPDATE_TRAFFIC` affect **only the direction given**. For a two-way street, the reverse direction must be changed separately (`BLOCK 1 2` and `BLOCK 2 1`).
- On two-way streets, `TOP_TRAFFIC` lists both directions as separate entries.
- Dijkstra requires **non-negative** weights (always true for distance/traffic).

## 🛣️ Roadmap

- [ ] Store a predecessor map instead of copying the path in every queue entry (true O(E log V))
- [ ] Apply block / update to both directions of two-way streets
- [ ] Load cities from JSON / CSV files
- [ ] Wire up `auto_update_traffic` for a live traffic simulation
- [ ] A* search with a heuristic for large maps
- [ ] Unit tests with `pytest`

## 🤝 Contributing

Contributions, issues and feature requests are welcome! Feel free to open an issue or submit a pull request.

## 📄 License

Distributed under the MIT License. See [`LICENSE`](LICENSE) for details.

---

<div align="center">
⭐ If you found this project useful, consider giving it a star!
</div>
