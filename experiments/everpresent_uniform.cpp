// Uniform-scale-factor reconstruction of Das, Nasiri & Yazdi, Eqs. 36–42.
// Build: c++ -O3 -std=c++17 experiments/everpresent_uniform.cpp -o /tmp/ep-uniform
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdlib>
#include <iomanip>
#include <iostream>
#include <random>
#include <stdexcept>
#include <vector>

constexpr double pi = 3.14159265358979323846, omega_m = .14, omega_r = 4.15e-5;
constexpr double start = .0001, alpha = .01, solid = 4*pi/3;

struct Cone {
    // q[k] = integral a^4 (eta_now - eta')^k d eta', all positive.
    std::array<double,4> q{};
    double eta = 0, action = 0, lambda = 0;

    double radicand(double a) const {
        const double aa = a*a;
        return omega_r + omega_m*a + lambda/3*aa*aa;
    }

    void slab(double left, double right) {
        const double mid = (left + right)/2, width = right-left;
        const double offset = width/std::sqrt(12.);
        const double t = width/2*(1/std::sqrt(radicand(mid-offset))
                                 +1/std::sqrt(radicand(mid+offset)));
        const double w = mid*mid*mid*mid*t;
        q[3] += t*(3*q[2]+t*(3*q[1]+t*q[0])) + w*t*t*t/4;
        q[2] += t*(2*q[1]+t*q[0]) + w*t*t/3;
        q[1] += t*q[0] + w*t/2;
        q[0] += w;
        eta += t;
    }

    void drift(double left, double right, int parts) {
        for (int j=0; j<parts; ++j)
            slab(left+(right-left)*j/parts, left+(right-left)*(j+1)/parts);
    }

    bool advance(double left, double right, double normal, int quadrature) {
        // With fixed Lambda, physical H^2 decreases with a even for Lambda<0.
        if (radicand(right) <= 0) return false;
        const double before = q[3];
        const int parts = std::max(1, int(std::ceil(80*(right-left)/left))) * quadrature;
        drift(left,right,parts);
        const double delta = solid*(q[3]-before);
        if (!(delta>0 && std::isfinite(delta)))
            throw std::runtime_error("invalid cone-volume increment");
        action += 8*pi*alpha*std::sqrt(delta)*normal;
        lambda = action/(solid*q[3]);
        return radicand(right)>0;
    }
};

struct History {
    Cone cone;
    bool alive = true;
    std::vector<double> eta_at, radial;
    explicit History(const Cone &initial, size_t count):
        cone(initial), eta_at(count), radial(count) {}

    void step(double left, double right, double normal, int quadrature,
              const std::vector<double> &targets) {
        if (!alive) return;
        for (size_t j=0; j<targets.size(); ++j) {
            double a=targets[j];
            if (a>=left && a<right && cone.radicand(a)>0) {
                Cone partial=cone;
                if (a>left) partial.drift(left,a,quadrature);
                eta_at[j]=partial.eta;
                radial[j]=a*a/std::sqrt(cone.radicand(a));
            }
        }
        alive=cone.advance(left,right,normal,quadrature);
    }

    void print(unsigned seed, int mesh) const {
        std::cout << seed << ' ' << mesh << ' ' << alive;
        if (alive) {
            std::cout << ' ' << 100*std::sqrt(cone.radicand(1));
            for (size_t j=0;j<eta_at.size();++j)
                std::cout << ' ' << cone.eta-eta_at[j] << ' ' << radial[j];
        }
        std::cout << '\n';
    }
};

int main(int argc,char **argv) {
    if (argc<3) { std::cerr<<"usage: ep-uniform SEED_COUNT QUADRATURE [redshifts...]\n"; return 2; }
    int n=std::stoi(argv[1]), quad=std::stoi(argv[2]);
    if(n<=0 || quad<=0) return 2;
    std::vector<double> targets;
    for(int j=3;j<argc;++j) {
        double a=1/(1+std::stod(argv[j]));
        if (!(a>=start && a<1)) return 2;
        targets.push_back(a);
    }
    Cone initial;
    initial.drift(0,start,256*quad);
    std::cout<<std::setprecision(16);
    for(int seed=0;seed<n;++seed) {
        std::mt19937_64 rng(seed);
        auto uniform=[&](){ return ((rng() >> 12)+0.5)*0x1p-52; };
        History coarse(initial,targets.size()), fine(initial,targets.size());
        for(int i=1;i<10000 && (coarse.alive || fine.alive);++i) {
            const double left=i/10000., right=(i+1)/10000., mid=(left+right)/2;
            const double radius=std::sqrt(-2*std::log(uniform())), angle=2*pi*uniform();
            const double x=radius*std::cos(angle), y=radius*std::sin(angle);
            coarse.step(left,right,(x+y)/std::sqrt(2.),quad,targets);
            fine.step(left,mid,x,quad,targets);
            fine.step(mid,right,y,quad,targets);
        }
        coarse.print(seed,1);
        fine.print(seed,2);
    }
}
