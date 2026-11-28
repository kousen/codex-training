# React Registration Form Starter (Lab 7)

This file overrides the parent `exercises/react-forms/AGENTS.md` (which describes
the completed Jest reference app) for work inside `starter/`.

## Starter Stack
- **Framework**: React 19 + TypeScript 5.9 (strict mode)
- **Build Tool**: Vite 8
- **Forms & Validation**: React Hook Form 7 + `@hookform/resolvers` + Zod 4 (`z.email()` preferred over deprecated `z.string().email()`)
- **Testing**: **Vitest** + React Testing Library + jsdom (do NOT switch to Jest)
- **Styling**: Add Tailwind CSS when requested in Step 1 (do not assume it is pre-installed)

## Conventions
- Keep all work inside `starter/`; do not modify the completed reference app in `../src/`.
- Prefer TypeScript strict mode with no `any` types.
- Follow WCAG 2.1 AA accessibility practices (labels, `aria-invalid`, `aria-describedby`, keyboard focus management).
- Verify changes with `npm run type-check`, `npm test -- --run`, and `npm run build`.
