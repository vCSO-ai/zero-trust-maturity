# zero-trust-maturity

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Score an organization's zero trust maturity across CISA's five pillars -- Identity, Devices, Networks, Applications & Workloads, and Data -- then generate a prioritized implementation roadmap.

## Install

**Python**

```bash
pip install zero-trust-maturity
```

**JavaScript**

```bash
npm install zero-trust-maturity
```

## Quick Start

### Python

```python
from zero_trust_maturity import (
    get_assessment_items,
    score_maturity,
    generate_roadmap,
    maturity_label,
    pillar_dependencies,
)

# 1. Retrieve the 22 assessment items grouped by pillar
items = get_assessment_items()

# 2. Build responses (pillar -> { item_id: score 1-4 })
responses = {
    "Identity": {"ID-1": 2, "ID-2": 2, "ID-3": 1, "ID-4": 1, "ID-5": 2},
    "Devices":  {"DV-1": 3, "DV-2": 2, "DV-3": 2, "DV-4": 2},
    "Networks": {"NW-1": 1, "NW-2": 2, "NW-3": 1, "NW-4": 1, "NW-5": 1},
    "Applications & Workloads": {"AW-1": 2, "AW-2": 1, "AW-3": 1, "AW-4": 2},
    "Data":     {"DA-1": 1, "DA-2": 2, "DA-3": 1, "DA-4": 1},
}

# 3. Score maturity
result = score_maturity(responses)
print(result["composite_score"])   # 1.5
print(result["composite_label"])   # "Initial"
print(result["pillar_scores"])     # per-pillar averages

# 4. Generate a prioritized roadmap
roadmap = generate_roadmap(responses)
for rec in roadmap["recommendations"]:
    print(f"{rec['pillar']}: {rec['current_label']} → {rec['target_label']} ({rec['effort']})")

# 5. Check pillar dependencies
deps = pillar_dependencies("Data")
print(deps["prerequisites"])  # ["Identity", "Applications & Workloads"]
```

### JavaScript

```js
const {
  getAssessmentItems,
  scoreMaturity,
  generateRoadmap,
  maturityLabel,
  pillarDependencies,
} = require("zero-trust-maturity");

// 1. Retrieve the 22 assessment items grouped by pillar
const items = getAssessmentItems();

// 2. Build responses (pillar -> { item_id: score 1-4 })
const responses = {
  Identity: { "ID-1": 2, "ID-2": 2, "ID-3": 1, "ID-4": 1, "ID-5": 2 },
  Devices:  { "DV-1": 3, "DV-2": 2, "DV-3": 2, "DV-4": 2 },
  Networks: { "NW-1": 1, "NW-2": 2, "NW-3": 1, "NW-4": 1, "NW-5": 1 },
  "Applications & Workloads": { "AW-1": 2, "AW-2": 1, "AW-3": 1, "AW-4": 2 },
  Data:     { "DA-1": 1, "DA-2": 2, "DA-3": 1, "DA-4": 1 },
};

// 3. Score maturity
const result = scoreMaturity(responses);
console.log(result.compositeScore);   // 1.5
console.log(result.compositeLabel);   // "Initial"
console.log(result.pillarScores);     // per-pillar averages

// 4. Generate a prioritized roadmap
const roadmap = generateRoadmap(responses);
for (const rec of roadmap.recommendations) {
  console.log(`${rec.pillar}: ${rec.currentLabel} -> ${rec.targetLabel} (${rec.effort})`);
}

// 5. Check pillar dependencies
const deps = pillarDependencies("Data");
console.log(deps.prerequisites); // ["Identity", "Applications & Workloads"]
```

## API Reference

### `maturityLabel(score)` / `maturity_label(score)`

Map a numeric score (1--4) to its maturity label.

| Score Range | Label         |
|-------------|---------------|
| 1.00 -- 1.49  | Traditional   |
| 1.50 -- 2.49  | Initial       |
| 2.50 -- 3.49  | Advanced      |
| 3.50 -- 4.00  | Optimal       |

**Parameters:** `score` (number, 1--4)
**Returns:** `string`
**Throws:** `TypeError` if not a number; `ValueError`/`RangeError` if outside 1--4.

---

### `getAssessmentItems()` / `get_assessment_items()`

Return the full assessment with 22 items grouped by the 5 CISA pillars.

**Returns:** Object/dict keyed by pillar name. Each pillar contains a list of items with `id`, `title`, `description`, and `criteria` (scoring descriptions for levels 1--4).

---

### `scoreMaturity(responses)` / `score_maturity(responses)`

Score an organization's zero trust maturity across all pillars.

**Parameters:** `responses` -- object/dict keyed by pillar name, values are objects/dicts of `item_id -> score` (1--4).

**Returns:** Object/dict with:

