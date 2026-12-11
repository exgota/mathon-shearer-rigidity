// Exhaustive checker. A record (p,b,a) specifies g(x)=b+a/(x-p),
// g(infinity)=b, over F_101. The proof uses only images reconstructed here.
#include <array>
#include <bit>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>

using Word = std::uint64_t;
constexpr int map_count = 4096;

static void require(bool condition, const char* message) {
    if (!condition) throw std::runtime_error(message);
}

static int inverse(int value) {
    for (int i = 1; i < 101; ++i)
        if (i * value % 101 == 1) return i;
    throw std::runtime_error("noninvertible");
}

static std::uint64_t choose(int n, int k) {
    std::uint64_t count = 1;
    for (int i = 1; i <= k; ++i)
        count = count * (n-i+1) / i;
    return count;
}

template<int Words>
struct Coverage {
    using Blocks = std::array<Word, Words>;
    std::array<Blocks, 101> excluded_by{};
    std::array<int, 101> chosen{};
    int omissions;
    std::uint64_t fallback = 0;

    explicit Coverage(int deletions) : omissions(deletions) {
        static_assert(64 * Words <= map_count);
        std::ifstream stream("projective_maps.bin", std::ios::binary);
        require(stream.is_open(), "cannot open map certificate");
        // Even a prefix test must validate the complete fixed-size file.
        for (int block = 0; block < map_count; ++block) {
            const int pole = stream.get(), offset = stream.get(), scale = stream.get();
            require(stream.good(), "truncated map certificate");
            require(39 <= pole && pole <= 100 && 2 <= offset && offset <= 100 &&
                    1 <= scale && scale <= 100, "map parameters");
            std::array<bool, 101> image{};
            image[offset] = true;
            for (int vertex = 0; vertex <= 38; ++vertex) {
                int point = (offset + scale * inverse(vertex + 101 - pole)) % 101;
                require(point >= 2 && !image[point], "invalid image");
                image[point] = true;
            }
            if (block >= 64 * Words) continue;
            for (int point = 2; point <= 100; ++point)
                if (!image[point])
                    excluded_by[point][block / 64] |= Word{1} << (block % 64);
        }
        require(stream.peek() == std::char_traits<char>::eof() && stream.eof() && !stream.bad(),
                "expected exactly 4096 map triples");
    }

    void missing(int last) {
        std::cout << "uncovered infinity 0 1";
        for (int i = 0; i < omissions-4; ++i) std::cout << ' ' << chosen[i];
        std::cout << ' ' << last << std::endl;
        throw std::runtime_error("incomplete family of maps");
    }

    std::uint64_t visit(int start, int remaining, const Blocks &active) {
        if (remaining == 1) {
            for (int last = start; last <= 100; ++last) {
                int word = 0;
                while (word < Words && !(excluded_by[last][word] & active[word])) ++word;
                if (word == Words) missing(last);
                fallback += word > 0;
            }
            return 101 - start;
        }
        std::uint64_t count = 0;
        for (int point = start; point <= 101 - remaining; ++point) {
            chosen[omissions - 3 - remaining] = point;
            Blocks next;
            for (int word = 0; word < Words; ++word)
                next[word] = active[word] & excluded_by[point][word];
            count += visit(point+1, remaining-1, next);
        }
        return count;
    }

    void run() {
        auto start = std::chrono::steady_clock::now();
        Blocks all;
        all.fill(~Word{0});
        auto count = visit(2, omissions-3, all);
        require(count == choose(99, omissions-3), "normalized count");
        std::cout << "omissions=" << omissions << " maps=" << 64*Words
                  << " normalized=" << count << " after_first_word=" << fallback
                  << " seconds=" << std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()
                  << " PASS" << std::endl;
    }
};

int main(int argc, char** argv) {
    try {
        require(argc == 3, "usage: check_coverage omissions words");
        int omitted = std::stoi(argv[1]);
        require(omitted >= 4 && omitted <= 12, "omission count");
        switch (std::stoi(argv[2])) {
            case 1: Coverage<1>(omitted).run(); break;
            case 16: Coverage<16>(omitted).run(); break;
            case 32: Coverage<32>(omitted).run(); break;
            case 64: Coverage<64>(omitted).run(); break;
            default: throw std::runtime_error("invalid word count");
        }
        return 0;
    } catch (const std::exception &error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
