#include <algorithm>
#include <array>
#include <cstdint>
#include <chrono>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <string_view>

namespace {
using Count = std::uint64_t;
#ifndef CODE_LENGTH
#define CODE_LENGTH 31
#endif
constexpr int length = CODE_LENGTH;
constexpr int half = length / 2;
constexpr Count marker_size() {
    Count best = 0;
    for (int marker = 2; marker <= length-2; ++marker) {
        std::array<Count, length + 1> compositions{};
        compositions[0] = 1;
        for (int k = 1; k <= length - marker - 1; ++k)
            for (int j = 1; j <= marker && j <= k; ++j)
                compositions[k] += compositions[k-j];
        best = std::max(best, compositions[length-marker-1]);
    }
    return best;
}
using Sizes = std::array<Count, length + 1>;

Count checked_add(Count left, Count right) {
    Count result;
    if (__builtin_add_overflow(left, right, &result)) throw std::overflow_error("sum");
    return result;
}

Count checked_product(Count left, Count right) {
    Count result;
    if (__builtin_mul_overflow(left, right, &result)) throw std::overflow_error("product");
    return result;
}

void append_product(Count& accumulator, Count left, Count right) {
    accumulator = checked_add(accumulator, checked_product(left, right));
}

struct Search {
    Sizes left{}, right{}, nodes{}, cuts{};
    Count incumbent = marker_size();
    Count visited = 0, visit_limit = 100000000;
    int seconds = 60;
    std::chrono::steady_clock::time_point start = std::chrono::steady_clock::now();

    Count total(int degree) const {
        Count outcome = 0;
        for (int i = 1; i < degree; ++i) append_product(outcome, left[i], right[degree - i]);
        return outcome;
    }

    // Bound all completions of the prefix at depth d. All indices above d
    // are free, and leftover values in left/right at those indices are ignored.
    Count bound(int d) const {
        Sizes totals{}, constants{}, multipliers{};
        for (int degree = d + 1; degree <= length; ++degree) {
            const int first_fixed = std::max(1, degree - d);
            const int last_fixed = std::min(d, degree - 1);
            Count residual = 0;
            for (int i = first_fixed; i <= last_fixed; ++i) {
                append_product(residual, left[i], right[degree - i]);
            }
            for (int i = d + 1, j = degree - i; i <= j; ++i, --j) {
                if (i == j) {
                    const Count lower = totals[i] / 2;
                    append_product(residual, lower, totals[i] - lower);
                } else {
                    append_product(residual, totals[i], totals[j]);
                }
            }
            constants[degree] = residual;
            totals[degree] = residual;
            if (degree >= length - d) continue;
            for (int i = 1; i <= d && degree - i > d; ++i) {
                append_product(totals[degree], std::max(left[i], right[i]), totals[degree - i]);
            }
        }

        multipliers[length] = 1;
        Count result = constants[length];
        for (int i = length - 1; i > d; --i) {
            Count coeff_left = 0, coeff_right = 0;
            for (int j = 1; j <= d && i + j <= length; ++j) {
                append_product(coeff_left, right[j], multipliers[i + j]);
                append_product(coeff_right, left[j], multipliers[i + j]);
            }
            multipliers[i] = std::max(coeff_left, coeff_right);
            append_product(result, constants[i], multipliers[i]);
        }
        return result;
    }

    bool visit(int d, bool equal_to_swap) {
        if (visited == visit_limit ||
            ((visited & 65535) == 0 && std::chrono::steady_clock::now() - start > std::chrono::seconds(seconds)))
            return false;
        ++visited;
        ++nodes[d];
        const Count ceiling = bound(d);
        if (ceiling < incumbent) {
            ++cuts[d];
            return true;
        }
        if (d == half) {
            if (ceiling > incumbent) {
                incumbent = ceiling;
                std::cout << "IMPROVED " << incumbent << '\n';
            }
            std::cout << "AT LEAST " << ceiling << " midpoint left";
            for (int i = 1; i <= half; ++i) std::cout << ' ' << left[i];
            std::cout << std::endl;
            return true;
        }
        const Count choices = total(d + 1);
        const Count first = equal_to_swap ? (choices + 1)/2 : 0;
        for (Count take_left = first;; ++take_left) {
            left[d + 1] = take_left;
            right[d + 1] = choices - take_left;
            if (!visit(d + 1, equal_to_swap && take_left == choices - take_left)) return false;
            if (take_left == choices) break;
        }
        return true;
    }
};
}  // namespace

int main(int argc, char** argv) {
    if (argc > 3) throw std::invalid_argument("expected optional node limit and seconds");
    Search search;
    if (argc >= 2) search.visit_limit = std::stoull(argv[1]);
    if (argc >= 3) search.seconds = std::stoi(argv[2]);
    search.left[1] = search.right[1] = 1;
    std::cout << "Length " << length << ", marker lower bound " << marker_size()
              << ", symmetry by swapping split lists" << std::endl;
    const bool covered = search.visit(1, true);
    std::cout << "depth visited cut\n";
    for (int d = 1; d <= half; ++d)
        std::cout << d << ' ' << search.nodes[d] << ' ' << search.cuts[d] << '\n';
    std::cout << (covered ? "EXHAUSTED " : "INCOMPLETE ") << "visited " << search.visited
              << ", incumbent " << search.incumbent << '\n';
    return covered ? 0 : 2;
}
