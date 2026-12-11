"""Check finite group identities, doubled neighborhoods and local bounds."""
from itertools import combinations
from pathlib import Path

points = range(102)
squares = {x*x % 101 for x in range(1,101)}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def character(x):
    return 0 if x % 101 == 0 else 1 if x % 101 in squares else -1


def entry(i,j):
    if i == j:
        return 0
    return 1 if 101 in (i,j) else character(i-j)


def inverse(i):
    return 0 if i == 101 else 101 if i == 0 else pow(i, -1, 101)


def growth_test():
    # A positive witness for the neighborhood maximum. Blue five-sets and red
    # four-sets are tested directly, independently of the C++ code.
    sample = (1,16,64,56,49,95,5,20,80,17,78,9,36,43,82,25,85,87,45,13)
    require(len(set(sample)) == 20 and set(sample) <= squares, 'neighborhood witness')
    for side, k in [(1,4), (-1,5)]:
        for group in combinations(sample, k):
            require(any(entry(left,right) != side for left,right in combinations(group,2)),
                    'forbidden clique in witness')
    print('neighborhood lower witness 20 PASS')


def geometry():
    matrix = [[entry(i,j) for j in points] for i in points]
    for i in points:
        for j in points:
            require(matrix[i][j] == matrix[j][i], 'asymmetric')
            require(sum(matrix[i][k] * matrix[k][j] for k in points) == (101 if i==j else 0), 'square')
    print('C symmetric, C^2 = 101 I')
    for i,j in combinations(points, 2):
        sign_i = 1 if i in (0,101) else character(i)
        sign_j = 1 if j in (0,101) else character(j)
        require(entry(inverse(i), inverse(j)) == sign_i*sign_j*entry(i,j), 'inversion')
    for scale in range(1,101):
        for i,j in combinations(points, 2):
            left = scale*i % 101 if i != 101 else 101
            right = scale*j % 101 if j != 101 else 101
            adjustment = 1 if 101 not in (i,j) else character(scale)
            require(entry(left,right) == character(scale)*adjustment*entry(i,j), 'scaling')
    print('inversion and scaling identities PASS')
    # The published coordinates use a zero adjacency at infinity. Swap the two
    # copies of infinity when converting a sheet sign into the published bit.
    vertices = [(point, sign) for point in points for sign in (-1,1)]
    def published(first, second):
        left, x = first
        right, y = second
        if left == right:
            return False
        original = (left != 101 and right != 101 and (left-right) % 101 in squares)
        first_bit = (x < 0) != (left == 101)
        second_bit = (y < 0) != (right == 101)
        return original ^ first_bit ^ second_bit
    for first, second in combinations(vertices, 2):
        require(published(first,second) == (entry(first[0],second[0])*first[1]*second[1] == 1),
                'double edge convention')
    neighborhoods = []
    for center in vertices:
        pivot, sign = center
        neighbors = {other for other in vertices if published(center, other)}
        require(len(neighbors) == 101 and neighbors == {(i,sign*entry(i,pivot)) for i in points if i != pivot},
                'neighborhood equality')
        def label(point):
            if pivot == 101:
                return point
            return 0 if point == 101 else pow(point-pivot,-1,101)
        require({label(i) for i,x in neighbors} == set(range(101)), 'labels')
        for first, second in combinations(neighbors, 2):
            require(published(first,second) == ((label(first[0])-label(second[0]))%101 in squares),
                    'neighborhood isomorphism')
        neighborhoods.append(neighbors)
    sizes = {len(first & second) for first,second in combinations(neighborhoods, 2)}
    require(sizes == {0,50}, 'intersection sizes')
    print('204 doubled neighborhoods are Paley(101), pairwise intersections 0 or 50')


def edit_bounds():
    for side in (-1, 1):
        edges = {(i, j): 0 for i, j in combinations(range(101), 2) if entry(i,j) == side}
        counts = [0] * 101
        neighbors = [{j for j in range(i+1,101) if (i,j) in edges} for i in range(101)]
        def record(clique, candidates):
            if len(clique) == 5:
                for point in clique:
                    counts[point] += 1
                for pair in combinations(clique,2):
                    edges[pair] += 1
                return
            for point in candidates:
                record(clique + (point,), candidates & neighbors[point])
        record((),set(range(101)))
        require(set(counts) == {1800} and set(edges.values()) == {144}, 'clique incidences')
        print('side', side, 'fives per vertex 1800, per same-color edge 144')
    for change_count in range(103):
        for incident in range(min(2, change_count)+1):
            require(1800*(10+incident) + 144*(change_count-incident) < 36360, 'degree-two bound')
    # Proposition 8 assumes a hitting set of at most eleven points. Keep all
    # margins in units of one fifth so that the overlap correction is exact.
    minimum_margin = None
    spectral_minima = {}
    for change_count in range(23):
        for incident in range(change_count+1):
            others = change_count - incident
            for discrepant in range(11):
                if incident < 10:
                    require(1800*(discrepant + incident) + 144*others < 36360,
                            'initial five-set bound')
                    continue
                if others <= 10 and discrepant:
                    # Delete the center and one endpoint per off-center edit,
                    # avoiding any specified discrepancy. This would omit a
                    # required point of every hitting set of size at most 11.
                    continue
                for removed in range(discrepant, discrepant + incident + 1):
                    lower = 5*(36360 - 1800*removed)
                    if removed >= 20:
                        require(removed <= 22 and (removed < 22 or others == 0),
                                'deletion range')
                        # sqrt(101) > 10 makes 40 E_R strictly greater than
                        # this integer, including when it is divisible by 40.
                        numerator = 10*removed*(removed-1) - removed*(101-removed)
                        edges_required = numerator // 40 + 1
                        spectral_minima[removed] = edges_required
                        lower += 288 * edges_required
                    margin = lower - 5*144*others
                    require(margin > 0, 'twenty-two edit inequality')
                    if minimum_margin is None or margin < minimum_margin:
                        minimum_margin = margin
    require(spectral_minima == {20: 55, 21: 64, 22: 73}, 'spectral boundary cases')
    print('conditional edits through 22, edge minima', spectral_minima,
          'minimum margin', f'{minimum_margin}/5', 'PASS')


if __name__ == '__main__':
    growth_test()
    geometry()
    edit_bounds()
