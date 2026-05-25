/**
 * Tests for zero-trust-maturity package — 30+ test cases.
 *
 * Run: node test/test.js
 */

"use strict";

const assert = require("assert");
const {
  maturityLabel,
  getAssessmentItems,
  scoreMaturity,
  generateRoadmap,
  pillarDependencies,
  PILLARS,
  ASSESSMENT_ITEMS,
  PILLAR_DEPENDENCIES,
} = require("../index");

let passed = 0;
let failed = 0;

function test(name, fn) {
  try {
    fn();
    passed++;
    console.log(`  PASS  ${name}`);
  } catch (err) {
    failed++;
    console.log(`  FAIL  ${name}`);
    console.log(`        ${err.message}`);
  }
}

// ── Helpers ─────────────────────────────────────────────

function makeResponses(defaultScore) {
  const responses = {};
  for (const [pillar, items] of Object.entries(ASSESSMENT_ITEMS)) {
    responses[pillar] = {};
    for (const item of items) {
      responses[pillar][item.id] = defaultScore;
    }
  }
  return responses;
}

function makeMixedResponses() {
  const responses = {};
  for (const [pillar, items] of Object.entries(ASSESSMENT_ITEMS)) {
    responses[pillar] = {};
    items.forEach((item, i) => {
      responses[pillar][item.id] = (i % 4) + 1;
    });
  }
  return responses;
}

// ── maturityLabel ──────────────────────────────────────

console.log("\nmaturityLabel");

test("returns Traditional for score 1", () => {
  assert.strictEqual(maturityLabel(1), "Traditional");
});

test("returns Traditional for score 1.0", () => {
  assert.strictEqual(maturityLabel(1.0), "Traditional");
});

test("returns Traditional for score 1.49", () => {
  assert.strictEqual(maturityLabel(1.49), "Traditional");
});

test("returns Initial for score 1.5", () => {
  assert.strictEqual(maturityLabel(1.5), "Initial");
});

test("returns Initial for score 2", () => {
  assert.strictEqual(maturityLabel(2), "Initial");
});

test("returns Initial for score 2.49", () => {
  assert.strictEqual(maturityLabel(2.49), "Initial");
});

test("returns Advanced for score 2.5", () => {
  assert.strictEqual(maturityLabel(2.5), "Advanced");
});

test("returns Advanced for score 3", () => {
  assert.strictEqual(maturityLabel(3), "Advanced");
});

test("returns Advanced for score 3.49", () => {
  assert.strictEqual(maturityLabel(3.49), "Advanced");
});

test("returns Optimal for score 3.5", () => {
  assert.strictEqual(maturityLabel(3.5), "Optimal");
});

test("returns Optimal for score 4", () => {
  assert.strictEqual(maturityLabel(4), "Optimal");
});

test("throws RangeError for score below 1", () => {
  assert.throws(() => maturityLabel(0), RangeError);
});

test("throws RangeError for score above 4", () => {
  assert.throws(() => maturityLabel(5), RangeError);
});

test("throws TypeError for non-numeric score", () => {
  assert.throws(() => maturityLabel("high"), TypeError);
});

// ── getAssessmentItems ────────────────────────────────

console.log("\ngetAssessmentItems");

test("returns all five pillars", () => {
  const items = getAssessmentItems();
  const keys = Object.keys(items).sort();
  const expected = [...PILLARS].sort();
  assert.deepStrictEqual(keys, expected);
});

test("contains 22 total items", () => {
  const items = getAssessmentItems();
  let total = 0;
  for (const pillarItems of Object.values(items)) {
    total += pillarItems.length;
  }
  assert.strictEqual(total, 22);
});

test("Identity has 5 items", () => {
  assert.strictEqual(getAssessmentItems().Identity.length, 5);
});

test("Devices has 4 items", () => {
  assert.strictEqual(getAssessmentItems().Devices.length, 4);
});

test("Networks has 5 items", () => {
  assert.strictEqual(getAssessmentItems().Networks.length, 5);
});

test("Applications & Workloads has 4 items", () => {
  assert.strictEqual(
    getAssessmentItems()["Applications & Workloads"].length,
    4
  );
});

test("Data has 4 items", () => {
  assert.strictEqual(getAssessmentItems().Data.length, 4);
});

test("each item has four criteria levels", () => {
  const items = getAssessmentItems();
  for (const [pillar, pillarItems] of Object.entries(items)) {
    for (const item of pillarItems) {
      const keys = Object.keys(item.criteria).map(Number).sort();
      assert.deepStrictEqual(
        keys,
        [1, 2, 3, 4],
        `Item ${item.id} missing criteria levels`
      );
    }
  }
});

