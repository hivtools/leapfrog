import numpy as np
from SpectrumCommon.Const.PJ.PJNTags import PJN_FinalYearTag, PJN_FirstYearTag
from SpectrumCommon.Util.ConvertNumpy import modvars_to_numpy
from SpectrumCommon.Util.LeapfrogDataMapping import modvars_to_leapfrog
from Tools.ImportPJNZ.Importer import GB_ImportProjectionFromFile

from leapfrog_tb import (
    get_tb_ss,
    run_tb,
)


def test_tb_model(test_data):
    modvars, _param, _epp, _shiny90 = GB_ImportProjectionFromFile(
        test_data / "bwa_aim-no-special-elig-numpmtct.PJNZ"
    )
    modvars = modvars_to_numpy(modvars)
    ss = get_tb_ss()
    lf_data = modvars_to_leapfrog(modvars, ss, "TB")

    first_year = modvars[PJN_FirstYearTag]
    final_year = modvars[PJN_FinalYearTag]
    n_years = final_year - first_year + 1

    rng = np.random.default_rng(seed=1)
    # leapfrog reads input arrays as column-major (Fortran order)
    tb_example_input = np.asfortranarray(rng.random((ss["pAG"], ss["NS"], n_years)))
    lf_data["tb_example_input"] = tb_example_input

    ret = run_tb(lf_data, output_years=range(first_year, final_year + 1))

    np.testing.assert_array_equal(ret["tb_example_output"], tb_example_input)

    # Adult and child HIV models run
    assert "h_hivpop" in ret
    assert "hc1_hivpop" in ret
    # Spectrum post-hoc, Goals and sex debut (virgin) outputs are switched off
    assert "p_deaths_nonaids_artpop" not in ret
    assert "total_population_dp" not in ret
    assert "p_totpop_virgin" not in ret
