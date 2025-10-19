import heapq


def min_cost_to_connect_cables(cables: list[int]) -> int:
    if not cables or len(cables) < 2:
        return 0

    heapq.heapify(cables)

    total_cost = 0
    
    while len(cables) > 1:
        first = heapq.heappop(cables)
        second = heapq.heappop(cables)

        cost = first + second
        total_cost += cost

        heapq.heappush(cables, cost)

    return total_cost


def main():
    cable_lengths = [4, 3, 2, 6]
    print(f"Довжини кабелів: {cable_lengths}")
    min_cost = min_cost_to_connect_cables(cable_lengths)
    print(f"Мінімальні витрати на з'єднання: {min_cost}")


if __name__ == "__main__":
    main()
