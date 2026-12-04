#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string_view>

namespace {
using Count = std::uint64_t;
constexpr int length = 30;
constexpr int half = 15;
constexpr Count proposed_maximum = 7555935;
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
    bool retain_ties = false;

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

    void visit(int d) {
        ++nodes[d];
        const Count ceiling = bound(d);
        if (ceiling < proposed_maximum || (!retain_ties && ceiling == proposed_maximum)) {
            ++cuts[d];
            return;
        }
        if (d == half) {
            if (ceiling != proposed_maximum) {
                throw std::runtime_error("unresolved half-depth prefix");
            }
            std::cout << "TIE early left";
            for (int i = 1; i <= half; ++i) std::cout << ' ' << left[i];
            std::cout << '\n';
            return;
        }
        // The terms in S_{d+1} have indices at most d.
        const Count choices = total(d + 1);
        for (Count take_left = 0;; ++take_left) {
            left[d + 1] = take_left;
            right[d + 1] = choices - take_left;
            visit(d + 1);
            if (take_left == choices) break;
        }
    }
};
}  // namespace

int main(int argc, char** argv) {
    Search search;
    if (argc == 2 && std::string_view(argv[1]) == "--retain-ties") {
        search.retain_ties = true;
    } else if (argc != 1) {
        throw std::invalid_argument("expected no arguments or --retain-ties");
    }
    search.left[1] = search.right[1] = 1;
    search.visit(1);
    std::cout << "depth visited cut\n";
    for (int d = 1; d <= half; ++d) {
        std::cout << d << ' ' << search.nodes[d] << ' ' << search.cuts[d] << '\n';
    }
    std::cout << "All integer profiles bounded above by " << proposed_maximum << '\n';
}
