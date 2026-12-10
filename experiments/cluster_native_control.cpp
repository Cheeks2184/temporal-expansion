// Fixed-point control for the pinned Mantz et al. likelihood (note 297).
// Link to the upstream sources listed in the reproduction instructions.
#include "wrapper.hpp"
#include <cmath>
#include <iomanip>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>
#include "cluster_native_lens_draws.hpp"

namespace {
const double light_speed = 299792.458; // km/s
double reference_beta = 1.0;
bool all_nuisance_control = false;

// Physical densities are in units of the critical density for h=1.
bool trained = false;
double h0, physical_matter, physical_radiation, present_negative_w, baryon_fraction, helium_fraction;

double expansion(double z) {
    if (trained) {
        const double ratio = 1 + z;
        const double dark = h0*h0 - physical_matter - physical_radiation;
        return 100*std::sqrt(physical_matter*std::pow(ratio, 3)
                             + physical_radiation*std::pow(ratio, 4)
                             + dark/std::sqrt(present_negative_w + (1-present_negative_w)/std::pow(ratio, 6)));
    }
    return 70.0 * std::sqrt(0.3 * std::pow(1 + z, 3) + 0.7);
}

double angular_distance(double from, double to) {
    // Only the ratio of these two sentinel values is used. Its arbitrary
    // positive normalization must cancel in the native reduced shear.
    if (to == 1.0e12) return from == 0.0 ? 1.0 : reference_beta;
    const int panels = trained ? 512 : 128;
    const double dz = (to - from) / panels;
    double total = 0.0;
    for (int i = 0; i <= panels; ++i) {
        const int weight = (i == 0 || i == panels) ? 1 : (i % 2 ? 4 : 2);
        total += weight / expansion(from + i * dz);
    }
    return light_speed * dz * total / (3.0 * (1 + to));
}

// Prepare the released per-cluster mass integrand once at a given geometry
// and shared calibration. Each output column follows a named catalog lens.
void lens_mass_queries(const std::string& catalog, bool draw_queries, bool mass_tables, bool geometry) {
    Clusters::ClusterModel model;
    func2 distance_function = angular_distance;
    if (!model.init(distance_function, "")) throw std::runtime_error("lens model initialization");
    model.set_from_YHe(helium_fraction);
    Clusters::NuisanceParameters nuisance;
    double calibration, evolution, scatter, systematic, systematic_evolution;
    if (!(std::cin >> calibration >> evolution >> scatter >> systematic >> systematic_evolution)
        || !(scatter > 0)) throw std::runtime_error("invalid lens calibration");
    nuisance.load_parameters(1., calibration, evolution, scatter, systematic, systematic_evolution);
    Clusters::Dataset data;
    data.use_fgas = false;
    data.do_lensing_calibration = true;
    if (!data.init(catalog) || data.size() != 44) throw std::runtime_error("invalid lens catalog");
    Clusters::ClusterVector lenses;
    for (size_t i = 0; i < data.size(); ++i) {
        Clusters::Cluster& cluster = *data.clusters[i];
        if (!cluster.load_parameters(34.)) continue;
        if (!cluster.xray.has_mass_data() || !(nuisance.calibration_z(cluster.z) > 0))
            throw std::runtime_error("invalid mass calibration");
        const double z = cluster.z, da = angular_distance(0., z);
        const double rhocr = 2.77536627e11 * std::pow(expansion(z)/100., 2);
        // lnP sets the native X-ray conversion, source distances and integrand state.
        cluster.lnP(model, nuisance, da, da*std::pow(1+z, 2), rhocr);
        lenses.push_back(&cluster);
        std::cout << cluster.name << ' ';
    }
    if (lenses.size() != 12) throw std::runtime_error("expected twelve paired lenses");
    std::cout << '\n' << std::setprecision(17);
    if (geometry) {
        lens_draws::geometry(lenses);
    } else if (mass_tables) {
        lens_draws::mass_tables(lenses);
    } else if (draw_queries) {
        lens_draws::evaluate(lenses);
    } else {
        double log_mass;
        while (std::cin >> log_mass) {
            if (!(log_mass >= 30 && log_mass <= 39)) throw std::runtime_error("mass outside prior");
            for (size_t i = 0; i < lenses.size(); ++i)
                std::cout << lenses[i]->lnP_lensing_integrand(log_mass) << ' ';
            std::cout << '\n';
        }
        if (!std::cin.eof()) throw std::runtime_error("invalid lens mass query");
    }
    for (size_t i = 0; i < data.size(); ++i) delete data.clusters[i];
}

void evaluate(const std::string& catalog, bool calibration, bool fractions, bool release_centers,
              bool gas_queries = false) {
    Clusters::Wrapper model;
    if (!model.init(angular_distance, "")) throw std::runtime_error("model initialization");
    model.set_data_options(calibration, fractions);
    model.set_massPivot(3.0e14);
    if (!model.load_data(catalog) || model.num_clusters() != 44)
        throw std::runtime_error("expected the pinned 44-cluster sample");
    const int count = model.num_clusters();
    std::vector<double> background(3 * count);
    for (int i = 0; i < count; ++i) {
        const double z = model.get_redshift(0, i);
        const double distance = angular_distance(0, z);
        background[i] = distance;                        // Mpc
        background[count + i] = distance * std::pow(1 + z, 2);
        background[2 * count + i] = 2.77536627e11 * std::pow(expansion(z) / 100, 2);
    }
    // Pure reference geometry, common composition, and the archived reference point.
    // The final twelve entries are lens log masses in native catalog order.
    const double defaults[] = {
        .848, 0, 0, 0, .05, .390, 1.065, 0, .16, .24, -1, -1, -1,
        1, .95, 0, .17, .96, -.09,
        34.8, 34.9, 34.3, 34.4, 34.1, 34.2, 34.3, 34.2, 34.3, 33.8, 35., 33.9
    };
    std::vector<double> nuisance(defaults, defaults + sizeof(defaults) / sizeof(defaults[0]));
    if (trained) {
        nuisance[8] = baryon_fraction;
        nuisance[9] = helium_fraction;
    }
    // Keep the archived control reproducible. Two lens-mass centers differ
    // from the release; the remaining ten match its initialization.
    if (release_centers) {
        nuisance[19 + 5] = 33.8;
        nuisance[19 + 8] = 34.2;
    }
    if (gas_queries) {
        // Each row supplies U0, A, gas evolution, scatter, the two slopes,
        // mass trend, calibration and calibration evolution. The native
        // nonthermal multiplier represents A only in this gas-only evaluation.
        const int slots[] = {0, 13, 1, 4, 5, 6, 7, 14, 15};
        std::string line;
        while (std::getline(std::cin >> std::ws, line)) {
            std::istringstream row(line);
            for (int j = 0; j < 9; ++j)
                if (!(row >> nuisance[slots[j]]) || !std::isfinite(nuisance[slots[j]]))
                    throw std::runtime_error("invalid gas query");
            std::string extra;
            if (row >> extra || !model.load_parameters(nuisance))
                throw std::runtime_error("invalid gas parameters");
            const double value = model.lnP(background);
            if (!std::isfinite(value)) throw std::runtime_error("nonfinite native gas response");
            std::cout << std::setprecision(17) << value << '\n';
        }
        if (!std::cin.eof()) throw std::runtime_error("failed to read gas queries");
        return;
    }
    for (int point = 0; point < (all_nuisance_control ? 3 : 2); ++point) {
        if (point == 1) {
            nuisance[7] = .15;  // mass slope
            nuisance[15] = .02; // mass calibration evolution
        }
        if (point == 2) {
            // All ten shared coordinates vary together at the registered control.
            nuisance[1] = -.025; nuisance[4] = .08; nuisance[5] = .43;
            nuisance[6] = 1.11; nuisance[7] = -.12;
            nuisance[14] = 1.04; nuisance[15] = .03; nuisance[16] = .23;
            nuisance[17] = 1.02; nuisance[18] = -.04;
        }
        if (!model.load_parameters(nuisance)) throw std::runtime_error("invalid nuisance point");
        const double value = model.lnP(background);
        if (!std::isfinite(value)) throw std::runtime_error("nonfinite log likelihood");
        std::cout << point << ' ' << fractions << ' ' << calibration << ' '
                  << reference_beta << ' ' << value << '\n';
    }
}
} // namespace

