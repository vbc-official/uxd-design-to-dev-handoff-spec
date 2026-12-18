# Complete Design-to-Engineering Specs Covering States and Edge Cases (Đặc tả bàn giao Design-to-Dev đầy đủ trạng thái và trường hợp biên)

> **Category / Danh mục:** UI/UX & Design Systems | **Repository:** `vbc-official/uxd-design-to-dev-handoff-spec` | **License:** MIT

- **EN:** Produces unambiguous design-to-engineering handoff specifications documenting tokens, responsive behavior, interactive states, edge cases, and acceptance criteria.
- **VI:** **Đặc tả bàn giao Design-to-Dev đầy đủ trạng thái và trường hợp biên** - Tạo tài liệu bàn giao từ thiết kế sang kỹ thuật không mơ hồ, ghi rõ design token, hành vi responsive, mọi trạng thái tương tác, trường hợp biên và tiêu chí nghiệm thu.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Complete Design-to-Engineering Specs Covering States and Edge Cases** (**Đặc tả bàn giao Design-to-Dev đầy đủ trạng thái và trường hợp biên**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Preparing a Figma feature or component for sprint development.
- Eliminating back-and-forth Slack questions and 'doesn't match the mockup' QA bugs.
- Handing off complex interactive flows with async states, validation, and responsive rules.

**Sample Prompts (EN / VI):**
- *"Use `uxd-design-to-dev-handoff-spec` to execute Complete Design-to-Engineering Specs Covering States and Edge Cases for my current project."*
- *"Áp dụng skill `uxd-design-to-dev-handoff-spec` (Đặc tả bàn giao Design-to-Dev đầy đủ trạng thái và trường hợp biên) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Complete Design-to-Engineering Specs Covering States and Edge Cases."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- A static happy-path mockup is never a complete spec; engineers need all interactive states, edge cases, and responsive rules.
- Reference semantic design tokens and existing component names rather than raw hex codes or pixel guesses.
- Document behavior in testable Given/When/Then or state-table format so QA and engineering share one source of truth.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Design Files / Screens** | Figma frames, prototypes, or component variants ready for implementation. |
| **Design System / Tech Stack** | Target framework (React, Tailwind, iOS/Android) and existing component library. |
| **API / Data Contracts** | Expected field lengths, nullable fields, pagination limits, and async error codes. |
| **Acceptance Scope** | Target browsers, breakpoints, and accessibility requirements. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Design Files / Screens": "<Figma frames, prototypes, or component variants >",
  "Design System / Tech Stack": "<Target framework (React, Tailwind, iOS/Android) >",
  "API / Data Contracts": "<Expected field lengths, nullable fields, paginat>",
  "Acceptance Scope": "<Target browsers, breakpoints, and accessibility >"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Audit & Clean Design Files Before Handoff
  - Verify all colors, type styles, and spacings use linked design tokens (zero detached styles).
  - Name layers/frames semantically and group screens into logical flow sections.

### Step 2: Document Component Anatomy & Interactive States
  - Specify every interactive state: Default, Hover, Focus-Visible, Active/Pressed, Disabled, Loading, Selected, and Error.
  - Define exact transition durations, easing curves, and z-index layering for overlays.

### Step 3: Specify Content Edge Cases & Data Extremes
  - Define truncation rules (single-line ellipsis vs. 2-line clamp vs. wrap) for long titles, user names, and localized strings.
  - Specify minimum/maximum item counts, missing avatar fallbacks (initials), and zero/empty/error states.

### Step 4: Detail Responsive & Accessibility Behavior
  - Provide explicit layout behavior at mobile, tablet, and desktop breakpoints (stacking, hiding columns, fluid vs. fixed widths).
  - Annotate heading levels, landmarks, tab order, keyboard shortcuts, and ARIA labels.

### Step 5: Walk Through with Engineering & Lock Acceptance Criteria
  - Run a 15-minute async or live handoff walkthrough to surface technical constraints early.
  - Publish a concise acceptance checklist engineers and QA can verify before closing the ticket.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- State Completeness: Every interactive element must specify Default + Hover + Focus-Visible + Active + Disabled (+ Error/Loading where applicable).
- Edge-Case Trio: Test every container with Min content (1 char/0 items), Typical content, and Max content (120+ chars / 999+ items).
- Token-First Rule: Annotate with token names (e.g., bg.surface.elevated, space.4) rather than raw values.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Handing off only a 1440px desktop happy-path frame with 3-word names, leaving engineers to guess mobile layout and long-text wrapping.
- [!] Using custom one-off spacing or colors instead of reusing existing design-system components.
- [!] Omitting focus order, Escape-key behavior, and error-state copy from the ticket.

### Verification Checklist
- [ ] Annotated design spec linking semantic tokens and reusable component variants.
- [ ] Interactive state matrix (Default, Hover, Focus, Active, Disabled, Loading, Error).
- [ ] Edge-case & responsive behavior table (truncation, fallbacks, breakpoints).
- [ ] Engineering & QA acceptance criteria checklist covering functionality and accessibility.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/uxd-design-to-dev-handoff-spec.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\uxd-design-to-dev-handoff-spec` (Windows) or `~/.gemini/config/plugins/uxd-design-to-dev-handoff-spec` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/uxd-design-to-dev-handoff-spec/` into `.agents/skills/uxd-design-to-dev-handoff-spec` or `.claude/skills/uxd-design-to-dev-handoff-spec`.

### Repository Layout / Cấu trúc tệp
```text
uxd-design-to-dev-handoff-spec/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/uxd-design-to-dev-handoff-spec/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
