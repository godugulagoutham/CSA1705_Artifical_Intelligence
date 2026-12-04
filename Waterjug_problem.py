# Water Jug Problem using BFS

from collections import deque

capacity1 = 4
capacity2 = 3
target = 2

def solve():
    queue = deque()
    visited = set()

    # Initial state
    queue.append((0, 0, []))

    while queue:
        jug1, jug2, path = queue.popleft()

        if (jug1, jug2) in visited:
            continue

        visited.add((jug1, jug2))
        path = path + [(jug1, jug2)]

        # Check target
        if jug1 == target or jug2 == target:
            return path

        states = [
            (capacity1, jug2),  # Fill Jug 1
            (jug1, capacity2),  # Fill Jug 2
            (0, jug2),          # Empty Jug 1
            (jug1, 0),          # Empty Jug 2
            # Pour Jug 1 into Jug 2
            (jug1 - min(jug1, capacity2 - jug2),
             jug2 + min(jug1, capacity2 - jug2)),
            # Pour Jug 2 into Jug 1
            (jug1 + min(jug2, capacity1 - jug1),
             jug2 - min(jug2, capacity1 - jug1))
        ]

        for state in states:
            if state not in visited:
                queue.append((state[0], state[1], path))


solution = solve()

print("Steps to get exactly 2 liters:")

for i, state in enumerate(solution):
    print(f"Step {i}: Jug 1 = {state[0]}L, Jug 2 = {state[1]}L")
