import math

def compute_T(n):
    if n <= 1:
        return 1
    return 4 * compute_T(n // 2) + n ** 2


def main():
    input_sizes = [2, 4, 8, 16, 32, 64]
    results = []

    print("Computing T(n) and verifying theoretical pattern...\n")

    header = f"{'n':<6} | {'Computed T(n)':<15} | {'n^2 * log2(n)':<18} | {'Ratio (T(n) / n^2*log2(n))':<25}"
    divider = "-" * len(header)

    print(header)
    print(divider)

    for n in input_sizes:
        t_n = compute_T(n)
        theoretical_bound = (n ** 2) * math.log2(n)
        ratio = t_n / theoretical_bound

        line = f"{n:<6} | {t_n:<15} | {theoretical_bound:<18.2f} | {ratio:<25.4f}"
        results.append(line)

        print(line)

    filename = "substitution_results.txt"

    try:
        with open(filename, "w") as file:
            file.write("Theoretical Pattern: T(n) = Θ(n^2 log n)\n")
            file.write(header + "\n")
            file.write(divider + "\n")

            for line in results:
                file.write(line + "\n")

            file.write("\nOBSERVATION:\n")
            file.write("The ratio between computed T(n) and theoretical bound approaches 1 as n increases.\n")

        print(f"\nResults successfully saved to '{filename}'.")

    except IOError:
        print("Error writing to file")


if __name__ == "__main__":
    main()