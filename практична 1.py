# Практична робота №11
# Завдання 1

def input_matrix():
    matrix = []
    print("Введіть елементи матриці 2x2:")
    for i in range(2):
        row = []
        for j in range(2):
            value = float(input(f"a[{i}][{j}] = "))
            row.append(value)
        matrix.append(row)
    return matrix


def max_sum_adjacent_rows(matrix):
    sum1 = sum(matrix[0])
    sum2 = sum(matrix[1])
    max_sum = sum1 + sum2
    return 1, 2, max_sum


def sort_rows_desc(matrix):
    for row in matrix:
        row.sort(reverse=True)
    return matrix


def main():
    matrix = input_matrix()

    r1, r2, max_sum = max_sum_adjacent_rows(matrix)
    print(f"\nСусідні рядки з максимальною сумою: {r1} та {r2}")
    print(f"Максимальна сума елементів: {max_sum}")

    sorted_matrix = sort_rows_desc(matrix)
    print("\nМатриця після сортування рядків за спаданням:")
    for row in sorted_matrix:
        print(row)


main()
