"""Generate checked projective images of the rigid core disjoint from infinity,0,1."""
import hashlib
from pathlib import Path

prime = 101
map_count = 4096
core = tuple(range(39)) + (101,)
inverses = [0] + [pow(element, -1, prime) for element in range(1, prime)]
# If g(x)=b+a/(x-p), then g(infinity)=b. To avoid infinity use p outside
# the core. To avoid 0 and 1, their finite preimages must also be outside.
triples = []
for pole in range(39, 101):
    for offset in range(2, 101):
        for scale in range(1, 101):
            if ((pole - scale * inverses[offset]) % 101 >= 39 and
                (pole + scale * inverses[1-offset]) % 101 >= 39):
                triples.append(bytes((pole, offset, scale)))
# Hash ordering spreads adjacent images from the same pole over the list.
triples.sort(key=lambda triple: hashlib.sha256(triple).digest())
print('available projective maps', len(triples))
seen = set()
records = bytearray()
for triple in triples:
    pole, offset, scale = triple
    image = frozenset({offset} | {(offset + scale * inverses[point-pole]) % 101
                                 for point in core[:-1]})
    assert len(image) == 40 and min(image) >= 2
    if image in seen:
        continue
    seen.add(image)
    records.extend(triple)
    if len(seen) == map_count:
        break
if len(records) != 3 * map_count:
    raise RuntimeError('insufficient distinct images')
print('saved distinct maps', len(seen), 'sha256', hashlib.sha256(records).hexdigest())
Path('projective_maps.bin').write_bytes(records)
