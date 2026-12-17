#pragma once

#include "../generated/config_mixer.hpp"
#include "../options.hpp"

namespace leapfrog {
namespace internal {

template<typename Config>
concept TbSimulationEnabled = RunDemographicProjection<Config>
    && RunHivSimulation<Config> && RunChildModel<Config> && RunTb<Config>;

template<typename Config>
struct TbSimulation {
  TbSimulation(...) {};
};

template<TbSimulationEnabled Config>
struct TbSimulation<Config> {
  using real_type = typename Config::real_type;
  using ModelVariant = typename Config::ModelVariant;
  using SS = Config::SS;
  using Pars = Config::Pars;
  using State = Config::State;
  using Intermediate = Config::Intermediate;
  using Args = Config::Args;

private:
  static constexpr int NS = SS::NS;
  static constexpr int pAG = SS::pAG;

  const int t;
  const Pars& pars;
  const State& state_curr;
  State& state_next;
  Intermediate& intermediate;
  const Options<real_type>& opts;

public:
  TbSimulation(Args& args):
    t(args.t),
    pars(args.pars),
    state_curr(args.state_curr),
    state_next(args.state_next),
    intermediate(args.intermediate),
    opts(args.opts)
  {};

  // Placeholder: copies the example input for this time step into the
  // example output until the TB model is implemented.
  void run_tb_simulation() {
    const auto& p_tb = pars.tb;
    auto& n_tb = state_next.tb;

    for (int s = 0; s < NS; ++s) {
      for (int a = 0; a < pAG; ++a) {
        n_tb.tb_example_output(a, s) = p_tb.tb_example_input(a, s, t);
      }
    }
  };
};

} // namespace internal
} // namespace leapfrog
