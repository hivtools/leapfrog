# tb

Python interface for the leapfrog `TB` model variant. It runs the demographic
projection with the adult and child HIV models. Spectrum post-hoc calculations,
Goals and sex debut are switched off.

The TB model itself is a placeholder for now: it copies the
`tb_example_input` parameter into the `tb_example_output` state for each year.

## Usage

### Get parameters

The test suite builds parameters from an AIM PJNZ file using the
`avenir-spectrum-import-pjnz` and `avenir-spectrum-common` dev dependencies:

```python
import numpy as np
from SpectrumCommon.Util.ConvertNumpy import modvars_to_numpy
from SpectrumCommon.Util.LeapfrogDataMapping import modvars_to_leapfrog
from Tools.ImportPJNZ.Importer import GB_ImportProjectionFromFile

from leapfrog_tb import get_tb_ss

modvars, *_ = GB_ImportProjectionFromFile(
    "tests/resources/bwa_aim-no-special-elig-numpmtct.PJNZ"
)
modvars = modvars_to_numpy(modvars)
ss = get_tb_ss()
parameters = modvars_to_leapfrog(modvars, ss, "TB")

# TB inputs are not read from the PJNZ yet, so add them by hand.
# leapfrog reads input arrays as column-major, so use Fortran order.
parameters["tb_example_input"] = np.ones((ss["pAG"], ss["NS"], 61), order="F")
```

### Run model

```python
from leapfrog_tb import run_tb

run_tb(parameters)

# Choose which years to output
run_tb(parameters, [1970, 1971, 2000])
```

`run_tb_from_state` and `run_tb_single_year` work the same way as the
equivalents in the [goals package](../goals/README.md).

## Development

This project uses [scikit-build-core](https://github.com/scikit-build/scikit-build-core) with [nanobind](https://github.com/wjakob/nanobind) to build the C++ project. Before building, generate the C++ headers by running `uv run src/main.py` in the `codegen` folder.

We use [uv](https://docs.astral.sh/uv/) to manage the project:
* Sync the virtual env `uv sync`
* Run tests `uv run pytest`
* Lint `uvx ruff check .`
* Format `uvx ruff format`
* Format imports  `uvx ruff check --select I --fix`

uv will rebuild automatically if you make a change to the C++ code. To force recompilation use `--reinstall-package leapfrog-tb`.

## License

`leapfrog-tb` is distributed under the terms of [MIT](https://spdx.org/licenses/MIT.html) license.
