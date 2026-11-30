# Design tokens

Design tokens for a website selling cohort-based online courses. They are independent of any web technology. They support light and dark modes. The accessibility target is WCAG 2.2 AA.

## Color

Components use the same token names in both modes. Only the values change.

### Modes

- Follow the visitor's system setting (`prefers-color-scheme`) by default.
- If the site adds a theme switch, the visitor's choice overrides the system setting.

### Brand and status

| Token           | Light     | Dark      | Use                                        |
| --------------- | --------- | --------- | ------------------------------------------ |
| `color.primary` | `#163261` | `#8FB0E8` | Main buttons, links, headings              |
| `color.accent`  | `#D4600A` | `#D4600A` | Decoration, highlights, accent backgrounds |
| `color.success` | `#1A6B4A` | `#5CC49A` | Confirmations, completed states            |
| `color.warning` | `#B05E0B` | `#E8A04C` | Cautions, such as a closing deadline       |
| `color.error`   | `#C0253A` | `#F2858F` | Errors, destructive actions                |
| `color.info`    | `#163261` | `#8FB0E8` | Neutral information (same as primary)      |

### Text variants

Brand colors stay as defined above. Use these variants for text where the base color does not have enough contrast.

| Token                     | Light     | Dark      | Use                                       |
| ------------------------- | --------- | --------- | ----------------------------------------- |
| `color.accent-text`       | `#B45209` | `#DE640A` | Accent-colored text on page and surface   |
| `color.accent-on-primary` | `#F47A1F` | `#6B3105` | Accent-colored text on primary            |
| `color.warning-text`      | `#A95A0B` | `#E8A04C` | Warning text on page and surface          |

### Neutrals and interaction

| Token                 | Light     | Dark      | Use                                      |
| --------------------- | --------- | --------- | ---------------------------------------- |
| `color.background`    | `#FFFFFF` | `#0E131F` | Page background                          |
| `color.surface`       | `#F5F6F9` | `#171E2E` | Cards, alternate sections                |
| `color.text`          | `#1A1F2B` | `#E8EAF2` | Body text                                |
| `color.text-muted`    | `#555D6E` | `#A9B0C2` | Secondary text                           |
| `color.text-inverse`  | `#FFFFFF` | `#0E131F` | Text on primary and status colors        |
| `color.text-on-accent`| `#0E131F` | `#0E131F` | Text on accent                           |
| `color.border`        | `#D8DBE6` | `#2E3750` | Decorative dividers and card borders     |
| `color.border-strong` | `#6B7385` | `#7A849A` | Form field borders                       |
| `color.primary-hover` | `#0F2447` | `#B0C8F0` | Hover and pressed primary buttons        |
| `color.focus`         | `#163261` | `#8FB0E8` | Focus ring on page and surface           |
| `color.focus-inverse` | `#FFFFFF` | `#0E131F` | Focus ring on primary backgrounds        |

### Contrast rules

Normal text needs a contrast ratio of at least 4.5:1. Use only these combinations for colored or muted text. All of them pass.

#### On page and surface

| Text token           | Light background | Light surface | Dark background | Dark surface |
| -------------------- | ---------------- | ------------- | --------------- | ------------ |
| `color.text`         | 16.47:1 | 15.24:1 | 15.45:1 | 13.86:1 |
| `color.text-muted`   | 6.61:1 | 6.12:1 | 8.55:1 | 7.67:1 |
| `color.primary`      | 12.63:1 | 11.69:1 | 8.43:1 | 7.56:1 |
| `color.info`         | 12.63:1 | 11.69:1 | 8.43:1 | 7.56:1 |
| `color.success`      | 6.47:1 | 5.99:1 | 8.68:1 | 7.78:1 |
| `color.error`        | 5.89:1 | 5.45:1 | 7.54:1 | 6.76:1 |
| `color.warning-text` | 5.06:1 | 4.68:1 | 8.45:1 | 7.58:1 |
| `color.accent-text`  | 5.06:1 | 4.68:1 | 5.24:1 | 4.70:1 |

#### On colored backgrounds

| Text token                | Background            | Light | Dark |
| ------------------------- | --------------------- | ----- | ---- |
| `color.text-inverse`      | `color.primary`       | 12.63:1 | 8.43:1 |
| `color.text-inverse`      | `color.primary-hover` | 15.40:1 | 10.93:1 |
| `color.text-inverse`      | `color.success`       | 6.47:1 | 8.68:1 |
| `color.text-inverse`      | `color.warning`       | 4.72:1 | 8.45:1 |
| `color.text-inverse`      | `color.error`         | 5.89:1 | 7.54:1 |
| `color.text-inverse`      | `color.info`          | 12.63:1 | 8.43:1 |
| `color.text-on-accent`    | `color.accent`        | 4.84:1 | 4.84:1 |
| `color.accent-on-primary` | `color.primary`       | 4.60:1 | 4.62:1 |

