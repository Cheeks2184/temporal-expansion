// Independent log-mass integration of the release's individual paired draws.
// Included by the native test driver after wrapper.hpp and standard headers.
namespace lens_draws {
struct Draw {
    Clusters::Cluster& cluster;
    double critical_density, concentration, concentration500, aperture, xray_mass;

    Draw(Clusters::Cluster& lens, size_t index) : cluster(lens) {
        const size_t x = 10 * index;  // sampling stride in the released mass mixture
        const Clusters::NuisanceParameters& nuisance = *lens.for_integrals.nuisance;
        const size_t c = index % nuisance.lensing_concentrations.size();
        critical_density = lens.for_integrals.rho_c;
        concentration = nuisance.lensing_concentrations[c];
        concentration500 = nuisance.lensing_concentrations500[c];
        aperture = lens.xray.lens_cal_radius[x] / lens.xray.conv.distance;
        xray_mass = lens.xray.mass[x].mass(lens.xray.lens_cal_radius[x]) / lens.xray.conv.mtot;
        if (!(xray_mass > 0 && aperture > 0 && std::isfinite(xray_mass)))
            throw std::runtime_error("invalid paired aperture or mass");
    }

    double ratio(double log_mass, Clusters::NFWmodel& model) const {
        const double r500 = std::pow(3*std::exp(log_mass)/(4*Clusters::pi*500*critical_density), .33333);
        model.set_from_rs_c_rhocr(r500/concentration500, concentration, critical_density);
        const double value = std::log(model.mass(aperture)/xray_mass);
        if (!std::isfinite(value)) throw std::runtime_error("invalid native log mass ratio");
        return value;
    }

    double likelihood(double log_mass, double center, double scatter) const {
        Clusters::NFWmodel model;
        const double residual = (ratio(log_mass, model) - center)/scatter;
        const double chi2 = cluster.lensing.chisq(model);
        if (!(chi2 >= 0 && std::isfinite(chi2))) throw std::runtime_error("invalid shear response");
        return std::exp(-.5*(chi2 + residual*residual))/scatter;
    }

