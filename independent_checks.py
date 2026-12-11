"""Independent small checks for the Paley switching review."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
from math import comb
from pathlib import Path
from random import Random
from time import monotonic

PRIME = 101
INFINITY = PRIME
POINTS = tuple(range(PRIME + 1))
CORE = frozenset((*range(39), INFINITY))
OUTSIDE = frozenset(POINTS) - CORE
SQUARES = frozenset(value * value % PRIME for value in range(1, PRIME))
COORDINATES = tuple((point, 1) for point in range(PRIME)) + ((1, 0),)
SPECTRAL = Path(__file__).resolve().parent / "certificate"


def character(value):
    residue = value % PRIME
    if residue == 0:
        return 0
    return 1 if residue in SQUARES else -1


def determinant(left, right):
    return (left[0] * right[1] - left[1] * right[0]) % PRIME


CONFERENCE = tuple(tuple(character(determinant(left, right)) for right in COORDINATES)
                   for left in COORDINATES)


def project(matrix, point):
    first, second = COORDINATES[point]
    numerator = (matrix[0] * first + matrix[1] * second) % PRIME
    denominator = (matrix[2] * first + matrix[3] * second) % PRIME
    if not denominator:
        assert numerator
        return INFINITY, character(numerator)
    return numerator * pow(denominator, -1, PRIME) % PRIME, character(denominator)


def tally_colors(points, signs):
    return {signs[left] * CONFERENCE[left][right] * signs[right]
            for left, right in combinations(points, 2)}


def normalize(point, ordered):
    first, second, third = (COORDINATES[index] for index in ordered)
    coordinate = COORDINATES[point]
    numerator = determinant(coordinate, second) * determinant(third, first) % PRIME
    denominator = determinant(coordinate, first) * determinant(third, second) % PRIME
    return (numerator * pow(denominator, -1, PRIME) % PRIME
            if denominator else INFINITY)


def check_transfer_and_coverage():
    raw = (SPECTRAL / "projective_maps.bin").read_bytes()
    assert len(raw) == 3 * 4096, "expected exactly 4096 map triples"
    maps = []
    exclusions = [0] * len(POINTS)
    images = set()
    for index in range(len(raw) // 3):
        pole, offset, scale = raw[3 * index:3 * index + 3]
        matrix = (offset, scale - offset * pole, 1, -pole)
        maps.append(matrix)
        image = frozenset(project(matrix, point)[0] for point in CORE)
        assert len(image) == 40 and image.isdisjoint((INFINITY, 0, 1))
        assert image not in images
        images.add(image)
        for point in POINTS:
            if point not in image:
                exclusions[point] |= 1 << index

    covariance = Counter()
    matrices = [(1, 0, 0, 1), (2, 0, 0, 1), (0, 1, 1, 0)]
    matrices.extend(maps[::131])
    for matrix in matrices:
        determinant_sign = character(determinant(matrix[:2], matrix[2:]))
        assert determinant_sign
        images_and_signs = [project(matrix, point) for point in POINTS]
        assert len({image for image, _ in images_and_signs}) == 102
        for first, second in combinations(POINTS, 2):
            left, left_sign = images_and_signs[first]
            right, right_sign = images_and_signs[second]
            assert CONFERENCE[left][right] == (determinant_sign * left_sign * right_sign
                                                * CONFERENCE[first][second])
            covariance[determinant_sign] += 1
    assert covariance[1] and covariance[-1]

    def containing_no(deletions):
        remaining = (1 << len(maps)) - 1
        for point in deletions:
            remaining &= exclusions[point]
        return remaining

    negative_control = (INFINITY, 0, 1, 2, 3, 4, 5, 8, 14)
    assert containing_no(negative_control)
    assert not containing_no(negative_control) & ((1 << 64) - 1)

    generator = Random(20261211)
    cases = [tuple(range(start, start + 11)) for start in range(91)]
    cases += [tuple((base + count * step) % PRIME for count in range(11))
              for base in (0, 17, 32, 71, 100) for step in range(1, PRIME)]
    cases += [tuple(generator.sample(POINTS, 11)) for _ in range(8192)]
    smallest = 4096
    for original in cases:
        ordered = tuple(generator.sample(original, 3))
        assert tuple(normalize(point, ordered) for point in ordered) == (INFINITY, 0, 1)
        mapping = tuple(normalize(point, ordered) for point in POINTS)
        assert len(set(mapping)) == 102
        normalized = tuple(mapping[point] for point in original)
        candidates = containing_no(normalized)
        assert candidates
        smallest = min(smallest, candidates.bit_count())
        matrix = maps[(candidates & -candidates).bit_length() - 1]
        lifted = {mapping.index(project(matrix, point)[0]) for point in CORE}
        assert lifted.isdisjoint(original) and len(lifted) == 40

    orbit_minimum = {
        point: min(normalize(point, order) for order in
                   ((101, 0, 1), (101, 1, 0), (0, 101, 1),
                    (0, 1, 101), (1, 101, 0), (1, 0, 101)))
        for point in range(2, PRIME)
    }
    reduced = sum(comb(sum(orbit_minimum[other] >= point
                           for other in range(point + 1, PRIME)), 7)
                  for point in orbit_minimum if orbit_minimum[point] == point)
    assert reduced == 40_946_790_852
    print("projective covariance pair checks", dict(sorted(covariance.items())))
    print("omission samples", len(cases), "least certificate maps", smallest,
          "64-map control rejected", "reduced case count", reduced, "PASS")

    raw = (SPECTRAL / "extensions.bin").read_bytes()
    expected = {(omitted, vertex, sign) for omitted in OUTSIDE for vertex in OUTSIDE
                for sign in (-1, 1) if sign != CONFERENCE[omitted][vertex]}
    rejected_controls = 0
    for index in range(len(raw) // 8):
        omitted, vertex, bit, *base = raw[8 * index:8 * index + 8]
        assert bit in (0, 1) and len(set(base)) == 5 and set(base) <= CORE
        sign = 2 * bit - 1
        expected.remove((omitted, vertex, sign))
        signs = {point: CONFERENCE[omitted][point] for point in base}
        signs[vertex] = sign
        assert len(tally_colors(signs, signs)) == 1
        matrix = maps[index]
        center, center_switch = project(matrix, omitted)
        transformed = {}
        for point, old_sign in signs.items():
            image, point_switch = project(matrix, point)
            transformed[image] = old_sign * point_switch
            if point != vertex:
                row_sign = character(determinant(matrix[:2], matrix[2:])) * center_switch
                assert transformed[image] == row_sign * CONFERENCE[center][image]
        assert len(tally_colors(transformed, transformed)) == 1
        transformed[project(matrix, vertex)[0]] *= -1
        assert len(tally_colors(transformed, transformed)) == 2
        rejected_controls += 1
    assert not expected and len(raw) == 8 * 3906
    print("transferred wrong-sign witnesses", rejected_controls,
          "opposite-sign mutation controls", rejected_controls, "PASS")


def forbidden_masks(pool, color, size):
    masks = []
    for support in combinations(pool, size):
        if all(CONFERENCE[left][right] == color
               for left, right in combinations(support, 2)):
            masks.append(sum(1 << point for point in support))
    return masks


def locally_allowed(pool, conditions):
    completed = {point: [] for point in pool}
    for color, size in conditions:
        for edge in forbidden_masks(pool, color, size):
            last = edge.bit_length() - 1
            completed[last].append(edge ^ (1 << last))

    levels = [[0]] + [[] for _ in pool]
    for point in pool:
        possible = 1 << point
        for size in range(len(pool) - 1, -1, -1):
            for selected in levels[size]:
                if all(selected & prior != prior for prior in completed[point]):
                    levels[size + 1].append(selected | possible)
    return levels


def cross_pool_witness(first_groups, second_groups, second_points, mixed):
    if not first_groups or not second_groups:
        return
    width = (len(second_groups) + 7) // 8
    membership = {1 << point: bytearray(width) for point in second_points}
    for index, group in enumerate(second_groups):
        for point, included in membership.items():
            if group & point:
                included[index // 8] |= 1 << (index % 8)
    membership = {point: int.from_bytes(included, "little") for point, included in membership.items()}
    all_candidates = (1 << len(second_groups)) - 1
    excluded_by = {}
    for left, right in mixed:
        excluded = all_candidates
        while right and excluded:
            point = right & -right
            right ^= point
            excluded &= membership[point]
        if excluded:
            excluded_by[left] = excluded_by.get(left, 0) | excluded

    rules = sorted(excluded_by.items(), key=lambda rule: rule[1].bit_count(), reverse=True)
    for first in first_groups:
        available = all_candidates
        for left, excluded in rules:
            if first & left == left:
                available &= ~excluded
                if not available:
                    break
        if available:
            second = second_groups[(available & -available).bit_length() - 1]
            return first, second


def check_antipodes():
    # Scaling by the square 1/x moves any chosen x to 1.
    red = tuple(sorted(point for point in SQUARES if CONFERENCE[point][1] == 1))
    blue = tuple(sorted(point for point in SQUARES if CONFERENCE[point][1] == -1))
    red_groups = locally_allowed(red, ((1, 3), (-1, 5)))
    blue_groups = locally_allowed(blue, ((1, 4), (-1, 4)))
    red_cap = max(index for index, level in enumerate(red_groups) if level)
    blue_cap = max(index for index, level in enumerate(blue_groups) if level)

    witness = (1, 16, 64, 56, 49, 95, 5, 20, 80, 17, 78, 9, 36, 43, 82, 25, 85, 87, 45, 13)
    assert len(set(witness)) == 20 and set(witness) <= SQUARES
    assert not forbidden_masks(witness, 1, 4) and not forbidden_masks(witness, -1, 5)

    # No cyclic ordering or prefix inequality is used here.
    root_pool = tuple(sorted(SQUARES - {1}))
    forbidden = forbidden_masks(root_pool, 1, 4) + forbidden_masks(root_pool, -1, 5)
    red_domain = sum(1 << point for point in red)
    mixed = [(edge & red_domain, edge & ~red_domain) for edge in forbidden
             if edge & red_domain and edge & ~red_domain]
    witness_mask = sum(1 << point for point in witness if point != 1)
    first_witness = witness_mask & red_domain
    second_witness = witness_mask & ~red_domain
    assert first_witness in red_groups[first_witness.bit_count()]
    assert second_witness in blue_groups[second_witness.bit_count()]
    assert cross_pool_witness([first_witness], [second_witness], blue, mixed) == (
        first_witness, second_witness)
    print("root pools", (len(red), red_cap), (len(blue), blue_cap), "mixed edges", len(mixed))
    for target in (22, 21):
        decisions = 0
        for red_size in range(max(0, target - 1 - blue_cap), min(red_cap, target - 1) + 1):
            blue_size = target - 1 - red_size
            first = red_groups[red_size]
            second = blue_groups[blue_size]
            decisions += len(first) * len(second)
            assert cross_pool_witness(first, second, blue, mixed) is None
        print("no red-four/blue-five-free", target, "set across", decisions, "root split pairs PASS")


def check_double_convention():
    vertices = tuple((point, sign) for point in POINTS for sign in (1, -1))
    neighborhoods = [0] * len(vertices)
    for first, second in combinations(range(len(vertices)), 2):
        left, sign_left = vertices[first]
        right, sign_right = vertices[second]
        base = INFINITY not in (left, right) and (left - right) % PRIME in SQUARES
        left_bit = (sign_left < 0) ^ (left == INFINITY)
        right_bit = (sign_right < 0) ^ (right == INFINITY)
        paper_red = left != right and (base ^ left_bit ^ right_bit)
        assert paper_red == (sign_left * CONFERENCE[left][right] * sign_right == 1)
        if paper_red:
            neighborhoods[first] |= 1 << second
            neighborhoods[second] |= 1 << first
    assert all(neighborhood.bit_count() == 101 for neighborhood in neighborhoods)
    overlaps = Counter((first & second).bit_count() for first, second in combinations(neighborhoods, 2))
    assert overlaps == {0: 102, 50: 20604}
    print("double 204 degrees 101, neighborhood overlap histogram", dict(sorted(overlaps.items())), "PASS")


def count_finite_cliques(color):
    neighbors = tuple(sum(1 << other for other in range(point + 1, PRIME)
                          if CONFERENCE[point][other] == color) for point in range(PRIME))
    counts = [0] * 7

    def visit(remaining, size):
        counts[size] += 1
        if size == 6:
            return
        while remaining:
            choice = remaining & -remaining
            remaining ^= choice
            visit(remaining & neighbors[choice.bit_length() - 1], size + 1)

    visit((1 << PRIME) - 1, 0)
    return counts


def check_counting_and_edits():
    frequencies = Counter()
    for point in range(2, PRIME):
        if CONFERENCE[0][point] != 1 or CONFERENCE[1][point] != 1:
            continue
        common = tuple(candidate for candidate in range(PRIME)
                       if all(CONFERENCE[base][candidate] == 1 for base in (0, 1, point)))
        red_edges = sum(CONFERENCE[left][right] == 1 for left, right in combinations(common, 2))
        frequencies[len(common), red_edges] += 1
    assert frequencies == {(10, 14): 6, (10, 16): 6, (10, 18): 6, (12, 24): 6}
    coherent = {}
    for color in (-1, 1):
        counts = count_finite_cliques(color)
        assert counts[2:] == [2525, 20200, 53025, 36360, 0]
    for size in (4, 5, 6):
        coherent[size] = counts[size - 1] * 2 * 102 // size
    assert (coherent[6] - 4 * coherent[5] + 24 * coherent[4]) == 32 * 540855
    variance = Fraction(4 * 2 * 257550 + coherent[6], 32 ** 2)
    print("coherent four extension profiles over normalized fourth points", sorted(frequencies.items()))
    print("coherent counts", coherent, "exact residual variance", variance, "PASS")

    assert 36360 * 5 // 101 == 1800 and 36360 * 10 // 2525 == 144
    assert max(1800 * (10 + incident) + 144 * (changes - incident)
               for changes in range(103) for incident in range(min(changes, 2) + 1)) == 36000
    minimum_margin = None
    for changes in range(23):
        for incident in range(changes + 1):
            remaining = changes - incident
            for discrepancies in range(11):
                if incident < 10:
                    assert 1800 * (discrepancies + incident) + 144 * remaining < 36360
                    continue
                if remaining <= 10 and discrepancies:
                    continue
                for removed in range(discrepancies, discrepancies + incident + 1):
                    assert removed <= 22
                    edge_minimum = 0
                    if removed >= 20:
                        spectral_bound = Fraction(
                            10 * removed * (removed - 1) - removed * (101 - removed), 40)
                        edge_minimum = spectral_bound.numerator // spectral_bound.denominator + 1
                    margin = 36360 - 1800 * removed + Fraction(288 * edge_minimum, 5) - 144 * remaining
                    assert margin > 0
                    minimum_margin = margin if minimum_margin is None else min(minimum_margin, margin)
    print("up to 22 conditional edits exact parameter minimum margin", minimum_margin, "PASS")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("This audit requires enabled assertions.")
    start = monotonic()
    for name in ("projective_maps.bin", "extensions.bin"):
        print(name, sha256((SPECTRAL / name).read_bytes()).hexdigest())
    check_transfer_and_coverage()
    check_double_convention()
    check_antipodes()
    check_counting_and_edits()
    print(f"all independent checks passed in {monotonic() - start:.3f} seconds")
