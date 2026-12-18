#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
  "id": "296",
  "slug": "uxd-design-to-dev-handoff-spec",
  "title": "Complete Design-to-Engineering Specs Covering States and Edge Cases",
  "description": "Produces unambiguous design-to-engineering handoff specifications documenting tokens, responsive behavior, interactive states, edge cases, and acceptance criteria.",
  "category": "UI/UX & Design Systems",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Design Files / Screens",
      "detail": "Figma frames, prototypes, or component variants ready for implementation."
    },
    {
      "field": "Design System / Tech Stack",
      "detail": "Target framework (React, Tailwind, iOS/Android) and existing component library."
    },
    {
      "field": "API / Data Contracts",
      "detail": "Expected field lengths, nullable fields, pagination limits, and async error codes."
    },
    {
      "field": "Acceptance Scope",
      "detail": "Target browsers, breakpoints, and accessibility requirements."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Audit & Clean Design Files Before Handoff",
      "actions": [
        "Verify all colors, type styles, and spacings use linked design tokens (zero detached styles).",
        "Name layers/frames semantically and group screens into logical flow sections."
      ]
    },
    {
      "stepTitle": "Document Component Anatomy & Interactive States",
      "actions": [
        "Specify every interactive state: Default, Hover, Focus-Visible, Active/Pressed, Disabled, Loading, Selected, and Error.",
        "Define exact transition durations, easing curves, and z-index layering for overlays."
      ]
    },
    {
      "stepTitle": "Specify Content Edge Cases & Data Extremes",
      "actions": [
        "Define truncation rules (single-line ellipsis vs. 2-line clamp vs. wrap) for long titles, user names, and localized strings.",
        "Specify minimum/maximum item counts, missing avatar fallbacks (initials), and zero/empty/error states."
      ]
    },
    {
      "stepTitle": "Detail Responsive & Accessibility Behavior",
      "actions": [
        "Provide explicit layout behavior at mobile, tablet, and desktop breakpoints (stacking, hiding columns, fluid vs. fixed widths).",
        "Annotate heading levels, landmarks, tab order, keyboard shortcuts, and ARIA labels."
      ]
    },
    {
      "stepTitle": "Walk Through with Engineering & Lock Acceptance Criteria",
      "actions": [
        "Run a 15-minute async or live handoff walkthrough to surface technical constraints early.",
        "Publish a concise acceptance checklist engineers and QA can verify before closing the ticket."
      ]
    }
  ],
  "rules": [
    "State Completeness: Every interactive element must specify Default + Hover + Focus-Visible + Active + Disabled (+ Error/Loading where applicable).",
    "Edge-Case Trio: Test every container with Min content (1 char/0 items), Typical content, and Max content (120+ chars / 999+ items).",
    "Token-First Rule: Annotate with token names (e.g., bg.surface.elevated, space.4) rather than raw values."
  ],
  "pitfalls": [
    "Handing off only a 1440px desktop happy-path frame with 3-word names, leaving engineers to guess mobile layout and long-text wrapping.",
    "Using custom one-off spacing or colors instead of reusing existing design-system components.",
    "Omitting focus order, Escape-key behavior, and error-state copy from the ticket."
  ],
  "checklist": [
    "Annotated design spec linking semantic tokens and reusable component variants.",
    "Interactive state matrix (Default, Hover, Focus, Active, Disabled, Loading, Error).",
    "Edge-case & responsive behavior table (truncation, fallbacks, breakpoints).",
    "Engineering & QA acceptance criteria checklist covering functionality and accessibility."
  ]
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
