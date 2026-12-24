from dataclasses import dataclass
from fractions import Fraction
from math import comb
from collections.abc import Mapping

@dataclass(frozen=True)
class Comparison:
    cases: int
    improvements: int
    regressions: int
    delta: Fraction
    p_value: Fraction

def compare(baseline: Mapping[str, bool], candidate: Mapping[str, bool]) -> Comparison:
    if not baseline or baseline.keys() != candidate.keys():
        raise ValueError('nonempty, identical case IDs required')
    if any(type(v) is not bool for rows in (baseline, candidate) for v in rows.values()):
        raise ValueError('outcomes must be boolean')
    wins = sum(not v and candidate[k] for k, v in baseline.items())
    losses = sum(v and not candidate[k] for k, v in baseline.items())
    n = wins + losses
    tail = Fraction(2 * sum(comb(n, i) for i in range(min(wins, losses) + 1)), 2**n)
    return Comparison(len(baseline), wins, losses, Fraction(wins-losses, len(baseline)), min(Fraction(1), tail))
