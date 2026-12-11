"""Generate a CNF, canonical switch controls and one-point witnesses on a 40-set."""
import hashlib
import importlib.util
import json
from pathlib import Path

specification = importlib.util.spec_from_file_location('sign_constraints', 'sign_constraints.py')
constraints = importlib.util.module_from_spec(specification)
specification.loader.exec_module(constraints)
matrix = constraints.conference(101)
core = tuple(range(39)) + (101,)
missing = tuple(range(39, 101))


def save(name, data):
    Path(name).write_bytes(data)
    print(name, len(data), hashlib.sha256(data).hexdigest(), flush=True)


def formula():
    clauses = [tuple(-matrix[pivot][vertex] * (vertex + 1) for vertex in core[:-1])
               for pivot in missing]
    assert len(set(clauses)) == len(missing)
    local = [[matrix[i][j] for j in core] for i in core]
    for points, color, negative in constraints.patterns(local, 6):
        for factor in ((-1,) if points[-1] == 39 else (-1, 1)):
            clauses.append(tuple(factor * (-1 if negative >> position & 1 else 1) * (point+1)
                                 for position, point in enumerate(points) if point != 39))
    print('clauses', len(clauses), 'blocked', len(missing))
    encoded = (f'p cnf 39 {len(clauses)}\n' + ''.join(' '.join(map(str, clause)) + ' 0\n'
                                                     for clause in clauses)).encode('ascii')
    save('rigidity.cnf', encoded)


def one_point():
    data = bytearray()
    for pivot in missing:
        sign = matrix[pivot]
        available = {(outside, attempt) for outside in missing for attempt in (-1, 1)
                     if sign[outside] != attempt}
        for color in (1, -1):
            neighbors = [sum(1 << right for right in range(left + 1, len(core))
                             if sign[point] * matrix[point][core[right]] * sign[core[right]] == color)
                         for left, point in enumerate(core)]
            for outside, attempt in sorted(available):
                possible = sum(1 << position for position, point in enumerate(core)
                               if attempt * sign[point] * matrix[point][outside] == color)
                witness = next(constraints.cliques(5, possible, neighbors), None)
                if witness is not None:
                    data.extend([pivot, outside, int(attempt == 1)] + [core[index] for index in witness])
                    available.remove((outside, attempt))
        assert not available, (pivot, available)
    print('extension obstructions', len(data)//8)
    save('extensions.bin', data)


def calibration():
    for omitted in (39,):
        red_edges = [[i+1, j+1] for i, left in enumerate(core) for j, right in enumerate(core)
                     if i < j and matrix[omitted][left]*matrix[left][right]*matrix[omitted][right] == 1]
        save('canonical_40.json', (json.dumps(dict(n=40, red_edges=red_edges), separators=(',', ':'))+'\n').encode())
    points = tuple(range(37)) + (101,)
    signs = [int(value) for value in '1101010101010101101010101010101011010'] + [1]
    signs = [2*bit-1 for bit in signs]
    assert len(signs) == len(points)
    assert all(tuple(signs) != tuple(matrix[pivot][point] for point in points) for pivot in range(37, 101))
    red_edges = [[i+1, j+1] for i, left in enumerate(points) for j, right in enumerate(points)
                 if i < j and signs[i]*matrix[left][right]*signs[j] == 1]
    save('noncanonical_38.json', (json.dumps(dict(n=38, red_edges=red_edges), separators=(',', ':'))+'\n').encode())


if __name__ == '__main__':
    formula()
    one_point()
    calibration()
