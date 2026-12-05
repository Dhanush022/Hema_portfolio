# Photo map — source to website

Every website image is generated from a source photo in `photos/` by `scripts/optimize_images.py`. The **source** column is the file to overwrite when a high-resolution replacement arrives. The **output prefix** column is the base filename in `assets/img/` (responsive widths are appended).

Only the source photos referenced below are kept in `photos/`. Unused originals were removed from the project to keep the repository clean.

## Hero & about

| Website use | Output prefix | Source file | Crop |
|---|---|---|---|
| Hero portrait | `hero-hema` | `photos/20230702_192214.jpg.jpeg` | 4:5, focus 50% / 35% |
| About portrait | `about-hema` | `photos/IMG-20230909-WA0031.jpg.jpeg` | 4:5 |

## Event category cards

| Category | Output prefix | Source file | Crop |
|---|---|---|---|
| Corporate & brand | `card-corporate` | `photos/DSC_5934.JPG.jpeg` | 4:5 |
| Weddings & receptions | `card-weddings` | `photos/IMG_20231225_143905_209.jpg.jpeg` | Pre-crop x 20–78%, 4:5, focus 50% / 5% |
| Public & cultural festivals | `card-public` | `photos/IMG-20231227-WA0003.jpg.jpeg` | 4:5 |
| Concerts & live shows | `card-live` | `photos/20230923_205530.jpg.jpeg` | 4:5 |
| Launches & promotions | `card-launches` | `photos/20231217_172539.jpg.jpeg` | 4:5, focus 50% / 45% |
| Private celebrations | `card-private` | `photos/IMG-20231018-WA0028.jpg.jpeg` | 4:5 |

## Gallery

| Caption | Filter | Output prefix | Source file |
|---|---|---|---|
| Working the room | Corporate | `gallery-crowd` | `photos/CDS_8477.jpg.jpeg` |
| Festival energy | Festivals | `gallery-festival-cheer` | `photos/IMG-20231227-WA0007.jpg.jpeg` |
| Global Pride Award 2023 | Press | `gallery-award-group` | `photos/DSC_6188.JPG.jpeg` |
| Birthday celebration | Private | `gallery-birthday` | `photos/IMG-20231018-WA0028.jpg.jpeg` |
| Celebrity night | Live | `gallery-celebrity-night` | `photos/celebrity-night-group.jpg.jpeg` |
| Bringing guests into the moment | Corporate | `gallery-stage-interview` | `photos/IMG-20231028-WA0014.jpg.jpeg` |
| Conference hosting | Corporate | `gallery-conference` | `photos/20230922_203418.jpg.jpeg` |
| A milestone anniversary | Corporate | `gallery-anniversary` | `photos/20231022_193317.jpg.jpeg` |
| Taking the corporate stage | Corporate | `gallery-corporate-stage` | `photos/IMG-20231028-WA0012.jpg.jpeg` |
| Red carpet hosting | Launches | `gallery-red-carpet` | `photos/20231217_172501.jpg.jpeg` |
| Store launch, full house | Launches | `gallery-store-crowd` | `photos/IMG20230410162743.jpg.jpeg` |
| Store launch | Launches | `gallery-store-launch` | `photos/IMG_20230410_154308.jpg.jpeg` |
| Wedding reception | Weddings | `gallery-reception` | `photos/20231212_202614(0).jpg.jpeg` |
| Celebration stage | Private | `gallery-celebration-stage` | `photos/20240121_175857.jpg.jpeg` |
| Naming ceremony | Private | `gallery-naming` | `photos/IMG-20231018-WA0026.jpg.jpeg` |
| Little ones, big energy | Private | `gallery-kids` | `photos/20240121_172741.jpg.jpeg` |
| Festival celebrations | Festivals | `gallery-ganesh` | `photos/20230923_200337.jpg.jpeg` |
| Avarebele Mela 2024 | Festivals | `gallery-avarebele` | `photos/IMG20240218201419.jpg.jpeg` |
| On the festival stage | Festivals | `gallery-festival-portrait` | `photos/IMG-20231227-WA0003.jpg.jpeg` |
| Avarebele Mela, on stage | Festivals | `gallery-avarebele-stage` | `photos/20240105_103551.jpg.jpeg` |
| With a special guest | Festivals | `gallery-celebrity-stage` | `photos/celebrity-stage-guest.jpg.jpeg` |
| In the moment | Live | `gallery-live-portrait` | `photos/IMG-20231018-WA0033.jpg.jpeg` |
| Chittara Magazine, 2023 | Press | `gallery-chittara` | `photos/IMG-20231018-WA0030.jpg.jpeg` |
| Cultural celebrations | Festivals | `gallery-cultural` | `photos/IMG_20230314_114652_119.jpg.jpeg` |
| Traditional family ceremony | Private | `gallery-traditional-ceremony` | `photos/20240215_132954.jpg.jpeg` |
| Festival main stage | Festivals | `gallery-festival-stage` | `photos/20231020_201945.jpg.jpeg` |
| With a celebrity guest | Weddings | `gallery-celebrity-duo` | `photos/celebrity-duo.jpg.jpeg` |
| Family celebration | Private | `gallery-family` | `photos/20240121_172531.jpg.jpeg` |
| Community celebration | Festivals | `gallery-community-celebration` | `photos/community-celebration.jpg.jpeg` |

