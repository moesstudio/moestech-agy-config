---
name: premium-ui-microinteractions
description: "10 signature premium UI & motion micro-interactions (Magnetic button, Spotlight card, Tilt card, Scroll reveal, Sticky header, Hover feedback, Dropdown menu, Custom cursor, Smooth scrolling, Back to top) with exact CSS/Tailwind/Framer Motion physics, restraint rules, and accessibility guardrails. Use when building polished web apps, landing pages, or dashboards that need refined, high-craft motion graphics."
date_added: 2026-12-25
source_type: custom
author: MoesTech
---

# Premium UI & Motion Micro-Interactions (10 Signature Effects)

## Core Motion Philosophy

Premium motion feels **effortless, responsive, and restrained** — never loud, sluggish, or distracting.

- **Physics & Curves**:
  - Entrances / reveals: `cubic-bezier(0.22, 1, 0.36, 1)` (`400–650ms`).
  - Micro-feedback / menus: `150–220ms` ease-out.
  - Tactile snaps (magnetic, tilt, cursor, press): spring `stiffness: 300–420, damping: 24–32`.
- **GPU-Only Animation**: Animate only `transform`, `opacity`, and lightweight CSS custom properties (`--mouse-x`, `--mouse-y`). Never animate `top`, `left`, `width`, `height`, or `box-shadow` continuously on scroll/pointer move.
- **Restraint by Context**: Do not force all 10 effects onto every screen. Pick the right subset for the product type (see Selection Matrix below).

---

## The 10 Signature Effects

### 1. Magnetic Button
Subtly pulls primary CTAs or floating icon buttons toward the pointer when hovered.
- Track pointer offset `(dx, dy)` relative to button center using Framer Motion `useMotionValue` + `useSpring` (zero React re-renders).
- Translate button by `20%–30%` of offset, clamped to `±8px–12px`.
- Optional depth: translate inner label/icon by an extra `10%–15%` for micro-parallax.
- Snap back smoothly (`stiffness: 350, damping: 20`) on `pointerleave`.

### 2. Spotlight Card
Soft cursor-following light pool across dark or glass cards, illuminating borders and surface texture.
- Update `--mouse-x` and `--mouse-y` on `onPointerMove` via `el.style.setProperty(...)`.
- Render a pseudo-element overlay:
  ```css
  background: radial-gradient(
    420px circle at var(--mouse-x, 50%) var(--mouse-y, 50%),
    rgba(255, 255, 255, 0.12),
    transparent 65%
  );
  ```
- Fade spotlight `opacity: 0 -> 1` over `250ms` on hover; pair with a subtle border glow mask.

### 3. Tilt Card
Gentle 3D perspective tilt responding to cursor coordinates on showcase/feature cards.
- Wrap or apply `perspective: 900px` and `transform-style: preserve-3d`.
- Map normalized pointer coordinates `[-0.5, 0.5]` to subtle `rotateX` / `rotateY` capped at **`±5°` to `±8°`** (never exaggerated angles).
- Add a faint diagonal glare/sheen layer shifting opposite the tilt, and spring back to `0deg` on leave.

### 4. Scroll Reveal
Progressive content entrance as sections enter the viewport.
- Use `IntersectionObserver` or Framer Motion `whileInView` with `viewport={{ once: true, amount: 0.2 }}`.
- Animate `y: 20 -> 0` and `opacity: 0 -> 1` (`550ms`, `[0.22, 1, 0.36, 1]`).
- Stagger sibling cards or list items by `60–80ms` (`staggerChildren: 0.07`).
- Never gate above-the-fold hero content behind scroll reveal; animate it immediately on mount.

### 5. Sticky Header
Persistent top navigation that adapts smoothly once the user scrolls past the hero.
- `position: sticky; top: 0; z-index: 40`.
- Past `scrollY > 24px`, transition smoothly: compact vertical padding (`py-4 -> py-2.5`), frosted translucent surface (`backdrop-filter: blur(16px)`), and subtle hairline bottom border (`border-white/10` or `border-black/5`).
- On long-form reading pages, optionally hide on scroll-down and reappear immediately on scroll-up.

