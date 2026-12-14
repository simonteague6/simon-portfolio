---
name: Simon Teague
description: A programmer’s study and an illustrated register of projects.
colors:
  charcoal: "#212121"
  paper: "#f6edd9"
  ink: "#dbd5c7"
  muted: "#bdb5a4"
  wheat: "#e0c698"
  line: "rgb(224 198 152 / 23%)"
  olive: "#757f4b"
  olive-hover: "#69743e"
  sage: "#c3ce8f"
  cream: "#fffdf3"
typography:
  wordmark:
    fontFamily: "Source Serif 4, Georgia, serif"
    fontSize: "clamp(1.75rem, 2.5vw, 2rem)"
    fontWeight: 525
    lineHeight: 1.08
    letterSpacing: "-0.035em"
  display:
    fontFamily: "Source Serif 4, Georgia, serif"
    fontSize: "min(7vw, 5.625rem)"
    fontWeight: 475
    lineHeight: 1.08
    letterSpacing: "-0.035em"
  section:
    fontFamily: "Source Serif 4, Georgia, serif"
    fontSize: "clamp(2.25rem, 3.5vw, 3rem)"
    fontWeight: 475
    lineHeight: 1.08
    letterSpacing: "-0.035em"
  project:
    fontFamily: "Source Serif 4, Georgia, serif"
    fontSize: "clamp(1.375rem, 2.2vw, 1.75rem)"
    fontWeight: 480
    lineHeight: 1.16
    letterSpacing: "-0.025em"
  body:
    fontFamily: "Source Sans 3, sans-serif"
    fontSize: "1.125rem"
    fontWeight: 400
    lineHeight: 1.52
  email:
    fontFamily: "Source Serif 4, Georgia, serif"
    fontSize: "clamp(1.75rem, 3vw, 2.25rem)"
    fontWeight: 475
    lineHeight: 1.08
    letterSpacing: "-0.025em"
rounded:
  primary: "0.4rem"
spacing:
  section: "clamp(4rem, 7vw, 6rem)"
  mark: "clamp(4.5rem, 7vw, 5.75rem)"
  gap: "clamp(1rem, 2.3vw, 2rem)"
components:
  navigation:
    textColor: "{colors.paper}"
  primary:
    backgroundColor: "{colors.olive}"
    textColor: "{colors.cream}"
    rounded: "{rounded.primary}"
    padding: "0.65rem 1.35rem"
  primary-hover:
    backgroundColor: "{colors.olive-hover}"
  download:
    textColor: "{colors.paper}"
  section-heading:
    typography: "{typography.section}"
    textColor: "{colors.paper}"
  project-name:
    typography: "{typography.project}"
    textColor: "{colors.paper}"
  project-name-hover:
    textColor: "{colors.wheat}"
  email:
    typography: "{typography.email}"
    textColor: "{colors.sage}"
---

# Design System: Simon Teague

## Overview

**Creative North Star: "A programmer’s study rendered as a botanical plate"**

A modern laptop sits beside an olive plant. Fine hatching carries from the study into the small drawings beside each project.

The page reads like a register. Serif names and thin rules guide the eye down the work, while each entry opens where it sits.

**Key Characteristics:**

- Ivory type on grainy charcoal
- Hand-drawn objects at two scales
- Ruled rows with a single raised action

## Colors

Edit the shared palette in `src/styles/site.css` under `:root`. Paper marks headings and links, ink carries prose, and muted text holds summaries and notes. Wheat marks focus and the Skills heading; its translucent form (`--line`) divides rows.

**The Two Greens Rule.** Olive fills the project action. Sage carries text links on charcoal, including the email address, project sources and résumé section download.

## Typography

Both variable fonts live in `public/fonts/`. Source Serif 4 sets names, headings and email. Source Sans 3 sets the introduction, prose and controls. Navigation is lighter (475) than links (550) and the primary action (600).

## Layout

Center the page at `min(88%, 70rem)`. The intro splits evenly between text and art. At 62rem the actions tighten; at 46rem the name switches to `min(14vw, 5rem)` and the study centers below the text at up to 25rem. At 30rem the section links move below the wordmark and social icons. At 23rem the actions tighten again.

## Elevation & Depth

`/grain.svg` overlays warm radial washes behind the study and footer. Only the primary action casts a shadow. Its inset highlight brightens on hover as the arrow drops 2px. Reduced motion disables transitions and smooth scrolling.

## Shapes

The primary action has soft corners. Sections stay open, with a 1px wheat rule at 35% opacity extending from each heading. Keyboard focus uses a 2px wheat outline offset by 5px.

## Components

- **Header and actions** (`src/pages/index.astro`): The ivory Simon wordmark links to the top. It faces three section links and the GitHub, LinkedIn and X icons. The header sits open above the study and gains a grainy charcoal background and fine wheat rule when it sticks. On hover or focus the wordmark warms to wheat and section links underline. The résumé download sits beside the filled project action.
- **Study** (`public/study.webp`): A modern laptop and olive plant share the desk. Engraved hatching, print grain and softened ink edges give the drawing depth. Keep the transparent edges and intrinsic 1540 × 1134 dimensions. See [art notes](art/study.md).
- **Projects** (`src/components/Projects.astro`): Native disclosures pair a 92 × 76 SVG from `public/marks/` with a name, summary and plus that turns into a minus. The first entry opens by default. Hover or focus warms the name; focus outlines the toggle. At 52rem the summary drops below the name. At 36rem the description loses its indent.
- **Résumé** (`src/components/Resume.astro`): A sage PDF link ends the heading rule. One short paragraph covers education and advising. The skills definition list stacks at 48rem.
- **Contact** (`src/pages/index.astro`): The page ends with the email and a row of GitHub, LinkedIn and X links. On narrow screens the row wraps below the email.

## Do's and Don'ts

### Do:

- **Do** match each illustration key in `src/data/projects.ts` to an SVG filename stem.
- **Do** keep project descriptions within 70ch and résumé details within 54ch.

### Don't:

- **Don't** crop the study or frame it in a panel.
- **Don't** give project rows the primary action’s shadow.