test("each item has required fields", () => {
  const required = ["id", "title", "description", "criteria"];
  const items = getAssessmentItems();
  for (const pillarItems of Object.values(items)) {
    for (const item of pillarItems) {
      for (const field of required) {
        assert.ok(
          field in item,
          `Item ${item.id} missing field: ${field}`
        );
      }
    }
  }
});

test("item IDs are unique", () => {
  const items = getAssessmentItems();
  const allIds = [];
  for (const pillarItems of Object.values(items)) {
    for (const item of pillarItems) {
      allIds.push(item.id);
    }
  }
  assert.strictEqual(allIds.length, new Set(allIds).size);
});

// ── scoreMaturity ──────────────────────────────────────

console.log("\nscoreMaturity");

test("all Traditional scores → composite 1.0 Traditional", () => {
  const result = scoreMaturity(makeResponses(1));
  assert.strictEqual(result.compositeScore, 1.0);
  assert.strictEqual(result.compositeLabel, "Traditional");
  for (const pillar of PILLARS) {
    assert.strictEqual(result.pillarScores[pillar], 1.0);
    assert.strictEqual(result.pillarLabels[pillar], "Traditional");
  }
});

test("all Optimal scores → composite 4.0 Optimal", () => {
  const result = scoreMaturity(makeResponses(4));
  assert.strictEqual(result.compositeScore, 4.0);
  assert.strictEqual(result.compositeLabel, "Optimal");
  for (const pillar of PILLARS) {
    assert.strictEqual(result.pillarScores[pillar], 4.0);
    assert.strictEqual(result.pillarLabels[pillar], "Optimal");
  }
});

test("all Initial scores → composite 2.0 Initial", () => {
  const result = scoreMaturity(makeResponses(2));
  assert.strictEqual(result.compositeScore, 2.0);
  assert.strictEqual(result.compositeLabel, "Initial");
});

test("mixed scores → composite between 1 and 4", () => {
  const result = scoreMaturity(makeMixedResponses());
  assert.ok(result.compositeScore >= 1 && result.compositeScore <= 4);
  assert.strictEqual(result.totalItems, 22);
});

test("pillar details present for all pillars", () => {
  const result = scoreMaturity(makeResponses(3));
  for (const pillar of PILLARS) {
    const details = result.pillarDetails[pillar];
    assert.strictEqual(details.length, ASSESSMENT_ITEMS[pillar].length);
    for (const detail of details) {
      assert.ok("id" in detail);
      assert.ok("title" in detail);
      assert.ok("score" in detail);
      assert.ok("label" in detail);
    }
  }
});

test("total items is 22", () => {
  assert.strictEqual(scoreMaturity(makeResponses(2)).totalItems, 22);
});

test("missing pillar throws Error", () => {
  const responses = makeResponses(2);
  delete responses.Identity;
  assert.throws(() => scoreMaturity(responses), /Missing pillar/);
});

test("missing item throws Error", () => {
  const responses = makeResponses(2);
  delete responses.Identity["ID-1"];
  assert.throws(() => scoreMaturity(responses), /Missing assessment items/);
});

test("invalid score (5) throws RangeError", () => {
  const responses = makeResponses(2);
  responses.Identity["ID-1"] = 5;
  assert.throws(() => scoreMaturity(responses), /between 1 and 4/);
});

test("string score throws TypeError", () => {
  const responses = makeResponses(2);
  responses.Identity["ID-1"] = "high";
  assert.throws(() => scoreMaturity(responses), /must be a number/);
});

test("non-object responses throws TypeError", () => {
  assert.throws(() => scoreMaturity("invalid"), TypeError);
});

test("unknown item ID throws Error", () => {
  const responses = makeResponses(2);
  responses.Identity["FAKE-99"] = 3;
  assert.throws(() => scoreMaturity(responses), /Unknown assessment item/);
});

// ── generateRoadmap ────────────────────────────────────

console.log("\ngenerateRoadmap");

test("roadmap has required structure", () => {
  const roadmap = generateRoadmap(makeResponses(2));
  assert.ok("priorities" in roadmap);
  assert.ok("recommendations" in roadmap);
  assert.ok("quickWins" in roadmap);
  assert.ok("strategicInitiatives" in roadmap);
});

test("priorities sorted by score — weakest first", () => {
  const responses = makeResponses(2);
  for (const id of Object.keys(responses.Identity)) {
    responses.Identity[id] = 1;
  }
  const roadmap = generateRoadmap(responses);
  assert.strictEqual(roadmap.priorities[0], "Identity");
});

test("all Optimal → no recommendations", () => {
  const roadmap = generateRoadmap(makeResponses(4));
  assert.strictEqual(roadmap.recommendations.length, 0);
  assert.strictEqual(roadmap.quickWins.length, 0);
});