| Key (JS) | Key (Python) | Type | Description |
|-----------|-------------|------|-------------|
| `pillarScores` | `pillar_scores` | object | Pillar name -> average score |
| `pillarLabels` | `pillar_labels` | object | Pillar name -> maturity label |
| `pillarDetails` | `pillar_details` | object | Pillar name -> array of `{id, title, score, label}` |
| `compositeScore` | `composite_score` | number | Overall average across all 22 items |
| `compositeLabel` | `composite_label` | string | Overall maturity label |
| `totalItems` | `total_items` | number | Number of items scored (22) |

---

### `generateRoadmap(responses)` / `generate_roadmap(responses)`

Generate a prioritized implementation roadmap based on current scores.

**Parameters:** Same as `scoreMaturity`.

**Returns:** Object/dict with:

| Key (JS) | Key (Python) | Type | Description |
|-----------|-------------|------|-------------|
| `priorities` | `priorities` | array | Pillars sorted by score, lowest first |
| `recommendations` | `recommendations` | array | Per-pillar recommendations with effort, timeline, actions, dependencies |
| `quickWins` | `quick_wins` | array | Actions achievable in 1--3 months |
| `strategicInitiatives` | `strategic_initiatives` | array | Actions requiring 9+ months |

Each recommendation includes:
- `pillar` -- pillar name
- `currentScore` / `current_score` -- current average
- `currentLabel` / `current_label` -- current maturity label
- `targetLevel` / `target_level` -- next maturity level (int)
- `targetLabel` / `target_label` -- next maturity label
- `effort` -- `"quick-win"`, `"medium"`, or `"strategic"`
- `timeline` -- estimated duration (e.g., `"1-3 months"`)
- `actions` -- specific implementation steps
- `dependencies` -- prerequisite pillars

---

### `pillarDependencies(pillar)` / `pillar_dependencies(pillar)`

Return dependency information for a given pillar.

**Parameters:** `pillar` (string) -- one of the 5 CISA pillar names.

**Returns:** Object/dict with `prerequisites`, `co_dependencies`, `enables`, and `rationale`.

---

### Constants

- **`PILLARS`** -- Array of the 5 pillar names in canonical order.
- **`ASSESSMENT_ITEMS`** -- Full assessment data (22 items by pillar).
- **`PILLAR_DEPENDENCIES`** -- Dependency graph between pillars.

## Assessment Items

The assessment covers 22 items across CISA's 5 zero trust pillars:

| Pillar | ID | Title |
|--------|----|-------|
| Identity | ID-1 | Identity Authentication |
| Identity | ID-2 | Identity Stores & Integration |
| Identity | ID-3 | Risk Assessment for Access |
| Identity | ID-4 | Privileged Access Management |
| Identity | ID-5 | Visibility & Analytics -- Identity |
| Devices | DV-1 | Device Inventory & Compliance |
| Devices | DV-2 | Device Threat Protection |
| Devices | DV-3 | Device Trust Assessment |
| Devices | DV-4 | Visibility & Analytics -- Devices |
| Networks | NW-1 | Network Segmentation |
| Networks | NW-2 | Traffic Encryption |
| Networks | NW-3 | Network Monitoring & Threat Detection |
| Networks | NW-4 | DNS & Internet Security |
| Networks | NW-5 | Visibility & Analytics -- Networks |
| Applications & Workloads | AW-1 | Application Access Control |
| Applications & Workloads | AW-2 | Application Security Testing |
| Applications & Workloads | AW-3 | Workload Security & Isolation |
| Applications & Workloads | AW-4 | Visibility & Analytics -- Applications |
| Data | DA-1 | Data Inventory & Classification |
| Data | DA-2 | Data Encryption |
| Data | DA-3 | Data Loss Prevention |
| Data | DA-4 | Data Access Governance |

Each item is scored 1--4 against level-specific criteria included in the assessment data.

## Methodology

This package implements a scoring model aligned with the [CISA Zero Trust Maturity Model v2.0](https://www.cisa.gov/zero-trust-maturity-model) (2023). The four maturity levels are:

1. **Traditional** -- Legacy approaches with perimeter-based security assumptions
2. **Initial** -- Beginning adoption of zero trust principles with partial automation
3. **Advanced** -- Mature implementation with enterprise-wide automation and integration
4. **Optimal** -- Fully automated, adaptive zero trust with continuous verification

Pillar scores are the arithmetic mean of item scores within each pillar. The composite score is the arithmetic mean of all 22 item scores. The roadmap prioritizes pillars by current score (weakest first) and respects the dependency graph -- for example, Identity is foundational and should typically be addressed before Networks or Data.

## Further Reading

- For a complete guide to zero trust architecture principles and implementation, see [Zero Trust Architecture: A Complete Guide](https://vcso.ai/learn/zero-trust-architecture/) on vCSO.ai
- Identity is the foundation of zero trust -- read the [Identity and Access Management Guide](https://vcso.ai/learn/identity-and-access-management/) for IAM best practices
- To assess your cloud security posture alongside zero trust maturity, see [What Is Cloud Security Posture Management](https://vcso.ai/learn/what-is-cloud-security-posture-management/)

## License

[MIT](LICENSE) -- Copyright (c) 2026 vCSO.ai