#### Usage

- Use `color.accent` and `color.warning` for backgrounds, graphics and borders. For text in these colors, use their text variants.
- On accent backgrounds, always use `color.text-on-accent`, including on buttons.
- Accent as a graphic or control border meets the 3:1 minimum on page and surface in both modes. On primary, use `color.accent-on-primary` instead.
- Accent is close to warning in hue. Do not use accent to signal a status.
- Never show a status by color alone. Add a text label or an icon with a text alternative. This also keeps info distinct from primary.

## Typography

### Families

| Token            | Value                      | Use                             |
| ---------------- | -------------------------- | ------------------------------- |
| `font.primary`   | `"Clear Sans", sans-serif` | Body text, buttons, forms       |
| `font.secondary` | `"Syne", sans-serif`       | Display text and headings       |

### Weights

| Token                 | Value | Use                     |
| --------------------- | ----- | ----------------------- |
| `font.weight.regular` | 400   | Body text               |
| `font.weight.medium`  | 500   | Labels                  |
| `font.weight.bold`    | 700   | Headings, buttons       |

Check that the font files you load include these weights. If Clear Sans has no 500 file, load another source or use 400 for labels.

### Type styles

Sizes assume `1rem = 16px`. Where two sizes are given, the first applies below `breakpoint.md`.

| Token          | Size                | Line height | Family    | Weight |
| -------------- | ------------------- | ----------- | --------- | ------ |
| `type.display` | `2.25rem` / `3.5rem` | 1.1        | Secondary | 700    |
| `type.h1`      | `2rem` / `2.5rem`   | 1.2         | Secondary | 700    |
| `type.h2`      | `1.5rem` / `2rem`   | 1.25        | Secondary | 700    |
| `type.h3`      | `1.25rem` / `1.5rem` | 1.3        | Secondary | 700    |
| `type.body-lg` | `1.125rem`          | 1.6         | Primary   | 400    |
| `type.body`    | `1rem`              | 1.6         | Primary   | 400    |
| `type.small`   | `0.875rem`          | 1.5         | Primary   | 400    |
| `type.label`   | `0.875rem`          | 1.4         | Primary   | 500    |
| `type.button`  | `1rem`              | 1.25        | Primary   | 700    |

## Spacing

| Token      | Value     |
| ---------- | --------- |
| `space.1`  | `0.25rem` |
| `space.2`  | `0.5rem`  |
| `space.3`  | `0.75rem` |
| `space.4`  | `1rem`    |
| `space.6`  | `1.5rem`  |
| `space.8`  | `2rem`    |
| `space.12` | `3rem`    |
| `space.16` | `4rem`    |
| `space.24` | `6rem`    |

## Layout

| Token              | Value    | Use                          |
| ------------------ | -------- | ---------------------------- |
| `size.content-max` | `72rem`  | Page container               |
| `size.text-max`    | `65ch`   | Long text                    |
| `size.control-min` | `2.75rem` | Minimum button and field height |
| `breakpoint.sm`    | `40rem`  | Large phones                 |
| `breakpoint.md`    | `48rem`  | Tablets                      |
| `breakpoint.lg`    | `64rem`  | Desktops                     |

## Shape and depth

| Token                 | Value                                 | Use                     |
| --------------------- | ------------------------------------- | ----------------------- |
| `radius.sm`           | `0.25rem`                             | Tags, small elements    |
| `radius.md`           | `0.5rem`                              | Buttons, form fields    |
| `radius.lg`           | `0.75rem`                             | Cards                   |
| `radius.full`         | `9999px`                              | Pills                   |
| `border.width`        | `1px`                                 | Borders and dividers    |
| `focus.width`         | `2px`                                 | Focus ring thickness    |
| `focus.offset`        | `2px`                                 | Gap around focus ring   |

### Shadows

| Token       | Light                            | Dark                          | Use            |
| ----------- | -------------------------------- | ----------------------------- | -------------- |
| `shadow.sm` | `0 1px 2px rgb(22 50 97 / 0.08)` | `0 1px 2px rgb(0 0 0 / 0.4)`  | Cards          |
| `shadow.md` | `0 8px 24px rgb(22 50 97 / 0.12)` | `0 8px 24px rgb(0 0 0 / 0.5)` | Menus, dialogs |

Shadows are hard to see on dark backgrounds. In dark mode, also use `color.surface` and `color.border` to separate layers.

## Motion

| Token               | Value      | Use                  |
| ------------------- | ---------- | -------------------- |
| `motion.fast`       | `150ms`    | Hover and focus      |
| `motion.base`       | `250ms`    | Menus and dialogs    |
| `motion.easing`     | `ease-out` | All transitions      |

Turn off non-essential motion when the visitor prefers reduced motion.
