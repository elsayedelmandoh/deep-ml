image = [
    "000110001010",
    "111011110001",
    "111010010010",
    "100000000100",
]

rows, cols = len(image), len(image[0])
seen = set()
components = 0
for r in range(rows):
    for c in range(cols):
        if image[r][c] != "1" or (r, c) in seen:
            continue
        components += 1
        stack = [(r, c)]
        while stack:
            x, y = stack.pop()
            if (x, y) in seen:
                continue
            seen.add((x, y))
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    nx, ny = x + dx, y + dy
                    if (
                        0 <= nx < rows
                        and 0 <= ny < cols
                        and image[nx][ny] == "1"
                        and (nx, ny) not in seen
                    ):
                        stack.append((nx, ny))
print(components)
