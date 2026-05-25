"""Tests for zero_trust_maturity package — 30+ test cases."""

import pytest

from zero_trust_maturity import (
    ASSESSMENT_ITEMS,
    PILLAR_DEPENDENCIES,
    PILLARS,
    generate_roadmap,
    get_assessment_items,
    maturity_label,
    pillar_dependencies,
    score_maturity,
)


# ── Helpers ─────────────────────────────────────────────


def _make_responses(default_score=2):
    """Build a complete responses dict with the given default score for every item."""
    responses = {}
    for pillar, items in ASSESSMENT_ITEMS.items():
        responses[pillar] = {item["id"]: default_score for item in items}
    return responses


def _make_mixed_responses():
    """Build responses with varied scores to test averaging."""
    responses = {}
    for pillar, items in ASSESSMENT_ITEMS.items():
        pillar_responses = {}
        for i, item in enumerate(items):
            pillar_responses[item["id"]] = (i % 4) + 1  # cycles 1,2,3,4
        responses[pillar] = pillar_responses
    return responses


# ── maturity_label ──────────────────────────────────────


class TestMaturityLabel:
    def test_traditional(self):
        assert maturity_label(1) == "Traditional"
        assert maturity_label(1.0) == "Traditional"
        assert maturity_label(1.49) == "Traditional"

    def test_initial(self):
        assert maturity_label(1.5) == "Initial"
        assert maturity_label(2) == "Initial"
        assert maturity_label(2.49) == "Initial"

    def test_advanced(self):
        assert maturity_label(2.5) == "Advanced"
        assert maturity_label(3) == "Advanced"
        assert maturity_label(3.49) == "Advanced"

    def test_optimal(self):
        assert maturity_label(3.5) == "Optimal"
        assert maturity_label(4) == "Optimal"
        assert maturity_label(4.0) == "Optimal"

    def test_below_range_raises(self):
        with pytest.raises(ValueError):
            maturity_label(0)

    def test_above_range_raises(self):
        with pytest.raises(ValueError):
            maturity_label(5)

    def test_non_numeric_raises(self):
        with pytest.raises(TypeError):
            maturity_label("high")


# ── get_assessment_items ────────────────────────────────


class TestGetAssessmentItems:
    def test_returns_all_five_pillars(self):
        items = get_assessment_items()
        assert set(items.keys()) == set(PILLARS)

    def test_total_22_items(self):
        items = get_assessment_items()
        total = sum(len(v) for v in items.values())
        assert total == 22

    def test_identity_has_5_items(self):
        items = get_assessment_items()
        assert len(items["Identity"]) == 5

    def test_devices_has_4_items(self):
        items = get_assessment_items()
        assert len(items["Devices"]) == 4

    def test_networks_has_5_items(self):
        items = get_assessment_items()
        assert len(items["Networks"]) == 5

    def test_apps_has_4_items(self):
        items = get_assessment_items()
        assert len(items["Applications & Workloads"]) == 4

    def test_data_has_4_items(self):
        items = get_assessment_items()
        assert len(items["Data"]) == 4

    def test_each_item_has_four_criteria(self):
        items = get_assessment_items()
        for pillar, pillar_items in items.items():
            for item in pillar_items:
                assert set(item["criteria"].keys()) == {1, 2, 3, 4}, (
                    f"Item {item['id']} missing criteria levels"
                )

    def test_each_item_has_required_fields(self):
        items = get_assessment_items()
        required = {"id", "title", "description", "criteria"}
        for pillar, pillar_items in items.items():
            for item in pillar_items:
                assert required.issubset(item.keys()), (
                    f"Item {item.get('id', '?')} missing fields"
                )

    def test_item_ids_are_unique(self):
        items = get_assessment_items()
        all_ids = []
        for pillar_items in items.values():
            all_ids.extend(item["id"] for item in pillar_items)
        assert len(all_ids) == len(set(all_ids))


# ── score_maturity ──────────────────────────────────────


