// Feed the registered Gaussian E spectrum to KCAP's unmodified harmonic operator.
#include "COSEBIs.h"
#include <cmath>
#include <iomanip>
#include <iostream>
#include <vector>

int main(int argc, char** argv) {
    if (argc != 3) {
        std::cerr << "Usage: kids_native_filter WEIGHT_DIRECTORY ROOT_TABLE_DIRECTORY\n";
        return 2;
    }
    COSEBIs survey(5, 0.5, 300.0, 1, argv[1], argv[2], ".");
    const double pi_value = std::acos(-1.0);
    const double width = 10 * pi_value / 10800;
    for (int count : {4097, 8193}) {
        std::vector<double> log_ell(count);
        std::vector<double> power(count);
        for (int j = 0; j < count; ++j) {
            log_ell[j] = std::log(1e6) * j / (count - 1);
            const double argument = width * std::exp(log_ell[j]);
            power[j] = 2 * pi_value * width * width * std::exp(-argument * argument / 2);
        }
        survey.setPower_single(log_ell, power);
        matrix modes = survey.calEn();
        for (int n = 0; n < 5; ++n) {
            std::cout << count << ' ' << n + 1 << ' ' << std::setprecision(17)
                      << modes.get(n) << '\n';
        }
    }
}
