---
name: uxd-design-to-dev-handoff-spec
description: >-
  Use when: Preparing a Figma feature or component for sprint development. Produces unambiguous design-to-engineering handoff specifications documenting tokens, responsive behavior, interactive states, edge cases, and acceptance criteria. Produces: Annotated design spec linking semantic tokens and reusable component variants. | Kích hoạt khi cần: Đặc tả bàn giao Design-to-Dev đầy đủ trạng thái và trường hợp biên - Tạo tài liệu bàn giao từ thiết kế sang kỹ thuật không mơ hồ, ghi rõ design token, hành vi responsive, mọi trạng thái tương tác, trường hợp biên và tiêu chí nghiệm thu..
---

# Complete Design-to-Engineering Specs Covering States and Edge Cases (Đặc tả bàn giao Design-to-Dev đầy đủ trạng thái và trường hợp biên)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** UI/UX & Design Systems | **Repository:** `vbc-official/uxd-design-to-dev-handoff-spec`
> **VI Summary:** Tạo tài liệu bàn giao từ thiết kế sang kỹ thuật không mơ hồ, ghi rõ design token, hành vi responsive, mọi trạng thái tương tác, trường hợp biên và tiêu chí nghiệm thu.

## 1. When to Use / Khi nào kích hoạt
- Preparing a Figma feature or component for sprint development.
- Eliminating back-and-forth Slack questions and 'doesn't match the mockup' QA bugs.
- Handing off complex interactive flows with async states, validation, and responsive rules.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- A static happy-path mockup is never a complete spec; engineers need all interactive states, edge cases, and responsive rules.
- Reference semantic design tokens and existing component names rather than raw hex codes or pixel guesses.
- Document behavior in testable Given/When/Then or state-table format so QA and engineering share one source of truth.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Design Files / Screens** | Figma frames, prototypes, or component variants ready for implementation. |
| **Design System / Tech Stack** | Target framework (React, Tailwind, iOS/Android) and existing component library. |
| **API / Data Contracts** | Expected field lengths, nullable fields, pagination limits, and async error codes. |
| **Acceptance Scope** | Target browsers, breakpoints, and accessibility requirements. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- State Completeness: Every interactive element must specify Default + Hover + Focus-Visible + Active + Disabled (+ Error/Loading where applicable).
- Edge-Case Trio: Test every container with Min content (1 char/0 items), Typical content, and Max content (120+ chars / 999+ items).
- Token-First Rule: Annotate with token names (e.g., bg.surface.elevated, space.4) rather than raw values.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Handing off only a 1440px desktop happy-path frame with 3-word names, leaving engineers to guess mobile layout and long-text wrapping.
- [!] Using custom one-off spacing or colors instead of reusing existing design-system components.
- [!] Omitting focus order, Escape-key behavior, and error-state copy from the ticket.

### Verification Checklist
- [ ] Annotated design spec linking semantic tokens and reusable component variants.
- [ ] Interactive state matrix (Default, Hover, Focus, Active, Disabled, Loading, Error).
- [ ] Edge-case & responsive behavior table (truncation, fallbacks, breakpoints).
- [ ] Engineering & QA acceptance criteria checklist covering functionality and accessibility.
