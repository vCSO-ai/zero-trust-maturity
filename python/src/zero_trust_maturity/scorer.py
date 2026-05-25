"""
Zero Trust Maturity Scorer

Scores an organization's zero trust maturity across CISA's 5 pillars
and generates prioritized implementation roadmaps.
"""

from .assessment import (
    ASSESSMENT_ITEMS,
    EFFORT_BENCHMARKS,
    IMPROVEMENT_ACTIONS,
    PILLAR_DEPENDENCIES,
    PILLARS,
)


def maturity_label(score):
    """Map a numeric score to its maturity label.

    Args:
        score: Numeric score (1-4, may be float for averages).

    Returns:
        str: "Traditional", "Initial", "Advanced", or "Optimal".

    Raises:
        ValueError: If score is outside 1-4 range.
    """
    if not isinstance(score, (int, float)):
        raise TypeError("Score must be a number")
    if score < 1 or score > 4:
        raise ValueError("Score must be between 1 and 4")

    if score < 1.5:
        return "Traditional"
    elif score < 2.5:
        return "Initial"
    elif score < 3.5:
        return "Advanced"
    else:
        return "Optimal"


def get_assessment_items():
    """Return the full assessment with 22 items grouped by pillar.

    Returns:
        dict: Assessment items keyed by pillar name. Each pillar contains
              a list of items with id, title, description, and scoring
              criteria for levels 1-4.
    """
    return ASSESSMENT_ITEMS


def _validate_responses(responses):
    """Validate that responses cover all pillars and items with valid scores.

    Args:
        responses: dict keyed by pillar name, values are dicts of
                   item_id -> score (1-4).

    Raises:
        ValueError: If responses are invalid.
    """
    if not isinstance(responses, dict):
        raise TypeError("Responses must be a dictionary")

    for pillar in PILLARS:
        if pillar not in responses:
            raise ValueError(f"Missing pillar: {pillar}")

        pillar_responses = responses[pillar]
        if not isinstance(pillar_responses, dict):
            raise TypeError(f"Responses for '{pillar}' must be a dictionary")

        expected_ids = {item["id"] for item in ASSESSMENT_ITEMS[pillar]}
        provided_ids = set(pillar_responses.keys())

        missing = expected_ids - provided_ids
        if missing:
            raise ValueError(
                f"Missing assessment items for '{pillar}': {', '.join(sorted(missing))}"
            )

        for item_id, score in pillar_responses.items():
            if item_id not in expected_ids:
                raise ValueError(
                    f"Unknown assessment item '{item_id}' in pillar '{pillar}'"
                )
            if not isinstance(score, (int, float)):
                raise TypeError(
                    f"Score for '{item_id}' must be a number, got {type(score).__name__}"
                )
            if score < 1 or score > 4:
                raise ValueError(
                    f"Score for '{item_id}' must be between 1 and 4, got {score}"
                )


def score_maturity(responses):
    """Score an organization's zero trust maturity.

    Args:
        responses: dict keyed by pillar name, values are dicts of
                   item_id -> score (1-4).

    Returns:
        dict with:
            - pillar_scores: dict of pillar -> average score (float)
            - pillar_labels: dict of pillar -> maturity label (str)
            - pillar_details: dict of pillar -> list of {id, title, score, label}
            - composite_score: overall average across all items (float)
            - composite_label: overall maturity label (str)
            - total_items: number of assessment items scored (int)

    Raises:
        ValueError: If responses are missing pillars or items.
        TypeError: If inputs have wrong types.
    """
    _validate_responses(responses)

    pillar_scores = {}
    pillar_labels = {}
    pillar_details = {}
    all_scores = []

    for pillar in PILLARS:
        items = ASSESSMENT_ITEMS[pillar]
        pillar_responses = responses[pillar]

        details = []
        scores = []
        for item in items:
            item_score = pillar_responses[item["id"]]
            scores.append(item_score)
            all_scores.append(item_score)
            details.append({
                "id": item["id"],
                "title": item["title"],
                "score": item_score,
                "label": maturity_label(item_score),
            })

        avg = round(sum(scores) / len(scores), 2)
        pillar_scores[pillar] = avg
        pillar_labels[pillar] = maturity_label(avg)
        pillar_details[pillar] = details

    composite = round(sum(all_scores) / len(all_scores), 2)

    return {
        "pillar_scores": pillar_scores,
        "pillar_labels": pillar_labels,
        "pillar_details": pillar_details,
        "composite_score": composite,
        "composite_label": maturity_label(composite),
        "total_items": len(all_scores),
    }