### 6. Hover Feedback
Crisp, immediate tactile response on every clickable element (buttons, cards, links, rows).
- Combine subtle elevation (`translateY(-2px)` or `scale(1.015)`), border/color brightening, and directional icon nudge (`group-hover:translate-x-1` on arrows).
- Always pair hover with tactile press feedback (`active:scale-[0.97]` or `whileTap={{ scale: 0.97 }}`).
- Keep duration snappy (`150–200ms`).

### 7. Dropdown Menu
Fluid, anchored contextual menus without abrupt popping.
- Set `transform-origin` to match the trigger anchor (e.g., `origin-top-right`).
- Animate open/close with `AnimatePresence`: `opacity: 0 -> 1`, `scale: 0.95 -> 1`, `y: -6 -> 0` (`160–200ms` ease-out).
- Support keyboard navigation (`Escape` to close, Arrow Up/Down to move focus) and click-outside dismissal.

### 8. Custom Cursor
Refined pointer + trailing ring for editorial, portfolio, or creative showcase websites.
- **Desktop fine pointers only**: guard with `@media (hover: hover) and (pointer: fine)` and disable completely on touch devices.
- Render `fixed top-0 left-0 pointer-events-none z-[9999]` dot + spring-lagged outer ring updated via `transform: translate3d(x, y, 0)` (no React state updates on mousemove).
- Morph ring scale/label on elements marked `data-cursor="pointer" | "view" | "drag"`.
- **Skip** on dense data-entry apps or admin dashboards where native OS cursor precision is critical.

### 9. Smooth Scrolling
Silky anchor navigation and scroll rhythm without breaking native usability.
- Enable CSS `scroll-behavior: smooth` and set `scroll-margin-top` equal to the sticky header height + `16px` on all anchor targets.
- For marketing/showcase pages that warrant inertial scrolling (e.g., Lenis), keep wheel responsiveness crisp and exclude nested scrollable containers (`data-lenis-prevent`) like modals, code blocks, and tables.

### 10. Back to Top
Unobtrusive quick-return button for long pages.
- Fixed bottom-right (`bottom-6 right-6 z-40`), hidden until `scrollY > 400px`.
- Reveal via fade + upward slide (`y: 16 -> 0`, `opacity: 0 -> 1`).
- Optional premium touch: circular SVG progress ring around the upward arrow showing live page scroll percentage.

---

## Selection Matrix by App Type

| App Type | Recommended Always | Use Selectively | Usually Skip |
| :--- | :--- | :--- | :--- |
| **Landing / Portfolio / Showcase** | Scroll reveal, Sticky header, Hover feedback, Smooth scrolling, Back to top, Spotlight card | Magnetic button, Tilt card, Custom cursor, Dropdown menu | — |
| **SaaS / Admin Dashboard** | Sticky header, Hover feedback, Dropdown menu, Spotlight card (KPIs) | Magnetic button (primary CTA), Back to top, Scroll reveal (subtle) | Custom cursor, Tilt card (on data tables/forms), Inertial scroll hijacking |
| **Docs / Content / Blog** | Sticky header, Smooth scrolling, Back to top, Hover feedback, Dropdown menu | Scroll reveal (subtle) | Custom cursor, Tilt card, Magnetic button |

---

## Accessibility & Performance Guardrails

1. **Touch Devices**: Disable pointer-driven effects (Magnetic, Spotlight, Tilt, Custom Cursor) on coarse/touch pointers (`window.matchMedia('(hover: hover) and (pointer: fine)').matches`).
2. **Reduced Motion**: Respect `@media (prefers-reduced-motion: reduce)` and Framer Motion `useReducedMotion()` — replace transforms, tilt, magnetic pull, and smooth scroll with instant or `120ms` opacity fades.
3. **Zero Re-Render Pointer Loops**: Never store raw `mousemove` coordinates in React `useState`; always use `useMotionValue`, refs, or direct CSS custom property updates.
