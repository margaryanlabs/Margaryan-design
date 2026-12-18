# Cinematic Engine — scene recipes
Original implementation guidance; no new runtime dependencies.

## Hero
Use a real subject image or product view, focal-point crop, readable headline and visible primary action. Reserve image dimensions. Animate only opacity and transform; show content immediately when reduced motion is enabled.

## Scroll storytelling
Assign one message per section. Use normal document flow and IntersectionObserver or existing animation primitives. Avoid scroll hijacking and long pinned sections. Provide a static fallback.

## Architectural parallax
Move a decorative image layer within its clipped container by a small bounded distance. Disable on reduced motion and low-capability devices. Never move text or controls independently of their hit areas.

## Masked reveal
Use overflow-hidden wrappers and transform reveals; preserve readable content if scripts fail. Do not hide critical content pending animation.

## Product showcase
Show actual interface states, not invented dashboards. Keep screenshots legible; use static device frames or existing CSS perspective. Interactive demos need keyboard and touch controls.

## Mobile and fold
Use responsive crops and dynamic viewport units with fallback. Avoid fixed-height scenes, horizontal overflow and nested scroll traps. Recompute layout on resize. Preserve CTA visibility.

## Acceptance
Compare matched baseline screenshots, reduced-motion mode, keyboard navigation and critical actions. Record performance and console errors. No release without evidence.
