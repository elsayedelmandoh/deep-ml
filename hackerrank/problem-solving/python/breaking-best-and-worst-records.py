def breakingRecords(scores):
    best = worst = scores[0]
    best_breaks = worst_breaks = 0
    for score in scores[1:]:
        if score > best:
            best = score
            best_breaks += 1
        elif score < worst:
            worst = score
            worst_breaks += 1
    return [best_breaks, worst_breaks]

def main():
    input()
    scores = list(map(int, input().split()))
    print(*breakingRecords(scores))

if __name__ == "__main__":
    main()
