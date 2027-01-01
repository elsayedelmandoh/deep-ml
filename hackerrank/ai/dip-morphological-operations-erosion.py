image = [
    "0000000000",
    "0111111100",
    "0000111100",
    "0000111100",
    "0001111100",
    "0000111100",
    "0001100000",
    "0000000000",
    "0000000000",
]

rows, cols = len(image), len(image[0])
count = 0
for r in range(rows):
    for c in range(cols):
        if all(
            0 <= r + dr < rows
            and 0 <= c + dc < cols
            and image[r + dr][c + dc] == "1"
            for dr in (-1, 0, 1)
            for dc in (-1, 0, 1)
        ):
            count += 1
print(count)
