# Engineering roadmap — execution gates

Upstream-first. Product master plans and approved brand identity always take precedence. No product writes from this library.

| Module | Deliverable | Acceptance |
|---|---|---|
| ART DIRECTION | Reviewed upstream skills and product-specific editorial guidance | Blind paired review of same-content variants; no brand drift |
| CINEMA | Reusable scene recipes and working scroll/hero examples | Keyboard, reduced motion, mobile fallback and no content loss |
| MOTION | CSS/WAAPI first; optional pinned GSAP/Motion adapters | Functional transitions, cancellation, cleanup, no unnecessary dependencies |
| IMMERSION | Progressive enhancement for 3D/parallax | Static fallback, performance budget, no scroll trapping |
| SHOWCASE | Realistic device and product demonstration components | Real product assets and accurate states; no invented functionality |
| UX INTELLIGENCE | Full reviewed upstream UI/UX search engine and datasets | Offline queries, deterministic output, source and license inventory |
| TERMINAL | Dense accessible data UI patterns | Keyboard navigation, readable charts, no motion on live values |
| EDITORIAL | Typography, grids, whitespace, media compositions | Responsive typography, no overflow, approved tokens |
| LIVING UI | Stateful interaction patterns | Loading/error/empty/success states and accessible controls |
| ADAPTIVE | Desktop/tablet/mobile/Fold fixtures | Matched screenshots, no horizontal overflow, real hardware limitations noted |
| GUARDIAN | Brand and regression gates, route tests | Existing tests pass, no unauthorized palette/API/route changes |
| INTEGRATION | Read-only router and one-command opt-in setup | Idempotent dry-run, conflict detection, rollback, no global installation |

## Execution order
P0: execute registry and router tests; resolve defects; establish reproducible browser fixture and baseline. P1: review and pin upstream sources including scripts and licenses; run offline smoke tests. P2: build and measure actual reusable components, one module at a time. P3: pilot one bounded product surface on an isolated branch with baseline and candidate evidence. P4: publish versioned release only after gates pass. No claim of production readiness before P3.

Current status: candidate only. No product pilot or runtime/browser certification. Avoid duplicate planning documents; subsequent changes should deliver executable code, reviewed upstream assets, or actual test evidence.