test("all Traditional → has quick wins", () => {
  const roadmap = generateRoadmap(makeResponses(1));
  assert.ok(roadmap.quickWins.length > 0);
  for (const qw of roadmap.quickWins) {
    assert.ok("pillar" in qw);
    assert.ok("action" in qw);
    assert.ok("timeline" in qw);
  }
});

test("recommendations have actions", () => {
  const roadmap = generateRoadmap(makeResponses(1));
  for (const rec of roadmap.recommendations) {
    assert.ok("actions" in rec);
    assert.ok(rec.actions.length > 0);
  }
});

test("recommendations have valid effort classification", () => {
  const roadmap = generateRoadmap(makeResponses(2));
  for (const rec of roadmap.recommendations) {
    assert.ok(
      ["quick-win", "medium", "strategic"].includes(rec.effort),
      `Invalid effort: ${rec.effort}`
    );
  }
});

test("recommendations have dependencies array", () => {
  const roadmap = generateRoadmap(makeResponses(1));
  for (const rec of roadmap.recommendations) {
    assert.ok("dependencies" in rec);
    assert.ok(Array.isArray(rec.dependencies));
  }
});

test("weakest pillar appears first in priorities", () => {
  const responses = makeResponses(3);
  for (const id of Object.keys(responses.Data)) {
    responses.Data[id] = 1;
  }
  const roadmap = generateRoadmap(responses);
  assert.strictEqual(roadmap.priorities[0], "Data");
});

// ── pillarDependencies ─────────────────────────────────

console.log("\npillarDependencies");

test("Identity is foundational (no prerequisites)", () => {
  const deps = pillarDependencies("Identity");
  assert.deepStrictEqual(deps.prerequisites, []);
  assert.ok(deps.enables.length > 0);
});

test("Data depends on Identity", () => {
  const deps = pillarDependencies("Data");
  assert.ok(deps.prerequisites.includes("Identity"));
});

test("Networks depends on Identity and Devices", () => {
  const deps = pillarDependencies("Networks");
  assert.ok(deps.prerequisites.includes("Identity"));
  assert.ok(deps.prerequisites.includes("Devices"));
});

test("all pillars have dependency info", () => {
  for (const pillar of PILLARS) {
    const deps = pillarDependencies(pillar);
    assert.ok("prerequisites" in deps);
    assert.ok("co_dependencies" in deps);
    assert.ok("enables" in deps);
    assert.ok("rationale" in deps);
  }
});

test("unknown pillar throws Error", () => {
  assert.throws(() => pillarDependencies("Unicorns"), /Unknown pillar/);
});

test("dependency rationale is a non-empty string", () => {
  for (const pillar of PILLARS) {
    const deps = pillarDependencies(pillar);
    assert.strictEqual(typeof deps.rationale, "string");
    assert.ok(deps.rationale.length > 0);
  }
});

// ── Integration ─────────────────────────────────────────

console.log("\nIntegration");

test("full assessment workflow: get items → score → roadmap → deps", () => {
  const items = getAssessmentItems();
  assert.strictEqual(Object.keys(items).length, 5);

  // Build responses from assessment items
  const responses = {};
  for (const [pillar, pillarItems] of Object.entries(items)) {
    responses[pillar] = {};
    for (const item of pillarItems) {
      responses[pillar][item.id] = 2;
    }
  }

  // Score
  const result = scoreMaturity(responses);
  assert.strictEqual(result.compositeScore, 2.0);
  assert.strictEqual(result.totalItems, 22);

  // Roadmap
  const roadmap = generateRoadmap(responses);
  assert.strictEqual(roadmap.priorities.length, 5);
  assert.ok(roadmap.recommendations.length > 0);

  // Dependencies
  for (const pillar of PILLARS) {
    const deps = pillarDependencies(pillar);
    assert.strictEqual(typeof deps, "object");
  }
});

test("asymmetric maturity: strong Identity, weak Data → Data-first roadmap", () => {
  const responses = makeResponses(3);
  for (const id of Object.keys(responses.Data)) {
    responses.Data[id] = 1;
  }
  for (const id of Object.keys(responses.Identity)) {
    responses.Identity[id] = 4;
  }

  const result = scoreMaturity(responses);
  assert.strictEqual(result.pillarLabels.Identity, "Optimal");
  assert.strictEqual(result.pillarLabels.Data, "Traditional");

  const roadmap = generateRoadmap(responses);
  assert.strictEqual(roadmap.priorities[0], "Data");

  // Identity should not appear in recommendations (already optimal)
  const recPillars = roadmap.recommendations.map((r) => r.pillar);
  assert.ok(!recPillars.includes("Identity"));
});

// ── Summary ────────────────────────────────────────────

console.log(`\n${passed + failed} tests: ${passed} passed, ${failed} failed\n`);

if (failed > 0) {
  process.exit(1);
}
