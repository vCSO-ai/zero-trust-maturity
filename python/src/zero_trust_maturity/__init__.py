"""
Zero Trust Maturity — CISA 5-Pillar Assessment Scorer

Score an organization's zero trust maturity across CISA's 5 pillars:
Identity, Devices, Networks, Applications & Workloads, Data.
"""

from .assessment import ASSESSMENT_ITEMS, PILLAR_DEPENDENCIES, PILLARS
from .scorer import (
    generate_roadmap,
    get_assessment_items,
    maturity_label,
    pillar_dependencies,
    score_maturity,
)

__version__ = "1.0.0"
__all__ = [
    "score_maturity",
    "get_assessment_items",
    "maturity_label",
    "generate_roadmap",
    "pillar_dependencies",
    "PILLARS",
    "ASSESSMENT_ITEMS",
    "PILLAR_DEPENDENCIES",
]
