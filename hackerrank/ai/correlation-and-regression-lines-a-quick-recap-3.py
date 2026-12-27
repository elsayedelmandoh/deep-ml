physics = [15, 12, 8, 8, 7, 7, 7, 6, 5, 3]
history = [10, 25, 17, 11, 13, 17, 20, 13, 9, 15]

n = len(physics)
mean_x = sum(physics) / n
mean_y = sum(history) / n
slope = sum(
    (x - mean_x) * (y - mean_y) for x, y in zip(physics, history)
) / sum((x - mean_x) ** 2 for x in physics)
intercept = mean_y - slope * mean_x
print(f"{intercept + slope * 10:.1f}")