def generate_roadmap(responses):
    """Generate a prioritized implementation roadmap.

    Identifies lowest-scoring pillars and returns prioritized steps
    with effort estimates.

    Args:
        responses: dict keyed by pillar name, values are dicts of
                   item_id -> score (1-4).

    Returns:
        dict with:
            - priorities: list of pillars sorted by score (lowest first)
            - recommendations: list of recommendation dicts, each with:
                - pillar: pillar name
                - current_score: current average score
                - current_label: current maturity label
                - target_level: next maturity level (int)
                - target_label: next maturity level label
                - effort: effort classification
                - timeline: estimated timeline
                - actions: list of specific implementation steps
                - dependencies: prerequisite pillars
            - quick_wins: actions achievable in 1-3 months
            - strategic_initiatives: actions requiring 9+ months
    """
    result = score_maturity(responses)
    pillar_scores = result["pillar_scores"]

    # Sort pillars by score ascending (lowest first = highest priority)
    sorted_pillars = sorted(pillar_scores.items(), key=lambda x: x[1])

    priorities = [p[0] for p in sorted_pillars]
    recommendations = []
    quick_wins = []
    strategic_initiatives = []

    for pillar, avg_score in sorted_pillars:
        current_level = int(avg_score)  # floor
        if current_level >= 4:
            continue  # already optimal

        target_level = current_level + 1
        effort_key = (current_level, target_level)
        effort_info = EFFORT_BENCHMARKS.get(effort_key, EFFORT_BENCHMARKS[(1, 2)])

        actions = IMPROVEMENT_ACTIONS.get(pillar, {}).get(target_level, [])
        deps = PILLAR_DEPENDENCIES.get(pillar, {})

        rec = {
            "pillar": pillar,
            "current_score": avg_score,
            "current_label": maturity_label(avg_score),
            "target_level": target_level,
            "target_label": maturity_label(target_level),
            "effort": effort_info["effort"],
            "timeline": effort_info["timeline"],
            "actions": actions,
            "dependencies": deps.get("prerequisites", []),
        }
        recommendations.append(rec)

        if effort_info["effort"] == "quick-win":
            for action in actions:
                quick_wins.append({
                    "pillar": pillar,
                    "action": action,
                    "timeline": effort_info["timeline"],
                })
        elif effort_info["effort"] == "strategic":
            for action in actions:
                strategic_initiatives.append({
                    "pillar": pillar,
                    "action": action,
                    "timeline": effort_info["timeline"],
                })

    return {
        "priorities": priorities,
        "recommendations": recommendations,
        "quick_wins": quick_wins,
        "strategic_initiatives": strategic_initiatives,
    }


def pillar_dependencies(pillar):
    """Return dependency information for a given pillar.

    Args:
        pillar: Name of the pillar (must match one of the 5 CISA pillars).

    Returns:
        dict with:
            - prerequisites: pillars that should be addressed first
            - co_dependencies: pillars that benefit from parallel improvement
            - enables: pillars that this one unlocks or strengthens
            - rationale: explanation of the dependency relationships

    Raises:
        ValueError: If pillar name is not recognized.
    """
    if pillar not in PILLAR_DEPENDENCIES:
        valid = ", ".join(PILLARS)
        raise ValueError(
            f"Unknown pillar: '{pillar}'. Valid pillars: {valid}"
        )

    return PILLAR_DEPENDENCIES[pillar]
