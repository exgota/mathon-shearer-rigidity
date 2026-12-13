// Independent sign enumeration on A={infinity,0,...,38}, using no CNF or SAT solver.
#include <array>
#include <bit>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <set>
#include <stdexcept>
#include <vector>

using Mask = std::uint64_t;
struct Rule { Mask support, positive; };
std::array<std::vector<Rule>, 40> rules;
std::array<int,40> points{};
std::array<std::array<int,102>,102> matrix{};
std::set<Mask> rows;
std::uint64_t visited = 0, forbidden = 0, valid = 0;

void require(bool value, const char *message) {
    if (!value) throw std::runtime_error(message);
}

void examine(std::array<int,6> indices) {
    // Choose the first sign, target color and infer the remaining signs
    // individually. Reject unless all fifteen pair colors then agree.
    for (int first : {-1,1}) for (int target : {-1,1}) {
        if (indices[0] == 0 && first == -1) continue;
        Mask support=0, positive=0;
        std::array<int,6> signs{};
        bool works = true;
        for (int j=0;j<6;++j) {
            int v = points[indices[j]];
            signs[j] = j ? first*target*matrix[points[indices[0]]][v] : first;
            support |= Mask{1} << indices[j];
            if (signs[j]==1) positive |= Mask{1} << indices[j];
            for (int i=0;i<j;++i)
                if (signs[i] * signs[j] * matrix[points[indices[i]]][v] != target) works=false;
        }
        if (works) {
            rules[indices[5]].push_back({support,positive});
            ++forbidden;
        }
    }
}

void enumerate(int index, Mask assigned) {
    ++visited;
    if (index==40) {
        require(rows.erase(assigned)==1,"noncanonical sign sequence");
        ++valid;
        return;
    }
    for (Mask attempt : {assigned, assigned|(Mask{1}<<index)}) {
        bool legal = true;
        for (auto rule : rules[index])
            if ((attempt & rule.support)==rule.positive) { legal=false; break; }
        if (legal) enumerate(index+1,attempt);
    }
}

bool five(Mask candidates, int need, const std::array<Mask,40> &neighbors) {
    if (!need) return true;
    while (std::popcount(candidates)>=need) {
        int i = std::countr_zero(candidates);
        candidates &= candidates-1;
        if (five(candidates & neighbors[i], need-1, neighbors)) return true;
    }
    return false;
}

int main() {
    auto start = std::chrono::steady_clock::now();
    points[0]=101;
    for (int i=1;i<40;++i) points[i]=i-1;
    std::array<bool,101> square{};
    for (int i=1;i<101;++i) square[i*i%101]=true;
    for (int i=0;i<=101;++i) for (int j=0;j<=101;++j)
        if (i!=j) matrix[i][j] = (i==101 || j==101 || square[(i+101-j)%101]) ? 1 : -1;
    for (int i=0;i<35;++i) for (int j=i+1;j<36;++j) for (int k=j+1;k<37;++k)
        for (int l=k+1;l<38;++l) for (int m=l+1;m<39;++m) for (int n=m+1;n<40;++n)
            examine({i,j,k,l,m,n});
    require(forbidden == 8848, "unexpected number of forbidden patterns");
    int obstructions = 0;
    for (int pivot=39; pivot<=100; ++pivot) {
        Mask row=0;
        const auto &sign = matrix[pivot];
        for (int i=0;i<40;++i) if (sign[points[i]]==1) row |= Mask{1}<<i;
        require(rows.insert(row).second,"repeated row");
        for (int x=39;x<=100;++x) for (int attempt : {-1,1}) {
            if (attempt==sign[x]) continue;
            bool conflict = false;
            for (int target : {-1,1}) {
                Mask candidates=0;
                std::array<Mask,40> neighbors{};
                for (int i=0;i<40;++i) {
                    int u=points[i];
                    if (attempt * sign[u] * matrix[x][u]==target) candidates |= Mask{1}<<i;
                    for (int j=i+1;j<40;++j) {
                        int v=points[j];
                        if (sign[u]*sign[v]*matrix[u][v]==target) neighbors[i] |= Mask{1}<<j;
                    }
                }
                if (five(candidates,5,neighbors)) conflict=true;
            }
            require(conflict,"wrong sign escaped");
            ++obstructions;
        }
    }
    require(obstructions == 3906, "unexpected number of one-point obstructions");
    enumerate(1,1);
    require(visited == 2852742, "unexpected number of signing prefixes");
    require(rows.empty() && valid==62,"unexpected missing rows");
    std::cout << "forbidden patterns=" << forbidden << " visited=" << visited
              << " canonical=" << valid << " single-point obstructions=" << obstructions
              << " seconds=" << std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()
              << " PASS\n";
}
