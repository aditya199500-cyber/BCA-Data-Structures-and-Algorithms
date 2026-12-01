# Smart Courier Planner — Project Report

**Student:** Aditya Shrivastava  
**Roll No.:** 2501201003  
**Programme:** BCA (AI & Data Science), Semester 3

## 1. Problem statement
A courier van has a limited carrying capacity and multiple parcels to deliver. The planner must select parcels that maximise urgency/priority value without exceeding the van's capacity, then determine a short route that visits the selected delivery locations and returns to the depot.

## 2. Data design
Each parcel stores an ID, destination node, weight in kilograms, priority from 1–5, and deadline in hours. Its selection value is calculated as `priority × 10 + max(0, 24 − deadline)`. Roads are represented as an undirected weighted adjacency list. Road distances must be non-negative.

## 3. Algorithms
- **Merge Sort — O(n log n):** sorts by earliest deadline and then higher priority.
- **0/1 Knapsack DP — O(nW):** chooses the maximum-value subset within the van's weight capacity.
- **Dijkstra — O((V+E) log V):** finds shortest paths for non-negative road distances.
- **Nearest Neighbour — O(k²):** greedily chooses the closest unvisited delivery stop and returns to the depot. It is a heuristic, not a guaranteed optimal TSP solution.

## 4. Workflow
Parcels are sorted, passed to the knapsack algorithm, and the destinations of selected parcels become route stops. Dijkstra is run from the depot and delivery stops. The nearest-neighbour heuristic then constructs a tour using those shortest-path distances.

## 5. Validation
The `--test` mode checks sorting order, capacity limits, shortest-path distances, path reconstruction, negative-road rejection, and disconnected-stop handling. Run `python courier_planner.py --test` to reproduce the checks.

## 6. Limitations and future work
The demonstration uses a small fixed dataset. Nearest Neighbour can produce a route longer than the optimal tour. Future improvements include reading parcel data from CSV, visualising the road graph, adding a 2-opt route improvement step, and comparing runtime across larger inputs.

## 7. Acknowledgement
This implementation was adapted from a peer-shared starter project. The student should follow the instructor's rules for acknowledging collaboration and be prepared to explain the code and algorithms independently.