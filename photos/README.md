# Source photographs

This folder holds the **42 original photographs** used to build the website. It is the only place the image pipeline reads from.

- `scripts/optimize_images.py` reads these files and writes responsive AVIF/WebP/JPEG derivatives to `assets/img/`.
- `PHOTO-MAP.md` in the project root maps every source photo to its website use.
- Unused, duplicate, personal and blurry photos were removed from the project to keep the repository clean.

## Adding or replacing a photo

1. Put the new original in this folder.
2. Add or update its entry in the `ITEMS` list in `scripts/optimize_images.py`.
3. Run `python scripts/optimize_images.py` from the project root.
4. Update the matching row in `PHOTO-MAP.md` and the `alt` text in `index.html`.

Do not rename an existing file unless you also update `ITEMS` and `PHOTO-MAP.md`.

## Deployment

These originals are source material. They do not need to be uploaded to the static host — only `index.html`, `assets/`, `site.webmanifest` and `robots.txt` are required.
