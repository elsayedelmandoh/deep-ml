"""Set Mutations (HackerRank Python track, Sets).

Apply N named mutating set operations (update, intersection_update,
difference_update, symmetric_difference_update) to set A in order, then
print the sum of the elements remaining in A.
"""

if __name__ == "__main__":
    _ = input()
    a = set(map(int, input().split()))
    for _ in range(int(input())):
        operation, _length = input().split()
        other = set(map(int, input().split()))
        getattr(a, operation)(other)
    print(sum(a))
