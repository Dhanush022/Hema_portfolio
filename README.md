# Anchor Hema — portfolio website

A mobile-first, single-page portfolio and booking site for **Hema S**, publicly known as **Anchor Hema** — event host and emcee, Bengaluru.

This is the first draft built from the supplied PDF and 42 source photographs. Only the photos used on the site are kept, in `photos/`. It is a static site: HTML, CSS and vanilla JavaScript, with no framework, backend or build step.

---

## Preview locally

From the project folder:

```bash
python -m http.server 8000
```

Then open **http://localhost:8000**.

You can also double-click `index.html`, though a local server is closer to real hosting.

---

## What is included

- **Hero** with portrait, positioning line, WhatsApp CTA and award card.
- **Credibility strip** — 7+ years, 200+ events, Kannada &amp; English, 2023 award.
- **About Hema** — story, hosting style, quote and quick facts.
- **What she hosts** — six photographic categories, the full 14-event list and a mobile scroll-driven carousel.
- **Gallery** — 29 curated photos, category filters and a keyboard/swipe lightbox.
- **Milestones & press** — Global Pride Award 2023, Chittara Magazine 2023, Avarebele Mela 2024, Colors Kannada and Zee Kannada serials, plus In Bengaluru anchoring.
- **Instagram** — six-image grid linking to `@anchor_hemasrinivas`.
- **Booking** — enquiry form that composes a WhatsApp message, plus direct call/WhatsApp options.
- **Mobile sticky bar** — Call and WhatsApp always within reach.
- **SEO / sharing** — descriptive metadata, Open Graph image, JSON-LD `Person` schema, favicon, web manifest.
- **Accessibility** — skip link, alt text, focus styles, keyboard lightbox, reduced-motion support, 44px+ touch targets.
- **Performance** — responsive AVIF/WebP/JPEG images, hero preload, lazy loading, no JS libraries.

---

## Project structure

```text
hema_porfolio/
├── index.html
├── site.webmanifest
├── robots.txt
├── README.md
├── PHOTO-MAP.md
├── Anchor_Hema_Professional_Profile_Final.pdf
├── photos/                      # 42 source photographs used by the pipeline
│   └── README.md
├── assets/
│   ├── css/styles.css
│   ├── js/main.js
│   └── img/
│       ├── manifest.json        # generated image dimensions/variants
│       ├── og-image.jpg
│       ├── favicon.svg
│       ├── favicon-32.png
│       ├── apple-touch-icon.png
│       ├── icon-192.png
│       ├── icon-512.png
│       └── <responsive web images>.webp / .jpg
└── scripts/
    └── optimize_images.py
```

---

## Content used

| Item | Published value |
|---|---|
| Full name | Hema S |
| Public brand | Anchor Hema |
| Role | Event host & emcee |
| Base | Bengaluru, Karnataka |
| Travel | Across Karnataka |
| Experience | 7 years, 200+ events |
| Languages | Kannada and English (Kannada strongest) |
| Award | **Global Pride Award 2023 — Prominent Emcee of the Year** |
| Notable event | **Avarebele Mela 2024**, Basaweshwarnagar, Bengaluru |
| Press | **Chittara Magazine, 2023** |
| Quote | “I enjoy conversation. I wasn’t built for small talk.” |
| Screen work | Colors Kannada and Zee Kannada serials, plus In Bengaluru TV anchoring (programme names intentionally omitted) |
| Pricing | On enquiry |
| Phone / WhatsApp | +91 90665 19059 |
| Instagram | https://www.instagram.com/anchor_hemasrinivas/ |

No client names, brand names, programme names, testimonials or statistics have been invented. Client and event branding visible in photos is left generic unless Hema confirms exact naming.

---

## Image pipeline

The source photos live in `photos/`. Generated web images live in `assets/img/`.

To rebuild every web image:

```bash
python scripts/optimize_images.py
```

