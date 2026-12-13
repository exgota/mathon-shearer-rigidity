// Independent replay of the 21-point obstruction. Enumerate all forbidden
// hyperedges via Euler's criterion in a different cyclic order. A prefix
// violating 50 * selected >= 21 * length can be skipped after rotation.
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

using Word = std::uint64_t;
std::array<int,50> labels{};
std::array<std::vector<Word>,50> forbidden;
std::uint64_t nodes = 0;

int color(int first, int second) {
    int value = 1;
    for (int exponent = 0; exponent < 50; ++exponent)
        value = (value * (labels[first] - labels[second] + 101)) % 101;
    if (value != 1 && value != 100) throw std::runtime_error("repeated point");
    return value;
}

std::uint64_t generate(int sign, int need, int start, Word marked) {
    std::uint64_t count = 0;
    for (int i = start; i <= 50 - need; ++i) {
        bool good = true;
        for (int j = 0; j < i; ++j)
            if ((marked >> j & 1) && color(j,i) != sign) {good = false; break;}
        if (!good) continue;
        if (need == 1) {
            forbidden[i].push_back(marked);
            ++count;
        } else count += generate(sign, need - 1, i + 1, marked | (Word{1} << i));
    }
    return count;
}

void exclude(int prefix, int size, Word marked) {
    if (50 * size < 21 * prefix) return;
    if (size == 21) throw std::runtime_error("found an admissible 21-set");
    if (prefix == 50) return;
    ++nodes;
    exclude(prefix+1, size, marked);
    for (Word edge : forbidden[prefix]) if ((edge & marked) == edge) return;
    exclude(prefix+1, size+1, marked | (Word{1} << prefix));
}

int main() {
    labels[0] = 1;
    for (int i=1; i<50; ++i) {
        labels[i] = (22*labels[i-1])%101;
        if (labels[i] == 1) throw std::runtime_error("short cycle");
    }
    if (labels.back()*22%101 != 1 || 27*27%101 != 22)
        throw std::runtime_error("bad cyclic generator");
    const auto red_fours = generate(1, 4, 0, 0);
    const auto blue_fives = generate(100, 5, 0, 0);
    std::cout << "red fours " << red_fours << " blue fives " << blue_fives << std::endl;
    if (red_fours != 1800 || blue_fives != 960)
        throw std::runtime_error("unexpected forbidden set counts");
    exclude(0,0,0);
    if (nodes != 1439729) throw std::runtime_error("unexpected number of branching nodes");
    std::cout << "no compatible 21-set, binary decisions " << nodes << " PASS\n";
}
