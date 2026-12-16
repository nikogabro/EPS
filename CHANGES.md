# Website update

## Language corrections

- Added English and Russian translations for every catalogue product-use description.
- Localized company and product structured data, including business descriptions, address fields, material names, product descriptions, size labels and page language metadata.
- Corrected the remaining Georgian text in generated English and Russian page content and accessibility labels.
- Corrected an English word accidentally left in one Russian blog paragraph.

## New blog article

Added a full-length article in Georgian, English and Russian:

- Georgian: `/ka/blog/eps-facade-project-planning/`
- English: `/en/blog/eps-facade-project-planning/`
- Russian: `/ru/blog/eps-facade-project-planning/`

The article covers project briefing, coordinated product selection, measurements and proportions, technical compatibility, budgeting, installation planning, final inspection and a pre-order checklist. It is linked from the home page, blog archive and sitemap.

## Rebuild

From the `generator/` directory, run `python build.py` (Python 3 and Pillow required). See `generator/README.txt` for source-file guidance.

## Wood-panel product imagery

- Added a dedicated studio-style category cover image for the wood-panel range.
- Trimmed and normalized all 10 existing wood-panel product photos to a consistent 16:9 canvas, preserving the real catalogue silhouettes.
- Updated only the wood-panel category and product cards to use equal image boxes and `object-fit: contain`, avoiding stretched or aggressively cropped product photos.
- Applied matching framing to the wood-panel product detail image panel.
- Updated the generator and its source assets so future builds keep these image changes.


## 4 cm textured facade panels

- Added a dedicated studio-style cover image for the textured facade panel category.
- Removed the flat white scan background from all 10 authentic product photos and normalized them to 16:9 studio canvases.
- Improved tonal definition and subtle contact shadows while preserving each original texture pattern and silhouette.
- Updated product cards and detail pages with consistent warm-neutral image framing.
- Updated the generator and its source assets so future builds retain these improvements.
