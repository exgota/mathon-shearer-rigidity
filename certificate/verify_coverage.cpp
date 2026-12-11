// Alternate covering check. Reconstruct g(A) via the inverse map on every
// point, use optional S_3 normalization, cover all last choices by a union.
#include <algorithm>
#include <array>
#include <bit>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using Word = std::uint64_t;
struct Set {
    Word low = 0, high = 0;
    void insert(int x) {
        if (x<64) low |= Word{1} << x;
        else high |= Word{1} << (x-64);
    }
    bool contains(int x) const {
        return x<64 ? (low >> x & 1) : (high >> (x-64) & 1);
    }
    void erase(const Set& other) {
        low &= ~other.low;
        high &= ~other.high;
    }
    bool empty() const { return !low && !high; }
    int size() const {return std::popcount(low) + std::popcount(high);}
    int first() const {return low ? std::countr_zero(low) : 64 + std::countr_zero(high);}
    void remove_first() {
        if (low) low &= low-1;
        else high &= high-1;
    }
};

int normalize(int x) { return (x % 101 + 101) % 101; }
int invert(int x) {
    if (normalize(x)==0) throw std::runtime_error("zero inverse");
    int value = 1;
    for (int i=0; i<99; ++i) value = normalize(value * x);
    return value;
}
int least_image(int x) {
    return std::min({x, normalize(1-x), invert(x), invert(1-x),
                     normalize(1-invert(x)), normalize(1-invert(1-x))});
}

constexpr int map_count = 4096;
using Index = std::array<Word,map_count/64>;
std::array<Index,101> containing{};
std::vector<Set> blocks;
std::array<int,101> prefix{};
int words = 0, total = 0;
std::uint64_t tested = 0, unions = 0;

void load() {
    std::ifstream input("projective_maps.bin", std::ios::binary | std::ios::ate);
    if (!input || input.tellg() != std::streamoff(3*map_count))
        throw std::runtime_error("expected exactly 4096 map triples");
    input.seekg(0);
    for (int record=0; record<map_count; ++record) {
        int pole = input.get(), offset = input.get(), scale = input.get();
        if (pole<39 || pole>100 || offset<2 || offset>100 || scale<1 || scale>100)
            throw std::runtime_error("invalid parameters");
        Set outside;
        // x is outside g(A) if it has a finite preimage not among 0..38.
        for (int x=0; x<101; ++x)
            if (x!=offset && normalize(pole + scale * invert(x-offset)) >= 39)
                outside.insert(x);
        if (outside.size()!=61 || !outside.contains(0) || !outside.contains(1))
            throw std::runtime_error("incorrect inverse image");
        if (record >= words*64) continue; // Controls can use a prefix of the validated file.
        blocks.push_back(outside);
        for (int x=2; x<=100; ++x)
            if (outside.contains(x)) containing[x][record/64] |= Word{1} << (record%64);
    }
    if (input.peek() != std::char_traits<char>::eof() || !input.eof() || input.bad())
        throw std::runtime_error("unexpected end of map certificate or trailing data");
}

void visit(Set available, const Index &active, int more) {
    if (more == 1) {
        tested += available.size();
        ++unions;
        for (int word=0; word<words; ++word)
            for (Word mask=active[word]; mask; mask &= mask-1) {
                available.erase(blocks[word*64 + std::countr_zero(mask)]);
                if (available.empty()) return;
            }
        std::cerr << "missing infinity 0 1";
        for (int i=0; i<total-4; ++i) std::cerr << ' ' << prefix[i];
        std::cerr << ' ' << available.first() << std::endl;
        throw std::runtime_error("insufficient coverage");
    }
    while (available.size() >= more) {
        int next = available.first();
        prefix[total - 3 - more] = next;
        available.remove_first();
        Index refined;
        for (int i=0; i<words; ++i) refined[i] = active[i] & containing[next][i];
        visit(available, refined, more-1);
    }
}

std::uint64_t choose(int n, int k) {
    std::uint64_t value = 1;
    for (int i=1; i<=k; ++i) value = value*(n+1-i)/i;
    return value;
}

int main(int argc, char** argv) try {
    if (argc!=4) return 2;
    total = std::stoi(argv[1]);
    words = std::stoi(argv[2]);
    bool reduce = std::stoi(argv[3]) != 0;
    if (total < 5 || total>12 || words<1 || words>map_count/64) return 2;
    auto start = std::chrono::steady_clock::now();
    load();
    std::uint64_t expected = 0;
    for (int first=2; first<=100; ++first) {
        if (reduce && least_image(first)!=first) continue;
        Set choices;
        for (int x=first+1; x<=100; ++x)
            if (!reduce || least_image(x)>=first) choices.insert(x);
        if (choices.size()<total-4) continue;
        expected += choose(choices.size(),total-4);
        prefix[0] = first;
        visit(choices, containing[first], total-4);
    }
    auto full = choose(99,total-3);
    if (tested!=expected || (!reduce && tested!=full) || (reduce && tested*6 < full))
        throw std::runtime_error("wrong count");
    std::cout << "omissions=" << total << " maps=" << words*64 << " S3=" << reduce
              << " sets=" << tested << " before_S3=" << full << " unions=" << unions
              << " seconds=" << std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()
              << " PASS\n";
    return 0;
} catch (const std::exception& error) {
    std::cerr << error.what() << '\n';
    return 1;
}