    double clipped_mass(double target, double minimum, double maximum) const {
        if (target <= minimum) return 30.;
        if (target >= maximum) return 39.;
        double low = 30., high = 39.;
        Clusters::NFWmodel model;
        for (int i=0; i<48; ++i) {
            const double mid = (low+high)/2;
            if (ratio(mid, model) < target) low = mid;
            else high = mid;
        }
        return (low+high)/2;
    }
};

// Export the release's binary64 geometry once, before enclosing the analytic
// mass-dependent response. The central native values check the reconstruction.
void geometry(Clusters::ClusterVector& lenses) {
    for (size_t i=0; i<lenses.size(); ++i) {
        Clusters::Cluster& lens = *lenses[i];
        const Clusters::LensingMeasurements& data = lens.lensing;
        const size_t count = (lens.xray.mass.size()+9)/10;
        std::cout << "lens " << i << ' ' << count << ' ' << data.shear.size()
                  << ' ' << data.betas << ' ' << data.betas2 << ' ' << data.Sigmacrit
                  << ' ' << lens.for_integrals.lncalibration << '\n';
        for (size_t j=0; j<data.shear.size(); ++j) {
            const Clusters::ShearMeasurement& s = data.shear[j];
            std::cout << "radius " << s.r_Mpc << ' ' << s.g << ' ' << s.sigma2_g << '\n';
        }
        for (size_t d=0; d<count; ++d) {
            Draw draw(lens, d);
            Clusters::NFWmodel model;
            const double check = draw.ratio(34.5, model);
            std::cout << "draw " << draw.critical_density << ' ' << draw.concentration
                      << ' ' << draw.concentration500 << ' ' << draw.aperture
                      << ' ' << draw.xray_mass << ' ' << check << ' ' << data.chisq(model) << '\n';
        }
    }
}

// Each row preserves one released mass/concentration pair. The calibration
// center comes from the native model and is kept separate from the mass ratio.
void mass_tables(Clusters::ClusterVector& lenses) {
    int panels;
    if (!(std::cin >> panels) || panels < 2 || panels > 2048)
        throw std::runtime_error("invalid mass mesh");
    for (size_t i=0; i<lenses.size(); ++i) {
        Clusters::Cluster& lens = *lenses[i];
        for (size_t d=0; 10*d<lens.xray.mass.size(); ++d) {
            Draw draw(lens, d);
            std::cout << i << ' ' << d << ' ' << lens.for_integrals.lncalibration;
            for (int j=0; j<=panels; ++j) {
                Clusters::NFWmodel model;
                const double ratio = draw.ratio(30.+9.*j/panels, model);
                const double chi2 = lens.lensing.chisq(model);
                if (!(chi2 >= 0 && std::isfinite(chi2)))
                    throw std::runtime_error("invalid native shear on mass table");
                std::cout << ' ' << ratio << ' ' << chi2;
            }
            std::cout << '\n';
        }
    }
}

void evaluate(Clusters::ClusterVector& lenses) {
    std::vector<std::vector<Draw> > draws(lenses.size());
    std::cout << std::setprecision(17);
    for (size_t i=0; i<lenses.size(); ++i) {
        Clusters::Cluster& lens = *lenses[i];
        double mass;
        if (!(std::cin >> mass) || !(mass >= 30 && mass <= 39))
            throw std::runtime_error("invalid released lens mass");
        const double original = lens.lnP_lensing_integrand(mass);
        double sum = 0.;
        for (size_t d=0; 10*d < lens.xray.mass.size(); ++d) {
            draws[i].push_back(Draw(lens, d));
            sum += draws[i].back().likelihood(mass, lens.for_integrals.lncalibration,
                                              lens.for_integrals.nuisance->calibration_scatter);
        }
        std::cout << original << ' ' << std::log(sum/draws[i].size()) << '\n';
    }
    // Each additional row carries one normalized mass rule in the original
    // coordinate. Endpoints are draw-specific, so even narrow peaks are sampled.
    double offset, scatter;
    int order;
    while (std::cin >> offset) {
        if (!(std::cin >> scatter >> order) || !(scatter > 0 && std::isfinite(scatter))
            || !std::isfinite(offset) || order < 1 || order > 256)
            throw std::runtime_error("invalid lens quadrature");
        std::vector<double> nodes(order), weights(order);
        for (int j=0; j<order; ++j) {
            if (!(std::cin >> nodes[j] >> weights[j]) || !(std::abs(nodes[j]) < 1 && weights[j] > 0))
                throw std::runtime_error("invalid lens quadrature node");
        }
        for (size_t i=0; i<lenses.size(); ++i) {
            const double center = lenses[i]->for_integrals.lncalibration + offset;
            double integral = 0.;
            for (size_t d=0; d<draws[i].size(); ++d) {
                const Draw& draw = draws[i][d];
                Clusters::NFWmodel model;
                const double minimum = draw.ratio(30., model), maximum = draw.ratio(39., model);
                if (!(minimum < maximum)) throw std::runtime_error("invalid mass interval");
                const double low = draw.clipped_mass(center-12*scatter, minimum, maximum);
                const double high = draw.clipped_mass(center+12*scatter, minimum, maximum);
                if (low == high) continue;
                const double half = (high-low)/2, mid = (high+low)/2;
                double sum = 0.;
                for (int j=0; j<order; ++j)
                    sum += weights[j]*draw.likelihood(mid+half*nodes[j], center, scatter);
                integral += half*sum;
            }
            std::cout << std::log(integral/(9*draws[i].size())) << ' ';
        }
        std::cout << '\n';
    }
    if (!std::cin.eof()) throw std::runtime_error("invalid draw queries");
}
}
