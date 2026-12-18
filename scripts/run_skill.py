#!/usr/bin/env python3
"""Python runner and input validator for uxd-design-to-dev-handoff-spec."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