int main(int argc, char** argv) {
    if (argc == 2 && std::string(argv[1]) == "--projection-endpoints") {
        // Isolate the release's binary64 projection from geometry and mass conversion.
        double x;
        std::cout << std::setprecision(17);
        while (std::cin >> x) {
            if (!(x > 0 && std::isfinite(x))) return 2;
            std::cout << Clusters::NFWmodel::unn_kappa(x) << ' '
                      << Clusters::NFWmodel::unn_shear(x) << '\n';
        }
        return std::cin.eof() ? 0 : 2;
    }
    bool release_centers = false;
    bool gas_queries = false, lens_queries = false, draw_queries = false, mass_tables = false, geometry = false;
    if (argc < 2) {
        std::cerr << "Pass the pinned data/fgas.dat path.\n";
        return 2;
    }
    for (int i=2; i<argc; ++i) {
        const std::string option(argv[i]);
        if (option == "--release-centers") release_centers = true;
        else if (option == "--all-nuisance-control") all_nuisance_control = true;
        else if (option == "--trained-background") trained = true;
        else if (option == "--lens-geometry") geometry = true;
        else if (option == "--lens-mass-tables") mass_tables = true;
        else if (option == "--lens-draw-queries") draw_queries = true;
        else if (option == "--lens-queries") lens_queries = true;
        else if (option == "--gas-queries") gas_queries = true;
        else throw std::runtime_error("unrecognized control option");
    }
    if (trained && (!(std::cin >> h0 >> physical_matter >> physical_radiation >> present_negative_w
                              >> baryon_fraction >> helium_fraction)
                    || !(h0>0 && physical_matter>0 && physical_radiation>=0 &&
                         h0*h0>physical_matter+physical_radiation && present_negative_w>0 && present_negative_w<=1 &&
                         baryon_fraction>0 && baryon_fraction<1 && helium_fraction>0 &&
                         helium_fraction<1)))
        throw std::runtime_error("invalid trained background inputs");
    if (lens_queries || draw_queries || mass_tables || geometry) {
        if (!trained || gas_queries) throw std::runtime_error("lens queries require trained geometry");
        lens_mass_queries(argv[1], draw_queries, mass_tables, geometry);
        return 0;
    }
    if (gas_queries) {
        evaluate(argv[1], false, true, release_centers, true);
        return 0;
    }
    std::cout << std::setprecision(14) << "point gas lens beta_ref lnL\n";
    evaluate(argv[1], false, true, release_centers);
    evaluate(argv[1], true, false, release_centers);
    evaluate(argv[1], true, true, release_centers);
    reference_beta = .8;
    evaluate(argv[1], true, true, release_centers);
}
