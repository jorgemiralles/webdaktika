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
| `color.primary` | `#2448C8` | `#93AEFF` | Main buttons, links, headings              |
| `color.accent`  | `#E0560C` | `#FF6B2C` | Calls to action, decoration, highlights    |
| `color.success` | `#17694A` | `#5CC49A` | Confirmations, completed states            |
| `color.warning` | `#B05E0B` | `#E8A04C` | Cautions, such as a closing deadline       |
| `color.error`   | `#BE1F37` | `#F2858F` | Errors, destructive actions                |
| `color.info`    | `#2448C8` | `#93AEFF` | Neutral information (same as primary)      |

### Text variants

Brand colors stay as defined above. Use these variants for text where the base color does not have enough contrast.

| Token                     | Light     | Dark      | Use                                       |
| ------------------------- | --------- | --------- | ----------------------------------------- |
| `color.accent-text`       | `#B04A06` | `#FF8A4C` | Accent-colored text on page and surface   |
| `color.accent-on-primary` | `#FFCDB0` | `#6B2A05` | Accent-colored text on primary            |
| `color.warning-text`      | `#A3550A` | `#E8A04C` | Warning text on page and surface          |

### Neutrals and interaction

| Token                 | Light     | Dark      | Use                                      |
| --------------------- | --------- | --------- | ---------------------------------------- |
| `color.background`    | `#F7F8FB` | `#0A0E1A` | Page background                          |
| `color.surface`       | `#FFFFFF` | `#131A2B` | Cards, raised panels                     |
| `color.text`          | `#111522` | `#EDEFF6` | Body text                                |
| `color.text-muted`    | `#525A6E` | `#A6AEC2` | Secondary text                           |
| `color.text-inverse`  | `#FFFFFF` | `#0A0E1A` | Text on primary and status colors        |
| `color.text-on-accent`| `#0A0E1A` | `#0A0E1A` | Text on accent                           |
| `color.border`        | `#E1E4EE` | `#242C42` | Decorative dividers and card borders     |
| `color.border-strong` | `#6B7385` | `#7A849A` | Form field and control borders           |
| `color.primary-hover` | `#1A369E` | `#BCCBFF` | Hover and pressed primary buttons        |
| `color.focus`         | `#2448C8` | `#93AEFF` | Focus ring on page and surface           |
| `color.focus-inverse` | `#FFFFFF` | `#0A0E1A` | Focus ring on primary backgrounds        |

### Hero band

The hero is a dark band in both modes. Inside it, use only these tokens and `color.accent` with `color.text-on-accent`.

| Token                | Value     | Use                                  |
| -------------------- | --------- | ------------------------------------ |
| `color.hero`         | `#0A0E1A` | Hero background                      |
| `color.hero-surface` | `#151B2B` | Panels inside the hero               |
| `color.hero-border`  | `#2C3550` | Panel borders and dividers in hero   |
| `color.hero-text`    | `#EDEFF6` | Text in the hero                     |
| `color.hero-muted`   | `#A6AEC2` | Secondary text in the hero           |
| `color.hero-accent`  | `#FF8A4C` | Accent-colored text in the hero      |
| `color.hero-focus`   | `#93AEFF` | Focus ring and links in the hero     |

Decorative glows in the hero use `color.primary` and `color.accent` at low opacity. Never put text on a glow without checking it against `color.hero`.

### Contrast rules

Normal text needs a contrast ratio of at least 4.5:1. Use only these combinations for colored or muted text. All of them pass.

#### On page and surface

| Text token           | Light background | Light surface | Dark background | Dark surface |
| -------------------- | ---------------- | ------------- | --------------- | ------------ |
| `color.text`         | 17.13:1 | 18.19:1 | 16.76:1 | 15.10:1 |
| `color.text-muted`   | 6.49:1 | 6.89:1 | 8.67:1 | 7.81:1 |
| `color.primary`      | 6.97:1 | 7.40:1 | 8.93:1 | 8.05:1 |
| `color.info`         | 6.97:1 | 7.40:1 | 8.93:1 | 8.05:1 |
| `color.success`      | 6.27:1 | 6.65:1 | 9.00:1 | 8.11:1 |
| `color.error`        | 5.75:1 | 6.10:1 | 7.82:1 | 7.05:1 |
| `color.warning-text` | 5.12:1 | 5.44:1 | 8.77:1 | 7.90:1 |
| `color.accent-text`  | 5.17:1 | 5.49:1 | 8.24:1 | 7.43:1 |

#### On colored backgrounds

