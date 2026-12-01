from binary_search import binary_search


def main() -> None:
    numbers = [1, 3, 5, 7, 9]
    target = 7
    index = binary_search(numbers, target)
    print(f"{target} found at index {index}")


if __name__ == "__main__":
    main()
