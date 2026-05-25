/**
 * Zero Trust Maturity — CISA 5-Pillar Assessment Scorer
 *
 * Score an organization's zero trust maturity across CISA's 5 pillars:
 * Identity, Devices, Networks, Applications & Workloads, Data.
 */

"use strict";

const {
  PILLARS,
  ASSESSMENT_ITEMS,
  PILLAR_DEPENDENCIES,
  EFFORT_BENCHMARKS,
  IMPROVEMENT_ACTIONS,
} = require("./lib/assessment");

/**
 * Map a numeric score to its maturity label.
 *
 * @param {number} score - Numeric score (1-4, may be float for averages).
 * @returns {string} "Traditional", "Initial", "Advanced", or "Optimal".
 * @throws {TypeError} If score is not a number.
 * @throws {RangeError} If score is outside 1-4 range.
 */
function maturityLabel(score) {
  if (typeof score !== "number" || Number.isNaN(score)) {
    throw new TypeError("Score must be a number");
  }
  if (score < 1 || score > 4) {
    throw new RangeError("Score must be between 1 and 4");
  }

  if (score < 1.5) return "Traditional";
  if (score < 2.5) return "Initial";
  if (score < 3.5) return "Advanced";
  return "Optimal";
}

/**
 * Return the full assessment with 22 items grouped by pillar.
 *
 * @returns {Object} Assessment items keyed by pillar name. Each pillar contains
 *   a list of items with id, title, description, and scoring criteria for
 *   levels 1-4.
 */
function getAssessmentItems() {
  return ASSESSMENT_ITEMS;
}

/**
 * Validate that responses cover all pillars and items with valid scores.
 *
 * @param {Object} responses - Dict keyed by pillar name, values are objects of
 *   item_id -> score (1-4).
 * @throws {TypeError} If responses or pillar responses have wrong types.
 * @throws {Error} If responses are missing pillars, items, or have invalid scores.
 * @private
 */
function _validateResponses(responses) {
  if (typeof responses !== "object" || responses === null || Array.isArray(responses)) {
    throw new TypeError("Responses must be an object");
  }

  for (const pillar of PILLARS) {
    if (!(pillar in responses)) {
      throw new Error(`Missing pillar: ${pillar}`);
    }

    const pillarResponses = responses[pillar];
    if (
      typeof pillarResponses !== "object" ||
      pillarResponses === null ||
      Array.isArray(pillarResponses)
    ) {
      throw new TypeError(`Responses for '${pillar}' must be an object`);
    }

    const expectedIds = new Set(
      ASSESSMENT_ITEMS[pillar].map((item) => item.id)
    );
    const providedIds = new Set(Object.keys(pillarResponses));

    const missing = [...expectedIds].filter((id) => !providedIds.has(id));
    if (missing.length > 0) {
      throw new Error(
        `Missing assessment items for '${pillar}': ${missing.sort().join(", ")}`
      );
    }

    for (const [itemId, score] of Object.entries(pillarResponses)) {
      if (!expectedIds.has(itemId)) {
        throw new Error(
          `Unknown assessment item '${itemId}' in pillar '${pillar}'`
        );
      }
      if (typeof score !== "number" || Number.isNaN(score)) {
        throw new TypeError(
          `Score for '${itemId}' must be a number, got ${typeof score}`
        );
      }
      if (score < 1 || score > 4) {
        throw new RangeError(
          `Score for '${itemId}' must be between 1 and 4, got ${score}`
        );
      }
    }
  }
}

/**
 * Score an organization's zero trust maturity.
 *
 * @param {Object} responses - Dict keyed by pillar name, values are objects of
 *   item_id -> score (1-4).
 * @returns {Object} Result with:
 *   - pillarScores: object of pillar -> average score (number)
 *   - pillarLabels: object of pillar -> maturity label (string)
 *   - pillarDetails: object of pillar -> array of {id, title, score, label}
 *   - compositeScore: overall average across all items (number)
 *   - compositeLabel: overall maturity label (string)
 *   - totalItems: number of assessment items scored (number)
 * @throws {Error} If responses are missing pillars or items.
 * @throws {TypeError} If inputs have wrong types.
 */
