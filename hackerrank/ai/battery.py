def main():
    charge = float(input().strip())
    life = 8.0 if charge >= 4 else 2 * charge
    print(f"{life:.2f}")

if __name__ == "__main__":
    main()
