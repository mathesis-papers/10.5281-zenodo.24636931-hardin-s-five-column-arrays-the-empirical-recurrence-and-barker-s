from argparse import ArgumentParser
from itertools import product
from pathlib import Path


def pattern(row):
    labels = {}
    return tuple(labels.setdefault(color, len(labels)) for color in row)


def half_transfer(width, from_columns, to_columns, colors=3):
    sources = sorted({pattern(row) for row in product(range(colors), repeat=len(from_columns))})
    target_rows = list(product(range(colors), repeat=len(to_columns)))
    targets = sorted({pattern(row) for row in target_rows})
    target_index = {row: index for index, row in enumerate(targets)}
    links = [(left, right) for left, first in enumerate(from_columns)
             for right, second in enumerate(to_columns) if abs(first - second) == 1]
    matrix = [[0 for _ in targets] for _ in sources]
    for index, upper in enumerate(sources):
        for lower in target_rows:
            if all(upper[left] != lower[right] for left, right in links):
                matrix[index][target_index[pattern(lower)]] += 1
    return matrix


def multiply_vector(matrix, vector):
    return [sum(entry * value for entry, value in zip(row, vector)) for row in matrix]


def parity_counts(width, upper, colors=3):
    sides = (tuple(range(0, width, 2)), tuple(range(1, width, 2)))
    maps = [half_transfer(width, sides[index], sides[1-index], colors) for index in range(2)]
    weights = []
    for side in sides:
        frequencies = {}
        for row in product(range(colors), repeat=len(side)):
            key = pattern(row)
            frequencies[key] = frequencies.get(key, 0) + 1
        weights.append([frequencies[key] for key in sorted(frequencies)])
    state = [[1] * len(counts) for counts in weights]
    for _ in range(upper):
        state = [multiply_vector(maps[index], state[1-index]) for index in range(2)]
        first, second = [sum(count * value for count, value in zip(counts, values))
                         for counts, values in zip(weights, state)]
        yield first * second


def hankel_order(counts, expected):
    matrix = [[counts[1 + left + right] for right in range(expected + 1)]
              for left in range(expected + 1)]
    previous = 1
    for index in range(expected):
        pivot = matrix[index][index]
        assert pivot > 0
        for row in range(index + 1, expected + 1):
            for column in range(index + 1, expected + 1):
                numerator = pivot * matrix[row][column] - matrix[row][index] * matrix[index][column]
                matrix[row][column], rem = divmod(numerator, previous)
                assert rem == 0
        previous = pivot
    assert matrix[-1][-1] == 0