| Text token                | Background            | Light | Dark |
| ------------------------- | --------------------- | ----- | ---- |
| `color.text-inverse`      | `color.primary`       | 7.40:1 | 8.93:1 |
| `color.text-inverse`      | `color.primary-hover` | 10.17:1 | 12.03:1 |
| `color.text-inverse`      | `color.success`       | 6.65:1 | 9.00:1 |
| `color.text-inverse`      | `color.warning`       | 4.72:1 | 8.77:1 |
| `color.text-inverse`      | `color.error`         | 6.10:1 | 7.82:1 |
| `color.text-inverse`      | `color.info`          | 7.40:1 | 8.93:1 |
| `color.text-on-accent`    | `color.accent`        | 5.05:1 | 6.78:1 |
| `color.accent-on-primary` | `color.primary`       | 5.15:1 | 4.97:1 |

#### In the hero band

| Text token          | `color.hero` | `color.hero-surface` |
| ------------------- | ------------ | -------------------- |
| `color.hero-text`   | 16.76:1 | 14.94:1 |
| `color.hero-muted`  | 8.67:1 | 7.73:1 |
| `color.hero-accent` | 8.24:1 | 7.35:1 |
| `color.hero-focus`  | 8.93:1 | 7.96:1 |

#### Usage

- Use `color.accent` and `color.warning` for backgrounds, graphics and borders. For text in these colors, use their text variants.
- On accent backgrounds, always use `color.text-on-accent`, including on buttons.
- Accent as a graphic or control border meets the 3:1 minimum on page, surface and hero in both modes (light 3.59:1 or more, dark 6.11:1 or more). On primary, use `color.accent-on-primary` instead.
- Accent is close to warning in hue. Do not use accent to signal a status.
- Never show a status by color alone. Add a text label or an icon with a text alternative. This also keeps info distinct from primary.
- Do not put text in a gradient fill. Its contrast cannot be checked.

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
| `type.display` | `2.75rem` / `4.5rem` | 1.05       | Secondary | 700    |
| `type.h1`      | `2.25rem` / `3rem`  | 1.1         | Secondary | 700    |
| `type.h2`      | `1.75rem` / `2.5rem` | 1.15       | Secondary | 700    |
| `type.h3`      | `1.25rem` / `1.375rem` | 1.3      | Secondary | 700    |
| `type.body-lg` | `1.125rem`          | 1.6         | Primary   | 400    |
| `type.body`    | `1rem`              | 1.6         | Primary   | 400    |
| `type.small`   | `0.875rem`          | 1.5         | Primary   | 400    |
| `type.label`   | `0.875rem`          | 1.4         | Primary   | 500    |
| `type.button`  | `1rem`              | 1.25        | Primary   | 700    |

Display text, `type.h1` and `type.h2` use `letter.tight` (`-0.02em`). Use sentence case for headings, not all caps.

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
| `radius.md`           | `0.5rem`                              | Form fields             |
| `radius.lg`           | `0.75rem`                             | Small cards, badges     |
| `radius.xl`           | `1.25rem`                             | Cards                   |
| `radius.2xl`          | `1.75rem`                             | Feature cards, photos   |
| `radius.full`         | `9999px`                              | Buttons, pills          |
| `border.width`        | `1px`                                 | Borders and dividers    |
| `focus.width`         | `2px`                                 | Focus ring thickness    |
| `focus.offset`        | `2px`                                 | Gap around focus ring   |

### Shadows

| Token       | Light                            | Dark                          | Use            |
| ----------- | -------------------------------- | ----------------------------- | -------------- |
| `shadow.sm` | `0 1px 2px rgb(36 72 200 / 0.08)` | `0 1px 2px rgb(0 0 0 / 0.4)`  | Cards          |
| `shadow.md` | `0 8px 24px rgb(36 72 200 / 0.12)` | `0 8px 24px rgb(0 0 0 / 0.5)` | Menus, dialogs |
| `shadow.lg` | `0 16px 40px rgb(36 72 200 / 0.16)` | `0 16px 40px rgb(0 0 0 / 0.6)` | Card hover   |

Shadows are hard to see on dark backgrounds. In dark mode, also use `color.surface` and `color.border` to separate layers.

## Motion

| Token               | Value      | Use                  |
| ------------------- | ---------- | -------------------- |
| `motion.fast`       | `150ms`    | Hover and focus      |
| `motion.base`       | `250ms`    | Menus, dialogs, card hover |
| `motion.slow`       | `600ms`    | Scroll reveal        |
| `motion.easing`     | `ease-out` | All transitions      |

Turn off non-essential motion when the visitor prefers reduced motion. This includes card hover lifts and scroll reveals.
