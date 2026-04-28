# (C) Copyright 2024 European Centre for Medium-Range Weather Forecasts.
# This software is licensed under the terms of the Apache Licence Version 2.0
# which can be obtained at http://www.apache.org/licenses/LICENSE-2.0.
# In applying this licence, ECMWF does not waive the privileges and immunities
# granted to it by virtue of its status as an intergovernmental organisation
# nor does it submit to any jurisdiction.

import itertools
import logging
import os

import earthkit.data as ekd
from earthkit.data.core.temporary import temp_file
from earthkit.data.indexing.fieldlist import FieldArray
from multiurl import download

from .base import RequestBasedInput
from .compute import make_z_from_gh
from .interpolate import Interpolate
from .recenter import recenter
from .transform import NewMetadataField

LOG = logging.getLogger(__name__)

CONSTANTS = (
    "z",
    "sdor",
    "slor",
)

CONSTANTS_URL = "https://get.ecmwf.int/repository/test-data/ai-models/opendata/constants-{resol}.grib2"

RESOLS = {
    (0.25, 0.25): ("0p25", (0.25, 0.25), False, False, {}),
    (0.1, 0.1): (
        "0p25",
        (0.25, 0.25),
        True,
        True,
        dict(
            longitudeOfLastGridPointInDegrees=359.9,
            iDirectionIncrementInDegrees=0.1,
            jDirectionIncrementInDegrees=0.1,
            Ni=3600,
            Nj=1801,
        ),
    ),
    # "N320": ("0p25", (0.25, 0.25), True, False, dict(gridType='reduced_gg')),
    # "O96": ("0p25", (0.25, 0.25), True, False, dict(gridType='reduced_gg', )),
}


def _identity(x):
    pass


class OpenDataInput(RequestBasedInput):
    WHERE = "OPENDATA"

    def __init__(self, owner, **kwargs):
        self.owner = owner

    def _adjust(self, kwargs):

        pass

    def pl_load_source(self, **kwargs):

        pass

    def constants(self, constant_params, request, kwargs):
        pass

    def sfc_load_source(self, **kwargs):
        pass

    def ml_load_source(self, **kwargs):
        pass

    def check_pl(self, ds, request):
        pass

    def check_sfc(self, ds, request):
        pass

    def check_ml(self, ds, request):
        pass

    def _check(self, ds, what, request, *keys):

        pass