def check_wider():
    lag_coefficients = {
        6: (25, -45, -963, 2025, 3645, -6561),
        7: (39, 117, -13419, 42120, 1465776, -7558272, -59591376, 389959596,
            776691180, -7353962460, -230291100, 53356676400, -41452398000,
            -124357194000, 143489070000),
        8: (81, -990, -55557, 1308051, 9877815, -472364460, 943100415, 77404069476,
            -518255160660, -6362605755783, 72333960423075, 223601505317082,
            -5264665776830025, 3575284914586527, 225704467607414148, -691301950951353183,
            -5753524457427090471, 31302036027799741413, 76304508958149193188,
            -780598320639827527251, -32107509630606372660, 11916298097181567343665,
            -16999232257151001851004, -110708791324500349192293, 303730479433392729885693,
            555754575465898156952694, -2737618881639491778320259, -584755510344811831795446,
            14407869192888759424255026, -9579065689150601713125282, -44620541811711898638722874,
            59888834204786049381681870, 75210686676036004338582552, -168955611080998044775817142,
            -43167918621829199898820959, 262083277346193044061068880, -64367087618676610768687146,
            -218976915013228373921343981, 130739067080067867741115677, 78915491598396738245792607,
            -84109173336513103888007001, 3118769447215496774534127, 17814505620501527202817290,
            -6540848332303545808795602, 717897987691852588770249),
    }
    for width, lags in lag_coefficients.items():
        order = len(lags)
        counts = list(parity_counts(width, 2 * order + 2))
        assert counts == [6 * canonical for canonical in labelled_counts(width, 2 * order + 2)]
        hankel_order(counts, order)
        coefficients = tuple(-value for value in reversed(lags)) + (1,)
        assert sum(left_coef * right_coef * counts[1 + left + right]
                   for left, left_coef in enumerate(coefficients)
                   for right, right_coef in enumerate(coefficients)) == 0
        if width == 6:
            indexed = [0] + [count // 6 for count in counts[:6]]
            denominator = (1,) + tuple(-value for value in lags)
            first, second = (1, -25, 90, -81), (1, 0, -45, -81)
            assert denominator == tuple(sum(a * b for i, a in enumerate(first)
                                            for j, b in enumerate(second) if i + j == degree)
                                        for degree in range(7))
            assert [sum(denominator[k] * indexed[n-k] for k in range(n+1))
                    for n in range(1, 7)] == [96 * term for term in (16, -76, -819, 2124, 3321, -6561)]
    print("Widths six, seven and eight: Gram certificates give minimal eventual orders 6, 15 and 45.")
    print("A203981–A203983: the squared norms for the three stated recurrence polynomials are zero.")
    print("A203981: the first six values give the stated generating-function numerator.")


def labelled_counts(width, upper):
    rows = list(product(range(3), repeat=width))
    index = {row: position for position, row in enumerate(rows)}
    successors = []
    for upper_row in rows:
        allowed = [tuple(color for color in range(3)
                         if (column == 0 or color != upper_row[column - 1])
                         and (column + 1 == width or color != upper_row[column + 1]))
                   for column in range(width)]
        successors.append([index[lower] for lower in product(*allowed)])
    counts = [1] * len(rows)
    for _ in range(upper):
        counts = [sum(counts[j] for j in indices) for indices in successors]
        total = sum(counts)
        assert total % 6 == 0
        yield total // 6


def main():
    parser = ArgumentParser(description="Check diagonal strip counts using the full row transfer.")
    parser.add_argument("table", nargs="?", type=Path, help="Hardin's A203980 b-file")
    args = parser.parse_args()
    limit = 210
    width_five = list(labelled_counts(5, limit))
    assert width_five[:4] == [384, 5184, 69984, 956448]
    coefficients = [1, -15, 0, 270, -324]
    indexed_counts = [0] + width_five
    numerator = [sum(coefficients[lag] * indexed_counts[n - lag]
                     for lag in range(min(n, 4) + 1)) for n in range(limit + 1)]
    assert numerator == [0, 384, -576, -7776, 10368] + [0] * (limit - 4)
    print(f"Width five: initial values and generating-function identity through n={limit} agree.")

    for width, formula in [(2, lambda n: 6 * 4 ** (n - 1)),
                           (3, lambda n: 4 * 6 ** n),
                           (4, lambda n: 96 * 9 ** (n - 1))]:
        assert all(value == formula(n) for n, value in enumerate(labelled_counts(width, limit), 1))
    print(f"Widths two through four: formulas agree for 1 <= n <= {limit}.")
    assert all(labeled == 6 * canonical for labeled, canonical in zip(parity_counts(5, limit), width_five))
    check_wider()

    if args.table:
        tabulated = {}
        for line in args.table.read_text(encoding="utf-8").splitlines():
            line = line.split("#", 1)[0].strip()
            if line:
                index, value = map(int, line.split())
                assert index not in tabulated
                tabulated[index] = value
        assert set(range(1, limit + 1)) <= tabulated.keys()
        assert all(tabulated[n] == value for n, value in enumerate(width_five, 1))
        print(f"Hardin's A203980 tabulation agrees for 1 <= n <= {limit}.")


if __name__ == "__main__":
    main()