Note: `gallery-reception` is cropped 4:5 with focus 50% / 5% because the source is a tall vertical frame and a centred crop cut the head.

Note: `gallery-festival-cheer` tops out at 790px and `gallery-live-portrait` at 989px because those are the source widths; their srcsets stop at those sizes rather than upscaling.

## Milestones, press & screen

| Website use | Output prefix | Source file | Notes |
|---|---|---|---|
| Award feature | `award-solo` | `photos/20230829_134854.jpg.jpeg` | 4:5; plaque and trophy visible |
| Chittara feature | `chittara-feature` | `photos/IMG-20231018-WA0030.jpg.jpeg` | natural aspect |
| Avarebele feature | `avarebele-feature` | `photos/IMG20240218201419.jpg.jpeg` | 4:5 |
| Colors Kannada serial | `tv-colors` | `photos/IMG-20220326-WA0015__01.jpg.jpeg` | 4:3 |
| Colors Kannada serial (second still) | `tv-colors-2` | `photos/IMG-20230216-WA0024.jpg.jpeg` | Pre-crop screen area x 11–56%, y 9–69%, 4:3 |
| Zee Kannada serial | `tv-zee` | `photos/Screenshot_2022-03-26-10-35-11-92_92460851df6f172a4592fca41cc2d2e6.jpg.jpeg` | Pre-crop black bars y 27.5–72.5%, 4:3 |
| In Bengaluru anchoring | `tv-bengaluru` | `photos/Screenshot_20200225-144415.jpg.jpeg` | Pre-crop appointment banner below y 80%, 4:3 |

The Avarebele feature photograph shows Hema with a Karnataka MLA. The MLA’s name is intentionally omitted until it is confirmed.

## Instagram grid

| Tile | Output prefix | Source file | Crop |
|---|---|---|---|
| 1 | `insta-1` | `photos/IMG_20230314_114652_119.jpg.jpeg` | 1:1, focus 50% / 50% |
| 2 | `insta-2` | `photos/IMG-20231018-WA0033.jpg.jpeg` | 1:1, focus 50% / 50% |
| 3 | `insta-3` | `photos/DSC_5934.JPG.jpeg` | 1:1, focus 50% / 40% |
| 4 | `insta-4` | `photos/20231020_201945.jpg.jpeg` | 1:1, focus 50% / 18% |
| 5 | `insta-5` | `photos/20230702_192214.jpg.jpeg` | 1:1, focus 50% / 16% |
| 6 | `insta-6` | `photos/IMG-20231227-WA0003.jpg.jpeg` | 1:1, focus 50% / 12% |

## Generated brand assets

| File | Purpose |
|---|---|
| `og-image.jpg` | 1200×630 social/WhatsApp share image |
| `favicon.svg` | Primary scalable favicon |
| `favicon-32.png` | Browser favicon fallback |
| `apple-touch-icon.png` | iOS home-screen icon |
| `icon-192.png`, `icon-512.png` | Web app manifest icons |
| `manifest.json` | Generated image dimensions and srcset data |

## Excluded

- Blurry, duplicate, personal and low-resolution frames not used on the site were removed.
- Only the 42 source photos referenced in `scripts/optimize_images.py` remain in `photos/`.

## Swapping photos

1. Drop the new source into `photos/`, keeping a simple filename.
2. Update the matching entry in the `ITEMS` list at the top of `scripts/optimize_images.py` (or overwrite the existing source with the same filename).
3. Run `python scripts/optimize_images.py`.
4. Check the new image in the browser; adjust the `focus` tuple if the 4:5 crop cuts a face or the mic.
5. Update the `alt` text in `index.html` if the moment or context changes.