class TestScoreMaturity:
    def test_all_traditional(self):
        responses = _make_responses(1)
        result = score_maturity(responses)
        assert result["composite_score"] == 1.0
        assert result["composite_label"] == "Traditional"
        for pillar in PILLARS:
            assert result["pillar_scores"][pillar] == 1.0
            assert result["pillar_labels"][pillar] == "Traditional"

    def test_all_optimal(self):
        responses = _make_responses(4)
        result = score_maturity(responses)
        assert result["composite_score"] == 4.0
        assert result["composite_label"] == "Optimal"
        for pillar in PILLARS:
            assert result["pillar_scores"][pillar] == 4.0
            assert result["pillar_labels"][pillar] == "Optimal"

    def test_all_initial(self):
        responses = _make_responses(2)
        result = score_maturity(responses)
        assert result["composite_score"] == 2.0
        assert result["composite_label"] == "Initial"

    def test_mixed_scores_composite(self):
        responses = _make_mixed_responses()
        result = score_maturity(responses)
        assert 1 <= result["composite_score"] <= 4
        assert result["total_items"] == 22

    def test_pillar_details_present(self):
        responses = _make_responses(3)
        result = score_maturity(responses)
        for pillar in PILLARS:
            details = result["pillar_details"][pillar]
            assert len(details) == len(ASSESSMENT_ITEMS[pillar])
            for detail in details:
                assert "id" in detail
                assert "title" in detail
                assert "score" in detail
                assert "label" in detail

    def test_total_items_is_22(self):
        responses = _make_responses(2)
        result = score_maturity(responses)
        assert result["total_items"] == 22

    def test_missing_pillar_raises(self):
        responses = _make_responses(2)
        del responses["Identity"]
        with pytest.raises(ValueError, match="Missing pillar"):
            score_maturity(responses)

    def test_missing_item_raises(self):
        responses = _make_responses(2)
        del responses["Identity"]["ID-1"]
        with pytest.raises(ValueError, match="Missing assessment items"):
            score_maturity(responses)

    def test_invalid_score_raises(self):
        responses = _make_responses(2)
        responses["Identity"]["ID-1"] = 5
        with pytest.raises(ValueError, match="between 1 and 4"):
            score_maturity(responses)

    def test_string_score_raises(self):
        responses = _make_responses(2)
        responses["Identity"]["ID-1"] = "high"
        with pytest.raises(TypeError, match="must be a number"):
            score_maturity(responses)

    def test_non_dict_responses_raises(self):
        with pytest.raises(TypeError):
            score_maturity("invalid")

    def test_unknown_item_id_raises(self):
        responses = _make_responses(2)
        responses["Identity"]["FAKE-99"] = 3
        with pytest.raises(ValueError, match="Unknown assessment item"):
            score_maturity(responses)


# ── generate_roadmap ────────────────────────────────────


