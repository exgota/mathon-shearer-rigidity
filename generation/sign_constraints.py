"""Exact Seidel switching clauses. Zero-based points, infinity last."""
import collections
import hashlib
import itertools
import math
from pathlib import Path


def conference(prime):
    assert prime % 4 == 1 and all(prime % divisor for divisor in range(2, math.isqrt(prime) + 1))
    squares = {index * index % prime for index in range(1, prime)}
    matrix = [[0 if left == right else
               1 if prime in (left, right) or (left - right) % prime in squares else -1
               for right in range(prime + 1)] for left in range(prime + 1)]
    for left, first in enumerate(matrix):
        for right, second in enumerate(matrix):
            assert first[right] == second[left]
            assert sum(a * b for a, b in zip(first, second)) == (prime if left == right else 0)
    return matrix


def cliques(size, remaining, neighbors, chosen=()):
    if size == 0:
        yield chosen
        return
    while remaining.bit_count() >= size:
        low = remaining & -remaining
        remaining ^= low
        point = low.bit_length() - 1
        yield from cliques(size - 1, remaining & neighbors[point], neighbors, chosen + (point,))


def patterns(matrix, size):
    """Take the largest label as pivot. Its derived colors are triangle products."""
    for pivot in range(size - 1, len(matrix)):
        for color in (1, -1):
            neighbors = [sum(1 << right for right in range(left + 1, pivot)
                             if matrix[left][right] * matrix[pivot][left] * matrix[pivot][right] == color)
                         for left in range(pivot)]
            for base in cliques(size - 1, (1 << pivot) - 1, neighbors):
                negative = sum(1 << index for index, point in enumerate(base)
                               if matrix[pivot][point] != color)
                yield base + (pivot,), color, negative


def exhaustive_comparison(matrix, size):
    """Parallel truth table over all assignments with the last sign positive."""
    prime = len(matrix) - 1
    assignments = 1 << prime
    universe = (1 << assignments) - 1
    negative_masks = [universe // ((1 << (1 << point)) + 1) << (1 << point)
                      for point in range(prime)] + [0]
    positive_edges = {(left, right): negative_masks[left] ^ negative_masks[right]
                      ^ (universe if matrix[left][right] == 1 else 0)
                      for left, right in itertools.combinations(range(prime + 1), 2)}
    predicted = {}
    for points, color, negative in patterns(matrix, size):
        assert points not in predicted
        direct = reverse = universe
        for index, point in enumerate(points):
            matched = negative_masks[point] ^ (0 if negative >> index & 1 else universe)
            direct &= matched
            reverse &= matched ^ universe
        predicted[points] = (direct | reverse, color)
    good = anchored_good = universe
    for points in itertools.combinations(range(prime + 1), size):
        red = blue = universe
        for pair in itertools.combinations(points, 2):
            red &= positive_edges[pair]
            blue &= universe ^ positive_edges[pair]
        expected = (red | blue, 1 if red else -1 if blue else 0)
        assert predicted.get(points, (0, 0)) == expected, (prime, size, points)
        good &= universe ^ (red | blue)
        if prime in points:
            anchored_good &= universe ^ (red | blue)
    print(f'q={prime} k={size} sets={math.comb(prime+1,size)} signs={assignments} '
          f'coherent={len(predicted)} anchored_valid={anchored_good.bit_count()} '
          f'valid={good.bit_count()}', flush=True)
    return good.bit_count(), anchored_good.bit_count()


def save(matrix, size, write_patterns=False):
    prime = len(matrix) - 1
    counts = collections.Counter()
    records = bytearray()
    clauses = []
    for points, color, negative in patterns(matrix, size):
        counts[color, min(negative.bit_count(), size - negative.bit_count())] += 1
        if write_patterns:
            records.extend((*points, negative | ((color < 0) << 5)))
        if points[-1] == prime:
            assert negative == (0 if color == 1 else (1 << (size - 1)) - 1)
            clauses.append(' '.join(str(-color * (point + 1)) for point in points[:-1]) + ' 0\n')
    if write_patterns:
        Path('six_sets.bin').write_bytes(records)
        print(f'q={prime} coherent patterns={sum(counts.values())} '
              f'by color and smaller side={dict(sorted(counts.items()))}')
        print('six_sets.bin', hashlib.sha256(records).hexdigest())
    data = (f'p cnf {prime} {len(clauses)}\n' + ''.join(clauses)).encode('ascii')
    name = f'anchor_{prime}_{size}.cnf'
    Path(name).write_bytes(data)
    print(name, len(clauses), hashlib.sha256(data).hexdigest())


def main():
    for prime in (5, 13, 17):
        matrix = conference(prime)
        for size in range(3, 7):
            good, anchored_good = exhaustive_comparison(matrix, size)
            if (prime, size) in ((5, 3), (5, 4), (17, 4)):
                assert bool(anchored_good) == (size == 4 and prime == 5)
                save(matrix, size)
    matrix = conference(101)
    save(matrix, 6, True)
    for color in (1, -1):
        neighbors = [sum(1 << j for j in range(i + 1, 101) if matrix[i][j] == color)
                     for i in range(101)]
        print('finite Paley color', color, {size:sum(1 for _ in cliques(size, (1 << 101) - 1, neighbors))
                                            for size in range(2, 7)})


if __name__ == '__main__':
    main()
