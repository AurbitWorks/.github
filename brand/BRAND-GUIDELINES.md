<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo/aurbitworks-logo-reverse.svg">
    <img alt="AurbitWorks" src="assets/logo/aurbitworks-logo-color.svg" width="320">
  </picture>
</p>

# AurbitWorks Brand Guidelines

**Version 1.0** · Approved 2026-11-30 · Start here.

This document is the entry point to the AurbitWorks brand. It summarizes the essentials and links to the detailed documents.

| Document | Covers |
|---|---|
| [BRAND-STRATEGY.md](BRAND-STRATEGY.md) | Positioning, mission, vision, values, personality, messaging, voice |
| [VISUAL-IDENTITY.md](VISUAL-IDENTITY.md) | The Joint concept, construction, pattern, iconography, diagrams, imagery, product identities |
| [LOGO-USAGE.md](LOGO-USAGE.md) | Variants, clear space, minimum sizes, pixel masters, don'ts, GitHub and favicons |
| [COLOR-PALETTE.md](COLOR-PALETTE.md) | Tokens, vermilion rules, light and dark themes, contrast |
| [TYPOGRAPHY.md](TYPOGRAPHY.md) | Archivo and IBM Plex Mono, type scale, web implementation |
| [ASSET-INDEX.md](ASSET-INDEX.md) | Every file, what it is for, how to rebuild |

---

## The brand on one page

| | |
|---|---|
| **Name** | `AurbitWorks`: exact capitalization, one word |
| **Descriptor** | Independent product engineering organization |
| **Tagline** | Software built to be kept. |
| **Philosophy** | Fewer products. Built deeper. |
| **Identity** | *The Long Build*: a few substantial products, improved for years |
| **Product voice** | *Hard Problems in Ordinary Work*: open with the concrete problem |
| **Trust** | *Engineering on the Record*: honest status, visible decisions |
| **Symbol** | The Joint: two identical blocks fitted along a stepped seam |
| **Colours** | Ink `#17181A` · Paper `#F4F1EA` · Vermilion `#D4502A` · Charcoal `#121314` |
| **Typefaces** | Archivo (600, width 108 for display) · IBM Plex Mono for code |

## Ten rules

1. **Spell it `AurbitWorks`.** Always.
2. **Use the supplied artwork.** Never retype the logo or redraw the symbol.
3. **Ink carries the brand. Vermilion accents it,** usually just once per composition.
4. **Never set text in Vermilion `#D4502A`.** Use Vermilion Deep (light) or Vermilion Bright (dark) for accent text.
5. **Respect clear space:** ⅓ of the mark's height on every side. Never go below 16 px for the symbol or 140 px for the logo.
6. **Use the right master:** the 16 px master at 16–20 px, the 32 px master at 28–40 px, and the primary master at every other size.
7. **Keep it flat:** no gradients, shadows, glows, bevels, rounding or 3D.
8. **Say what exists.** *Released*, *in development* and *exploring* are not interchangeable.
9. **Describe ourselves, not others.** The brand is never defensive or comparative about other companies.
10. **No invented meaning.** Do not publish an origin story for the name unless the founder provides one.

## By touchpoint

| Touchpoint | Essentials |
|---|---|
| **GitHub** | Avatar: `github-avatar-dark.png`. README: theme-aware banner via `<picture>`, status table, no badge walls, no statistics. Repositories: social preview image, plain description, status stated in the README. |
| **Documentation** | Body text in Archivo (or the platform's font where that cannot be changed). Code in Plex Mono. Diagrams per [VISUAL-IDENTITY.md](VISUAL-IDENTITY.md#diagrams-and-technical-illustration). Status labels on every feature that is not released. |
| **Websites** | Tokens from `aurbitworks-tokens.css`. Paper or Charcoal grounds. Logo top-left. Favicon set. Pattern only as low-contrast texture. |
| **Product interfaces** | Brand appears in the logo, typography and accent colour. Vermilion is not an error colour: use a functional red for errors. WCAG AA contrast is the minimum. |
| **Presentations** | Charcoal or Paper slides. Display text in Archivo 600 at width 108. One idea per slide. Logo top-left or on the closing slide. Real screenshots only. |
| **Future product identities** | Endorsed by AurbitWorks. Joinery-family marks are optional and need approval. Never reuse or alter the AurbitWorks symbol. |

## Writing checklist

Before publishing anything with the AurbitWorks name on it:

- [ ] Is every capability described in the correct tense and status?
- [ ] Have we avoided unsupported superlatives and hype words? (See [BRAND-STRATEGY.md §9](BRAND-STRATEGY.md#9-voice-and-tone).)
- [ ] Have we avoided statements about other companies?
- [ ] Are there no invented statistics, customers, logos or achievements?
- [ ] Is it specific: does it name the actual problem?

## Accessibility

- Text meets **WCAG 2.x AA** (4.5 : 1, or 3 : 1 for large text). Graphics meet 3 : 1. See the [contrast matrix](assets/tokens/contrast-matrix.md).
- Never convey status or meaning by colour alone.
- Every logo image has alt text (`AurbitWorks`). Decorative pattern images use `alt=""`.
- Banners and diagrams on GitHub come in light and dark versions.

## Governance

- **Owner:** the AurbitWorks founder. Changes to the logo, colours, typography or messaging need the founder's approval.
- **Process:** propose the change in an issue in [`AurbitWorks/.github`](https://github.com/AurbitWorks/.github/issues), update `source/`, rebuild the assets, update the affected documents and the decision log in [BRAND-STRATEGY.md](BRAND-STRATEGY.md#11-decision-log).
- **Versioning:** these guidelines use version numbers. A change to any core element (symbol, palette, typefaces) is a new major version.
