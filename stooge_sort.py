#!/usr/bin/env python3
"""Stooge sort — recursive O(n^2.7) sort (educational)."""
import sys, random
calls = 0
def stooge_sort(arr, i=0, j=None):
    global calls; calls += 1
    if j is None: j = len(arr)-1
    if arr[i] > arr[j]: arr[i], arr[j] = arr[j], arr[i]
    if j - i + 1 > 2:
        t = (j - i + 1) // 3
        stooge_sort(arr, i, j-t); stooge_sort(arr, i+t, j); stooge_sort(arr, i, j-t)
if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    arr = random.sample(range(n*5), n)
    print(f"Input:  {arr}")
    stooge_sort(arr)
    print(f"Sorted: {arr}")
    print(f"Recursive calls: {calls}")
