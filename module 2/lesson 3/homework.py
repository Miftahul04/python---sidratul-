rows = 2
cols = 3
grid = [[0 for _ in range(cols)] for _ in range(rows)]
total = 0
for r in range(rows):
    for c in range(cols):
        value = float(input(f"Enter value for cells [{r + 1}][{c + 1}]:"))
        grid[r][c] = value

        total += value
print(f"\nTotal sensor activity: {total}")