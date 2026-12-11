// Evaluate the even-product identities and direct clique counts separately.
#include <array>
#include <bitset>
#include <cstdint>
#include <iostream>
#include <map>
#include <stdexcept>
#include <utility>
#include <vector>

using Count = std::int64_t;
using Graph = std::array<std::bitset<102>,102>;
using Signs = std::array<int,102>;
using Four = std::array<int,4>;
using Subset = std::array<int,6>;
constexpr int controls = 4;
std::array<Signs,102> matrix{};
std::array<Signs,controls> labeling{};
std::array<std::array<Count,5>,103> binomial{};
std::array<std::array<Count,7>,controls> fourth{}, sixth{};
std::array<Count,7> coherent{};
std::array<std::array<std::array<int,102>,102>,7> pair_balance{};
struct Weight {int exists=0, fives=0, sixes=0;};
std::vector<Weight> weights;

void require(bool condition, const char *message) {
    if (!condition) throw std::runtime_error(message);
}

Count index_four(const Four &four) {
    Count index=0;
    for (int i=0;i<4;++i) index += binomial[four[i]][i+1];
    return index;
}

void record(const Subset& selected, int k, int color) {
    ++coherent[k];
    for (int i=0;i<k;++i) for (int j=i+1;j<k;++j)
        pair_balance[k][selected[i]][selected[j]] += color;
    for (int i=0;i<k-3;++i) for (int j=i+1;j<k-2;++j)
        for (int l=j+1;l<k-1;++l) for (int r=l+1;r<k;++r) {
            const Four four{selected[i],selected[j],selected[l],selected[r]};
            Weight &weight=weights.at(index_four(four));
            if (k==4) ++weight.exists;
            if (k==5) ++weight.fives;
            if (k==6) ++weight.sixes;
            for (int control=0;control<controls;++control) {
                const auto& d=labeling[control];
                int product=d[four[0]]*d[four[1]]*d[four[2]]*d[four[3]];
                product*=matrix[four[0]][four[1]] * matrix[four[2]][four[3]];
                fourth[control][k] += product;
            }
        }
    if (k==6)
        for (int control=0;control<controls;++control) {
            int product=color;
            for (int i=0;i<6;i+=2)
                product*=matrix[selected[i]][selected[i+1]]*labeling[control][selected[i]]*labeling[control][selected[i+1]];
            sixth[control][k]+=product;
        }
}

void derive(Subset& selected, int size, int color, int begin, std::bitset<102> candidates, const Graph& graph) {
    if (size>=4) record(selected,size,color);
    if (size>=6) return;
    for (int next=begin;next<102;++next) {
        if (!candidates[next]) continue;
        selected[size]=next;
        derive(selected,size+1,color,next+1,candidates & graph[next],graph);
    }
}

void count_direct(int size, int begin, const std::bitset<102>& candidates, const Graph& graph,
                  std::array<Count,7>& counts) {
    if (size>=4) ++counts[size];
    if (size==6) return;
    for (int next=begin;next<102;++next)
        if (candidates[next]) count_direct(size+1,next+1,candidates&graph[next],graph,counts);
}

int main() {
    std::array<bool,101> square{};
    for (int i=1;i<=100;++i) square[i*i%101]=true;
    for (int i=0;i<=101;++i) for (int j=0;j<=101;++j) if (i!=j)
        matrix[i][j]=(i==101 || j==101 || square[(i+101-j)%101]) ? 1 : -1;
    for (int n=0;n<=102;++n) {
        binomial[n][0]=1;
        for (int k=1; k<=4 && k<=n; ++k) binomial[n][k]=binomial[n-1][k]+binomial[n-1][k-1];
    }
    weights.resize(binomial[102][4]);
    for (int point=0;point<=101;++point) {
        labeling[0][point]=1;
        labeling[1][point]=point==0 ? -1 : matrix[0][point];
        labeling[2][point]=square[(point*point+2)%101] ? 1 : -1;
        labeling[3][point]=(point%2 ? -1 : 1);
    }
    for (int pivot=0;pivot<=98;++pivot) for (int color : {-1,1}) {
        Graph derived{};
        std::bitset<102> candidates;
        for (int i=pivot+1;i<=101;++i) {
            candidates.set(i);
            for (int j=i+1;j<=101;++j)
                if (matrix[pivot][i]*matrix[pivot][j]*matrix[i][j]==color) derived[i].set(j);
        }
        Subset selected{pivot};
        derive(selected,1,color,pivot+1,candidates,derived);
    }
    std::map<std::pair<int,int>,Count> types;
    for (auto weight : weights) {
        require((weight.exists==1) || (weight.exists==0 && !weight.fives && !weight.sixes), "four indexing");
        if (weight.exists) ++types[{weight.fives,weight.sixes}];
    }
    for (auto [pattern, count] : types)
        std::cout << "extensions b=" << pattern.first << " c=" << pattern.second << " count=" << count << '\n';
    const std::map<std::pair<int,int>,Count> expected{
        {{10,14},257550},{{10,16},257550},{{10,18},257550},{{12,24},257550}};
    require(types==expected,"wrong extension frequencies");
    Count error_sum=0, weighted_error=0, error_square=coherent[6];
    for (auto [pattern, count] : types) {
        int residual=pattern.second - 4*pattern.first + 24;
        error_sum+=count*residual;
        weighted_error+=count*pattern.first*residual;
        error_square+=count*residual*residual;
    }
    require(!error_sum && !weighted_error && error_square==3296640,"regression residual");
    require(coherent[6]-4*coherent[5]+24*coherent[4]==32*540855,"regression constant");
    for (int k=4;k<=6;++k) {
        for (auto row : pair_balance[k]) for (auto coefficient : row)
            require(!coefficient,"unbalanced pair");
        std::cout << "k=" << k << " coherent=" << coherent[k] << " double=" << 2*coherent[k]
                  << " pair balance=0\n";
    }
    for (int control=0;control<controls;++control) {
        std::array<Count,7> counts{};
        for (int color : {-1,1}) {
            Graph graph{};
            for (int i=0;i<=101;++i) for (int j=i+1;j<=101;++j)
                if (labeling[control][i]*matrix[i][j]*labeling[control][j]==color) graph[i].set(j);
            std::bitset<102> all;
            all.set();
            count_direct(0,0,all,graph,counts);
        }
        for (int k=4;k<=6;++k) {
            const auto value = coherent[k]+fourth[control][k]+sixth[control][k];
            require(value==counts[k]*(1<<(k-1)),"counting formula");
            std::cout << "control=" << control << " k=" << k << " observed=" << counts[k]
                      << " quartic=" << fourth[control][k] << " sextic=" << sixth[control][k] << '\n';
        }
        Count error = counts[6] - (2*counts[5] - 6*counts[4] + 540855);
        require(32*error==fourth[control][6]-4*fourth[control][5]+24*fourth[control][4]+sixth[control][6],
                "regression identity");
        std::cout << "control=" << control << " prediction error=" << error << '\n';
    }
    std::cout << "PASS\n";
}