class TestGenerateRoadmap:
    def test_roadmap_structure(self):
        responses = _make_responses(2)
        roadmap = generate_roadmap(responses)
        assert "priorities" in roadmap
        assert "recommendations" in roadmap
        assert "quick_wins" in roadmap
        assert "strategic_initiatives" in roadmap

    def test_priorities_sorted_by_score(self):
        responses = _make_responses(2)
        # Make Identity the weakest pillar
        for item_id in responses["Identity"]:
            responses["Identity"][item_id] = 1
        roadmap = generate_roadmap(responses)
        assert roadmap["priorities"][0] == "Identity"

    def test_all_optimal_no_recommendations(self):
        responses = _make_responses(4)
        roadmap = generate_roadmap(responses)
        assert len(roadmap["recommendations"]) == 0
        assert len(roadmap["quick_wins"]) == 0

    def test_all_traditional_has_quick_wins(self):
        responses = _make_responses(1)
        roadmap = generate_roadmap(responses)
        assert len(roadmap["quick_wins"]) > 0
        for qw in roadmap["quick_wins"]:
            assert "pillar" in qw
            assert "action" in qw
            assert "timeline" in qw

    def test_recommendation_has_actions(self):
        responses = _make_responses(1)
        roadmap = generate_roadmap(responses)
        for rec in roadmap["recommendations"]:
            assert "actions" in rec
            assert len(rec["actions"]) > 0

    def test_recommendation_has_effort(self):
        responses = _make_responses(2)
        roadmap = generate_roadmap(responses)
        for rec in roadmap["recommendations"]:
            assert rec["effort"] in ("quick-win", "medium", "strategic")

    def test_recommendation_has_dependencies(self):
        responses = _make_responses(1)
        roadmap = generate_roadmap(responses)
        for rec in roadmap["recommendations"]:
            assert "dependencies" in rec
            assert isinstance(rec["dependencies"], list)

    def test_weakest_pillar_first_in_priorities(self):
        responses = _make_responses(3)
        for item_id in responses["Data"]:
            responses["Data"][item_id] = 1
        roadmap = generate_roadmap(responses)
        assert roadmap["priorities"][0] == "Data"


# ── pillar_dependencies ─────────────────────────────────


class TestPillarDependencies:
    def test_identity_is_foundational(self):
        deps = pillar_dependencies("Identity")
        assert deps["prerequisites"] == []
        assert len(deps["enables"]) > 0

    def test_data_depends_on_identity(self):
        deps = pillar_dependencies("Data")
        assert "Identity" in deps["prerequisites"]

    def test_networks_depends_on_identity_and_devices(self):
        deps = pillar_dependencies("Networks")
        assert "Identity" in deps["prerequisites"]
        assert "Devices" in deps["prerequisites"]

    def test_all_pillars_have_deps(self):
        for pillar in PILLARS:
            deps = pillar_dependencies(pillar)
            assert "prerequisites" in deps
            assert "co_dependencies" in deps
            assert "enables" in deps
            assert "rationale" in deps

    def test_unknown_pillar_raises(self):
        with pytest.raises(ValueError, match="Unknown pillar"):
            pillar_dependencies("Unicorns")

    def test_dependency_rationale_is_string(self):
        for pillar in PILLARS:
            deps = pillar_dependencies(pillar)
            assert isinstance(deps["rationale"], str)
            assert len(deps["rationale"]) > 0


# ── Integration ─────────────────────────────────────────


class TestIntegration:
    def test_full_assessment_workflow(self):
        """End-to-end: get items, build responses, score, generate roadmap."""
        items = get_assessment_items()
        assert len(items) == 5

        # Build responses from assessment items
        responses = {}
        for pillar, pillar_items in items.items():
            responses[pillar] = {}
            for item in pillar_items:
                responses[pillar][item["id"]] = 2

        # Score
        result = score_maturity(responses)
        assert result["composite_score"] == 2.0
        assert result["total_items"] == 22

        # Roadmap
        roadmap = generate_roadmap(responses)
        assert len(roadmap["priorities"]) == 5
        assert len(roadmap["recommendations"]) > 0

        # Dependencies
        for pillar in PILLARS:
            deps = pillar_dependencies(pillar)
            assert isinstance(deps, dict)

    def test_asymmetric_maturity_roadmap(self):
        """Org with strong Identity but weak Data gets Data-first roadmap."""
        responses = _make_responses(3)
        for item_id in responses["Data"]:
            responses["Data"][item_id] = 1
        for item_id in responses["Identity"]:
            responses["Identity"][item_id] = 4

        result = score_maturity(responses)
        assert result["pillar_labels"]["Identity"] == "Optimal"
        assert result["pillar_labels"]["Data"] == "Traditional"

        roadmap = generate_roadmap(responses)
        assert roadmap["priorities"][0] == "Data"

        # Identity should not appear in recommendations (it's already optimal)
        rec_pillars = [r["pillar"] for r in roadmap["recommendations"]]
        assert "Identity" not in rec_pillars
