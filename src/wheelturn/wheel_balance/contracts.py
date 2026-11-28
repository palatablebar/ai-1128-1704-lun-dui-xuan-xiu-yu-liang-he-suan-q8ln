from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Readout:
    pairing_sheet_selected: int
    exposed: int
    missed: int
    held_exposure: int
    value: float
    per_group: dict

    def json(self):
        return {'selected': self.pairing_sheet_selected, 'exposed': self.exposed, 'missed': self.missed,
                'held_exposure': self.held_exposure, 'value': self.value, 'cohorts': self.per_group}


@dataclass(frozen=True, slots=True)
class Comparison:
    rim_measurement_model: Readout
    rim_measurement_baseline: Readout
    lost: tuple[str, ...]
    gained: tuple[str, ...]

    def json(self):
        return {'model': self.rim_measurement_model.json(), 'baseline': self.rim_measurement_baseline.json(), 'lost': self.lost,
                'gained': self.gained, 'delta': round(self.rim_measurement_model.value - self.rim_measurement_baseline.value, 4)}


@dataclass(frozen=True, slots=True)
class CoverageSide:
    """One ranking's high-risk coverage over the shared replay population."""

    scheduled: int
    high_risk_known: int
    high_risk_covered: int
    unknown_scheduled: int

    def json(self):
        return {'scheduled': self.scheduled, 'high_risk_known': self.high_risk_known,
                'high_risk_covered': self.high_risk_covered, 'unknown_scheduled': self.unknown_scheduled}


@dataclass(frozen=True, slots=True)
class CoverageVerdict:
    """Whether the model ranking covers more high-risk rounds than the baseline.

    ``delta_lower``/``delta_upper`` bound the true coverage difference over every
    possible resolution of the risk-unknown tickets, which are resolved only
    after the replay horizon and must never move the original ranking.
    """

    model: CoverageSide
    baseline: CoverageSide
    risk_unknown: int
    delta_lower: int
    delta_upper: int
    verdict: str
    contested_unknown: tuple[str, ...]

    def json(self):
        return {'model': self.model.json(), 'baseline': self.baseline.json(), 'risk_unknown': self.risk_unknown,
                'delta_lower': self.delta_lower, 'delta_upper': self.delta_upper, 'verdict': self.verdict,
                'contested_unknown': list(self.contested_unknown)}
