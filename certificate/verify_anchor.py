"""Independently check a Paley obstruction using only unit propagation."""
import hashlib
import itertools
from pathlib import Path


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def verify(prime, target, formula, proof):
    require((prime, target) in ((5, 3), (17, 4), (101, 6)), 'wrong problem')
    rows = iter(formula.decode('ascii').splitlines())
    header = next(rows).split()
    require(header[:3] == ['p', 'cnf', str(prime)] and len(header) == 4, 'header')
    clauses = {}
    for identifier, row in enumerate(rows, 1):
        *literals, last = map(int, row.split())
        require(last == 0 and len(literals) == target - 1, 'arity')
        variables = {abs(literal) for literal in literals}
        require(len(variables) == target - 1 and 1 <= min(variables) <= max(variables) <= prime, 'variables')
        # A true variable means a red edge to infinity. Therefore a negative
        # clause must name a red clique and a positive one a blue clique.
        residue = 1 if literals[0] < 0 else prime - 1
        require(all((literal < 0) == (residue == 1) for literal in literals), 'signs')
        for left, right in itertools.combinations(variables, 2):
            require(pow(left - right, (prime - 1) // 2, prime) == residue, 'illegal clique')
        clauses[identifier] = literals
    previous = len(clauses)
    require(previous == int(header[3]), 'size')
    derived = steps = 0
    empty = False
    for line in proof.decode('ascii').splitlines():
        fields = line.split()
        if fields[1] == 'd':
            require(fields[-1] == '0', 'deletion')
            for key in fields[2:-1]:
                del clauses[int(key)]
            continue
        identifier, *entries = map(int, fields)
        require(identifier > previous and entries[-1] == 0, 'order')
        previous = identifier
        split = entries.index(0)
        clause = entries[:split]
        require(all(1 <= abs(literal) <= prime for literal in clause), 'literal')
        require(len(set(map(abs, clause))) == len(clause), 'repeated variable')
        # Negate this new clause, then prove a contradiction from older ones.
        true = {-literal for literal in clause}
        conflict = False
        for hint in entries[split + 1:-1]:
            require(hint > 0 and hint in clauses and not conflict, 'missing hint or RAT')
            active = [literal for literal in clauses[hint] if -literal not in true]
            require(len(active) <= 1 and not true.intersection(active), 'invalid propagation')
            if active:
                true.add(active[0])
            else:
                conflict = True
            steps += 1
        require(conflict, 'no conflict')
        clauses[identifier] = clause
        derived += 1
        empty |= not clause
    require(empty, 'missing empty clause')
    return f'original={int(header[3])} derived={derived} hints={steps} empty=True'


if __name__ == '__main__':
    for prime, target in ((5, 3), (17, 4), (101, 6)):
        base = f'anchor_{prime}_{target}'
        formula = Path(base + '.cnf').read_bytes()
        proof = Path(base + '.lrat').read_bytes()
        print(base, verify(prime, target, formula, proof))
        print('CNF SHA256', hashlib.sha256(formula).hexdigest())
        print('LRAT SHA256', hashlib.sha256(proof).hexdigest())
        if prime == 5:
            for altered_formula, altered_proof in (
                (formula.replace(b'-1 -2', b'-1 -3'), proof),
                (formula, proof.replace(b'11 -5 0 2 5 7 0', b'11 -5 0 2 5 0')),
                (formula, b'\n'.join(proof.splitlines()[:-1]))):
                try:
                    verify(prime, target, altered_formula, altered_proof)
                except ValueError as error:
                    print('rejected mutation:', str(error))
                else:
                    raise ValueError('accepted an invalid control')
