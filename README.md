# Agentic OS public storefront (promise pages)

Standalone offline pages for the public shelf of spaces. Open `index.html` in a browser, or host the whole folder as a static site.

| File | What it is |
| --- | --- |
| `index.html` | Front hub: Agentic OS, the shelf of spaces, how a space works, early-access form |
| `salesmate.html` | SalesMate — available for pilots and early access (the control) |
| `marketing-branding.html` | Marketing & Branding space — not built yet |
| `artist-studio.html` | Artist Studio space — not built yet |
| `customer-support.html` | Customer Support desk — not built yet |
| `shared.css` | SalesMate design-system tokens, embedded Urbanist and Vazirmatn fonts, storefront layout |
| `shared.js` | Events, form, theme, language, space preview, and the early-access form. Sign-ups post to the `SIGNUP_ENDPOINT` constant at the top of this file (and also keep a browser-local copy). |
| `mockups/salesmate.html` | Interactive SalesMate space (the original interface reference). |
| `mockups/marketing-branding.html` | Interactive Marketing & Branding space mockup. Invented sample records. Not built yet. |
| `mockups/artist-studio.html` | Interactive Artist Studio space mockup. Invented sample records. Not built yet. |
| `mockups/customer-support.html` | Interactive Customer Support desk mockup. Invented sample records. Not built yet. |

Each promise page embeds its mockup in a “Try the space” section (`?canvas=transparent`) and links to the same file for a full-screen view.

## Sign-up capture

Forms post to `SIGNUP_ENDPOINT` when it is set, and always store a copy in this browser (`localStorage` keys `demoDoor.public.signups.v1` and `demoDoor.public.events.v1`). Event types: `page_view`, `plan_click`, `cta_click`, `sign_up`. Trial ids match the Demo Door back-office console: `sm`, `mb`, `as`, `cs`. UTM parameters and the referrer are stored for later genuine-count filtering. A hidden honeypot field (`website`) is ignored on submit. No payment is taken. Do not submit a test sign-up against the live endpoint unless you mean it to reach the inbox.

Intended host: GitHub Pages from the public repository `Vahiddaem/agentic-os-spaces` (this folder as the site root, excluding `previews/` and `test/`).

## Themes and language

Emerald glass · blue is the default; Paper is in the header. English / فارسی flips layout to RTL. Preferences stay in this browser.

## Colour

SalesMate keeps the original blue and mint. Marketing & Branding, Artist Studio, and the Customer Support desk each have their own Emerald and Paper palettes (tokens only — the layout is unchanged). The hub is a neutral slate; each shelf card carries that space's accent.