Requirements: Python 3 and Pillow (`pip install pillow`).

What the script does:

- Applies EXIF rotation — many phone photos are stored sideways.
- Removes baked-in black bars with per-image pre-crops before the aspect crop.
- Crops portraits/cards to a consistent aspect ratio around a chosen focal point.
- Exports AVIF + WebP + JPEG at responsive widths.
- Generates the social share image, favicons, SVG mark and app icons.
- Writes `assets/img/manifest.json`.
- Clears old generated variants before rebuilding.

**To replace a photo later:** overwrite the source file in `photos/` with the same filename and rerun the script, or edit the `ITEMS` list in `scripts/optimize_images.py` to point at a new file in `photos/`. Focus points and aspect ratios are set per image in that list. `PHOTO-MAP.md` lists every source → output relationship.

Only the 42 photos referenced in `scripts/optimize_images.py` are kept in `photos/`. Unused originals were removed to keep the repository clean.

The folder contains about 30 MB of generated images because every image has AVIF, WebP and JPEG at multiple widths. A visitor only downloads the sizes their screen needs, so actual page weight is far lower.

---

## Booking form

There is **no backend and no data storage**. On submit, the form builds a prefilled WhatsApp message and opens:

```text
https://wa.me/919066519059?text=...
```

The message includes name, phone, event type, date, city/venue and details.

To change the number, search for both `919066519059` and `+919066519059` in:

- `index.html` (header CTA, hero CTA, contact card, mobile bar, footer)
- `assets/js/main.js` (form destination)

The form fields are in `index.html`; the message template is in the `submit` handler in `assets/js/main.js`.

---

## Deploying

The site is ready for static hosting.

**Netlify:** drag the whole folder into the Netlify dashboard, or connect a Git repository. No build command; publish directory is the project root.

**Vercel:** import the folder/repository and choose “Other” as the framework. No build step.

**Any shared host:** upload `index.html`, `assets/`, `site.webmanifest` and `robots.txt`. The `photos/` folder is source material for rebuilding images and does not need to be uploaded.

The live site is at **https://anchorhema.vercel.app/**. Its canonical, Open Graph, Twitter and JSON-LD URLs already point there. If the domain changes:

1. Update the `canonical` and `og:url` values in `index.html`.
2. Update `og:image`, `twitter:image` and the JSON-LD `image` to the new absolute URLs.
3. Update the JSON-LD `url`.
4. Add a `sitemap.xml` and reference it in `robots.txt`.
5. Optionally add analytics (privacy-friendly) if Hema wants visitor data.

---

## Before launch / optional next steps

- **High-resolution photos:** the current images are optimised from phone/WhatsApp/PDF sources. Replacing the strongest hero, about and gallery sources with originals will sharpen the site noticeably.
- **Testimonials:** intentionally omitted because none are available yet. Add a section once approved quotes (name, role, event, permission) are supplied.
- **Showreel:** no video files were in the folder and Instagram is login-walled, so the site links to Instagram instead. A short muted autoplay reel would be a strong future addition.
- **Naming clients/venues/brands:** the photos show several backdrops and activations, but they are captioned generically. Confirm exact names and permissions before naming them.
- **TV programme names:** intentionally omitted until confirmed.
- **Domain and booking email:** not required for the current WhatsApp-first flow.
- **Instagram feed:** the grid uses local images and links to the profile. A live feed would need a third-party embed/token and is not included.

---

## Notes

- The design system is ivory `#F8F5F0`, charcoal `#1C1A1A`, muted gold `#B28A45` and champagne `#E8D9BF`.
- Typefaces are Cormorant Garamond (headings) and DM Sans (body), loaded from Google Fonts.
- The logo is a custom gold mic monogram with an “ANCHOR HEMA” wordmark; the standalone icon is `assets/img/favicon.svg`.
- Content is developer-managed for this version.
- The site is English-only, as requested.