function scoreMaturity(responses) {
  _validateResponses(responses);

  const pillarScores = {};
  const pillarLabels = {};
  const pillarDetails = {};
  const allScores = [];

  for (const pillar of PILLARS) {
    const items = ASSESSMENT_ITEMS[pillar];
    const pillarResponses = responses[pillar];

    const details = [];
    const scores = [];
    for (const item of items) {
      const itemScore = pillarResponses[item.id];
      scores.push(itemScore);
      allScores.push(itemScore);
      details.push({
        id: item.id,
        title: item.title,
        score: itemScore,
        label: maturityLabel(itemScore),
      });
    }

    const avg =
      Math.round((scores.reduce((a, b) => a + b, 0) / scores.length) * 100) /
      100;
    pillarScores[pillar] = avg;
    pillarLabels[pillar] = maturityLabel(avg);
    pillarDetails[pillar] = details;
  }

  const composite =
    Math.round(
      (allScores.reduce((a, b) => a + b, 0) / allScores.length) * 100
    ) / 100;

  return {
    pillarScores,
    pillarLabels,
    pillarDetails,
    compositeScore: composite,
    compositeLabel: maturityLabel(composite),
    totalItems: allScores.length,
  };
}

/**
 * Generate a prioritized implementation roadmap.
 *
 * Identifies lowest-scoring pillars and returns prioritized steps
 * with effort estimates.
 *
 * @param {Object} responses - Dict keyed by pillar name, values are objects of
 *   item_id -> score (1-4).
 * @returns {Object} Result with:
 *   - priorities: array of pillars sorted by score (lowest first)
 *   - recommendations: array of recommendation objects
 *   - quickWins: actions achievable in 1-3 months
 *   - strategicInitiatives: actions requiring 9+ months
 */
function generateRoadmap(responses) {
  const result = scoreMaturity(responses);
  const pillarScores = result.pillarScores;

  // Sort pillars by score ascending (lowest first = highest priority)
  const sortedPillars = Object.entries(pillarScores).sort(
    (a, b) => a[1] - b[1]
  );

  const priorities = sortedPillars.map((p) => p[0]);
  const recommendations = [];
  const quickWins = [];
  const strategicInitiatives = [];

  for (const [pillar, avgScore] of sortedPillars) {
    const currentLevel = Math.floor(avgScore);
    if (currentLevel >= 4) continue; // already optimal

    const targetLevel = currentLevel + 1;
    const effortKey = `${currentLevel}->${targetLevel}`;
    const effortInfo = EFFORT_BENCHMARKS[effortKey] || EFFORT_BENCHMARKS["1->2"];

    const actions = (IMPROVEMENT_ACTIONS[pillar] || {})[targetLevel] || [];
    const deps = PILLAR_DEPENDENCIES[pillar] || {};

    const rec = {
      pillar,
      currentScore: avgScore,
      currentLabel: maturityLabel(avgScore),
      targetLevel,
      targetLabel: maturityLabel(targetLevel),
      effort: effortInfo.effort,
      timeline: effortInfo.timeline,
      actions,
      dependencies: deps.prerequisites || [],
    };
    recommendations.push(rec);

    if (effortInfo.effort === "quick-win") {
      for (const action of actions) {
        quickWins.push({
          pillar,
          action,
          timeline: effortInfo.timeline,
        });
      }
    } else if (effortInfo.effort === "strategic") {
      for (const action of actions) {
        strategicInitiatives.push({
          pillar,
          action,
          timeline: effortInfo.timeline,
        });
      }
    }
  }

  return {
    priorities,
    recommendations,
    quickWins,
    strategicInitiatives,
  };
}

/**
 * Return dependency information for a given pillar.
 *
 * @param {string} pillar - Name of the pillar (must match one of the 5 CISA pillars).
 * @returns {Object} Dependencies with prerequisites, co_dependencies, enables, rationale.
 * @throws {Error} If pillar name is not recognized.
 */
function pillarDependencies(pillar) {
  if (!(pillar in PILLAR_DEPENDENCIES)) {
    const valid = PILLARS.join(", ");
    throw new Error(`Unknown pillar: '${pillar}'. Valid pillars: ${valid}`);
  }

  return PILLAR_DEPENDENCIES[pillar];
}

module.exports = {
  maturityLabel,
  getAssessmentItems,
  scoreMaturity,
  generateRoadmap,
  pillarDependencies,
  PILLARS,
  ASSESSMENT_ITEMS,
  PILLAR_DEPENDENCIES,
};
