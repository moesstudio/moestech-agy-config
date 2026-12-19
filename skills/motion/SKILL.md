---
name: motion
description: Production guide for Motion (formerly Framer Motion, v12+) animations in React and vanilla JavaScript. Use when implementing UI transitions, spring physics, AnimatePresence enter/exit, layout animations, gestures, scroll-linked animations, or optimizing animation performance to 60fps.
---

# Motion (v12+) Animation Skill

Modern, high-performance UI animations for React (`motion/react`) and vanilla JavaScript (`motion`).

## 1. Installation & Imports (v12+)

```bash
npm install motion
```

- **React:** Always import from `motion/react` (NOT the legacy `framer-motion` package unless the project already pins `framer-motion`).
  ```tsx
  import { motion, AnimatePresence, useScroll, useTransform, useSpring } from "motion/react";
  ```
- **Vanilla JS / Canvas / Web:**
  ```ts
  import { animate, stagger, scroll, inView } from "motion";
  ```
- **Bundle Size Optimization:** Use `LazyMotion` + `domAnimation` (or `domMax` for layout/drag) with `m.div` in performance-critical apps.

## 2. Core Animation Principles

1. **Animate GPU-composited properties only:** Prefer `transform` (`x`, `y`, `scale`, `rotate`), `opacity`, and `clip-path`. Avoid animating `width`, `height`, `top`, `left`, `margin`, or `padding` (use `layout` prop instead when size/position must change).
2. **Use physics-based springs for UI interactions:** Springs feel responsive and interruptible.
   - **Snappy UI / buttons / toggles:** `{ type: "spring", stiffness: 500, damping: 30 }`
   - **Modals / cards / panels:** `{ type: "spring", stiffness: 350, damping: 28, mass: 0.9 }`
   - **Gentle / editorial / hero:** `{ type: "spring", stiffness: 200, damping: 26 }`
   - **Subtle micro-fades / color:** `{ duration: 0.2, ease: [0.22, 1, 0.36, 1] }`
3. **Respect reduced motion:** Wrap the app root in `<MotionConfig reducedMotion="user">` so users with OS-level reduced motion get instant/opacity-only transitions automatically.

## 3. Essential Patterns

### Enter & Exit (`AnimatePresence`)
Every direct child of `AnimatePresence` MUST have a unique, stable `key` prop.
```tsx
<AnimatePresence mode="wait">
  {isOpen && (
    <motion.div
      key="modal"
      initial={{ opacity: 0, scale: 0.96, y: 8 }}
      animate={{ opacity: 1, scale: 1, y: 0 }}
      exit={{ opacity: 0, scale: 0.96, y: 8 }}
      transition={{ type: "spring", stiffness: 400, damping: 30 }}
    >
      {children}
    </motion.div>
  )}
</AnimatePresence>
```
- Use `mode="popLayout"` for smooth list item removal without layout jumps.

### Shared-Element & Layout Animations (`layout` / `layoutId`)
- Add `layout` to animate position/size changes smoothly via FLIP transforms.
- Use `layout="position"` on text containers to avoid text distortion/stretching.
- Use `layoutId="active-tab"` for sliding tab indicators, pill selectors, and card-to-modal morphs.
- Wrap sibling layout-animated groups in `<LayoutGroup>` when state changes in one component affect another.

### Gestures (`whileHover`, `whileTap`, `drag`)
```tsx
<motion.button
  whileHover={{ scale: 1.02 }}
  whileTap={{ scale: 0.97 }}
  transition={{ type: "spring", stiffness: 500, damping: 25 }}
>
  Action
</motion.button>
```
- For draggable elements, always constrain with `dragConstraints` and consider `dragElastic={0.2}`.

### Staggered Lists (`variants`)
```tsx
const listVariants = {
  hidden: { opacity: 0 },
  visible: {
    opacity: 1,
    transition: { staggerChildren: 0.05, delayChildren: 0.05 },
  },
};

const itemVariants = {
  hidden: { opacity: 0, y: 12 },
  visible: { opacity: 1, y: 0, transition: { type: "spring", stiffness: 380, damping: 28 } },
};
```

### Scroll-Linked Animations (`useScroll` + `useTransform`)
```tsx
const ref = useRef<HTMLDivElement>(null);
const { scrollYProgress } = useScroll({
  target: ref,
  offset: ["start end", "end start"],
});
const y = useTransform(scrollYProgress, [0, 1], [40, -40]);
const opacity = useTransform(scrollYProgress, [0, 0.2, 0.8, 1], [0, 1, 1, 0]);
```
- Prefer `MotionValue` (`useMotionValue`, `useTransform`, `useSpring`) over React `useState` for continuous 60fps updates (scroll, mouse tracking, drag) so React does not re-render on every frame.

### Scroll Reveal (`whileInView`)
```tsx
<motion.section
  initial={{ opacity: 0, y: 24 }}
  whileInView={{ opacity: 1, y: 0 }}
  viewport={{ once: true, amount: 0.2 }}
  transition={{ duration: 0.5, ease: [0.22, 1, 0.36, 1] }}
/>
```

## 4. Common Pitfalls & Fixes

- **Exit animation not playing:** Ensure `AnimatePresence` is mounted *outside* the conditional (`{show && <motion.div />}`), not inside it.
- **Stretched text or borders during `layout`:** Add `layout="position"` on text nodes and set `style={{ borderRadius: 12 }}` inline (instead of only via CSS class) so Motion can scale-correct border radii.
- **Janky scroll or pointer tracking:** Never call `setState` inside `onUpdate` or `scroll` listeners; bind `MotionValue` directly to `style={{ x, y, opacity }}`.
- **SSR / Next.js hydration mismatch:** Mark interactive Motion components with `"use client"`.
