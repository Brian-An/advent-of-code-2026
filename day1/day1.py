from collections import Counter
import heapq

def three_most_common_product(ids):
    freq = Counter(ids)

    heap = []

    heapq.heapify(heap)

    for num, count in freq.items():
        heapq.heappush(heap, (count, num))

        if len(heap) > 3:
            heapq.heappop(heap)

    return heap[0][1] * heap[1][1] * heap[2][1]

def three_least_common_product(ids):
    freq = Counter(ids)
    
    heap = []

    heapq.heapify(heap)

    for num, count in freq.items():
        heapq.heappush(heap, (-count, num))

        if len(heap) > 3:
            heapq.heappop(heap)

    return heap[0][1] * heap[1][1] * heap[2][1]


with open("input.txt") as f:
    ids = [int(line.strip()) for line in f]

print(three_most_common_product(ids))
print(three_least_common_product(ids))