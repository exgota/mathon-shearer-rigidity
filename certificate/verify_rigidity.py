"""Self-contained verification of the finite rigidity lemma. No SAT solver."""
import hashlib
import itertools
import json
from pathlib import Path

core = set(range(39)) | {101}
outside = set(range(39, 101))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def edge(first, second):
    require(first != second and 0 <= first <= 101 and 0 <= second <= 101, 'edge domain')
    return 1 if 101 in (first, second) or pow(first-second, 50, 101) == 1 else -1


def monochromatic(signs):
    return len({edge(left, right) * signs[left] * signs[right]
                for left, right in itertools.combinations(signs, 2)}) == 1


def read(name):
    data = Path(name).read_bytes()
    print(hashlib.sha256(data).hexdigest(), name)
    return data


def premises():
    lines = iter(read('rigidity.cnf').decode('ascii').splitlines())
    header = next(lines).split()
    require(len(header) == 4 and header[:3] == ['p', 'cnf', '39'], 'header')
    # Variable i+1 means vertex i has sign +1. Infinity always has sign +1.
    expected_rows = {tuple(edge(vertex, pivot) for vertex in range(39)) for pivot in outside}
    require(len(expected_rows) == len(outside), 'duplicate rows')
    clauses = {}
    for number, line in enumerate(lines, 1):
        *clause, terminator = map(int, line.split())
        require(terminator == 0 and all(1 <= abs(x) <= 39 for x in clause), 'clause domain')
        # Signs under which every literal is false.
        signs = {abs(literal)-1: (-1 if literal > 0 else 1) for literal in clause}
        require(len(signs) == len(clause), 'repeated variable')
        if len(clause) == 39:
            expected_rows.remove(tuple(signs[index] for index in range(39)))
        else:
            if len(clause) == 5:
                signs[101] = 1
            require(len(signs) == 6 and monochromatic(signs), 'bad six-set')
        clauses[number] = frozenset(clause)
    require(not expected_rows and len(clauses) == int(header[3]), 'input size')
    require(len(clauses) - len(outside) == 8848, 'unexpected forbidden pattern count')
    print('verified premises', len(clauses), 'including excluded rows', len(outside))
    return clauses


def replay(clauses):
    # All clauses are consequences of the premises, so deletion lines are optional.
    derived = hints = 0
    for line in read('rigidity.lrat').decode('ascii').splitlines():
        fields = line.split()
        if fields[1] == 'd':
            continue
        number, *numbers = map(int, fields)
        split = numbers.index(0)
        clause = frozenset(numbers[:split])
        require(number > 0 and number not in clauses and numbers[-1] == 0, 'clause id')
        require(all(1 <= abs(x) <= 39 and -x not in clause for x in clause), 'derived clause')
        false = set(clause)
        conflict = False
        for index in numbers[split+1:-1]:
            require(index > 0 and not conflict, 'unexpected proof instruction')
            residue = clauses[index] - false
            if residue:
                require(len(residue) == 1, 'missing unit')
                unit = next(iter(residue))
                require(-unit not in false, 'satisfied premise')
                false.add(-unit)
            else:
                conflict = True
            hints += 1
        require(conflict, 'no contradiction')
        clauses[number] = clause
        derived += 1
    require(frozenset() in clauses.values(), 'empty clause not derived')
    print('verified derivations', derived, 'unit or conflict checks', hints, 'empty clause reached')


def verify_extensions():
    required = {(pivot, vertex, sign) for pivot in outside for vertex in outside
                for sign in (-1, 1) if vertex == pivot or sign != edge(pivot, vertex)}
    data = read('extensions.bin')
    for offset in range(0, len(data), 8):
        pivot, vertex, bit, *points = data[offset:offset+8]
        sign = 2 * bit - 1
        required.remove((pivot, vertex, sign))
        require(len(set(points)) == 5 and set(points) <= core, 'bad witness coordinates')
        labels = {other: edge(pivot, other) for other in points}
        labels[vertex] = sign
        require(monochromatic(labels), 'bad extension obstruction')
    require(not required, 'unchecked wrong signs')
    print('verified one-point obstructions', len(data)//8)


def verify_paley():
    # Generate the finite Paley graph independently of the CNF, then check both
    # colors using increasing lists of mutually adjacent vertices.
    edges = []
    for color in (1, -1):
        neighborhoods = [{j for j in range(i+1, 101) if edge(i, j) == color} for i in range(101)]
        if color == 1:
            edges = [[i+1, j+1] for i, neighbors in enumerate(neighborhoods) for j in sorted(neighbors)]
        def count_extensions(vertices, depth):
            if depth == 0:
                return 1
            if len(vertices) < depth:
                return 0
            return sum(count_extensions(vertices & neighborhoods[i], depth - 1) for i in vertices)
        require(count_extensions(set(range(101)), 6) == 0, 'finite six')
        fives = count_extensions(set(range(101)), 5)
        require(fives == 36360, 'unexpected number of monochromatic fives')
        print('finite color', color, 'fives', fives, 'sixes 0')
    require(json.loads(read('paley_101.json')) == dict(n=101, red_edges=edges), 'finite bytes')


def main():
    replay(premises())
    verify_extensions()
    verify_paley()
    print('PASS')


if __name__ == '__main__':
    main()
