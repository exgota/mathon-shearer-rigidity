// Bound the size of a subset of N_red(0) with no red K4 and no blue K5.
// Order the 50 vertices as 4^0, ..., 4^49 modulo 101.
// A cyclic rotation with every prefix at least as dense as the entire subset
// exists by starting at a minimum partial sum. Every rotation preserves colors.
#include <array>
#include <bit>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>

using Mask = std::uint64_t;
using Neighborhoods = std::array<Mask, 50>;
static void require(bool condition, const char* reason) {
    if (!condition) throw std::runtime_error(reason);
}

struct Search {
    std::array<int, 50> points{};
    Neighborhoods red{}, blue{};
    std::uint64_t nodes = 0;
    int target;
    Mask solution = 0;

    explicit Search(int size) : target(size) {
        std::array<bool, 101> square{}, used{};
        for (int i = 1; i <= 100; ++i) square[i*i % 101] = true;
        int point = 1;
        for (int i = 0; i < 50; ++i) {
            require(square[point] && !used[point], "invalid power cycle");
            points[i] = point;
            used[point] = true;
            point = 4*point % 101;
        }
        require(point == 1 && used == square, "incomplete cycle");
        for (int i = 0; i < 50; ++i)
            for (int j = 0; j < 50; ++j)
                if (i != j)
                    (square[(101 + points[i] - points[j]) % 101] ? red : blue)[i] |= Mask{1}<<j;
    }

    static bool pair(Mask vertices, const Neighborhoods& edges) {
        while (vertices) {
            int point = std::countr_zero(vertices);
            vertices &= vertices - 1;
            if (vertices & edges[point]) return true;
        }
        return false;
    }

    static bool triangle(Mask vertices, const Neighborhoods& edges) {
        while (vertices) {
            int point = std::countr_zero(vertices);
            vertices &= vertices - 1;
            if (pair(vertices & edges[point], edges)) return true;
        }
        return false;
    }

    static bool four(Mask vertices, const Neighborhoods& edges) {
        while (vertices) {
            int point = std::countr_zero(vertices);
            vertices &= vertices - 1;
            if (triangle(vertices & edges[point], edges)) return true;
        }
        return false;
    }

    bool visit(Mask selected, int size, Mask remaining) {
        ++nodes;
        if (size == target) {
            solution = selected;
            return true;
        }
        while (std::popcount(remaining) + size >= target) {
            int point = std::countr_zero(remaining);
            // Prefix [0,point) contains exactly size selected vertices.
            if (point * target > 50 * size) return false;
            remaining &= remaining - 1;
            if (!triangle(red[point] & selected, red) && !four(blue[point] & selected, blue))
                if (visit(selected | (Mask{1} << point), size+1, remaining)) return true;
        }
        return false;
    }

    bool run() {
        auto start = std::chrono::steady_clock::now();
        bool found = visit(0, 0, (Mask{1} << 50) - 1);
        std::cout << "target=" << target << " nodes=" << nodes << " found=" << found
                  << " seconds=" << std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()
                  << " points";
        for (int i = 0; i < 50; ++i)
            if (solution >> i & 1) std::cout << ' ' << points[i];
        std::cout << std::endl;
        return found;
    }
};

int main(int argc, char** argv) {
    for (int index = 1; index < argc; ++index) {
        int target = std::stoi(argv[index]);
        require(1 <= target && target <= 50, "target out of range");
        const bool found = Search(target).run();
        if ((target == 20 && !found) || (target == 21 && found)) {
            std::cerr << "unexpected neighborhood result at size " << target << '\n';
            return 1;
        }
    }
}
