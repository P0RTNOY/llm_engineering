#include <iostream>
#include <iomanip>
#include <chrono>
#include <cstdint>

static inline double calculate(uint64_t iterations, double p1, double p2) noexcept {
    double result = 1.0;
    double dd = p1; // dd = i * p1 for current i
    const uint64_t n = iterations / 8;
    const uint64_t rem = iterations % 8;

    for (uint64_t k = 0; k < n; ++k) {
        double jm = dd - p2; result -= 1.0 / jm; double jp = dd + p2; result += 1.0 / jp; dd += p1;
        jm = dd - p2; result -= 1.0 / jm; jp = dd + p2; result += 1.0 / jp; dd += p1;
        jm = dd - p2; result -= 1.0 / jm; jp = dd + p2; result += 1.0 / jp; dd += p1;
        jm = dd - p2; result -= 1.0 / jm; jp = dd + p2; result += 1.0 / jp; dd += p1;
        jm = dd - p2; result -= 1.0 / jm; jp = dd + p2; result += 1.0 / jp; dd += p1;
        jm = dd - p2; result -= 1.0 / jm; jp = dd + p2; result += 1.0 / jp; dd += p1;
        jm = dd - p2; result -= 1.0 / jm; jp = dd + p2; result += 1.0 / jp; dd += p1;
        jm = dd - p2; result -= 1.0 / jm; jp = dd + p2; result += 1.0 / jp; dd += p1;
    }
    for (uint64_t t = 0; t < rem; ++t) {
        double jm = dd - p2;
        result -= 1.0 / jm;
        double jp = dd + p2;
        result += 1.0 / jp;
        dd += p1;
    }
    return result;
}

int main() {
    using namespace std;

    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    auto start_time = chrono::high_resolution_clock::now();
    double result = calculate(200000000ull, 4.0, 1.0) * 4.0;
    auto end_time = chrono::high_resolution_clock::now();

    double elapsed = chrono::duration<double>(end_time - start_time).count();

    cout.setf(ios::fixed);
    cout << "Result: " << setprecision(12) << result << '\n';
    cout << "Execution Time: " << setprecision(6) << elapsed << " seconds\n";

    return 0;
}