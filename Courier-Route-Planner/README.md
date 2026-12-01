# Smart Courier Planner

**Student:** Aditya Shrivastava  
**Roll No.:** 2501201003  
**Programme:** BCA (AI & Data Science), Semester 3

A Python project that prioritises courier parcels, selects a feasible van load, and plans a delivery tour.

## Algorithms
- Merge Sort: order parcels by earliest deadline, then highest priority.
- 0/1 Knapsack (Dynamic Programming): maximise parcel value within van capacity.
- Dijkstra: calculate shortest road distances (all road weights must be non-negative).
- Nearest-Neighbour TSP heuristic: create a practical route that returns to the depot.

## Run
```bash
python courier_planner.py
```

## Validation added in this version
The implementation checks invalid graph endpoints, self-loops, negative road distances, invalid capacity and unreachable delivery stops. Run the included checks with:
```bash
python courier_planner.py --test
```

## Academic integrity note
This project was adapted from a peer-shared starter. The submitting student should understand and verify the implementation and follow the instructor's rules for collaboration and acknowledgement.