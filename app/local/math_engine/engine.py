from .parser import clean

from . import arithmetic
from . import algebra
from . import calculus
from . import statistics
from . import number_theory
from . import geometry
from . import units
from . import probability
from . import matrices


def solve(prompt):

    text = clean(prompt)

    for module in (
        statistics,
        number_theory,
        geometry,
        units,
        probability,
        matrices,
        algebra,
        calculus,
        arithmetic,
    ):
        ans = module.solve(text)

        if ans is not None:
            return ans

    return None