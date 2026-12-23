# The Joshua Legacy Foundation website

Static site served by GitHub Pages from `main`. No build step is needed to publish.

## Files

- `index.html`, `about.html`, `stemach.html`, `heritage.html`, `culture.html`, `community.html`, `flagship.html`, `news.html`, `programs.html`, `get-involved.html`, `contact.html`: the pages in the website content document
- The other `.html` pages are the earlier site, restyled in the new brand
- `styles.css`: base styles for the earlier pages
- `brand.css`: the brand system, type scale and layout rules for every page; loaded last
- `assets/fonts/`: Bricolage Grotesque (headings) and Figtree (text), SIL Open Font License
- `assets/scene/`: the river landscape (banks, palms, canoe, stars) used in the crossing, page headers and footer
- `script.js`: menu, forms, the river crossing on the home page, reveal on scroll
- `assets/brand/`: logos as SVG (`logo`, `mark` and `stemach`, each with a `-reversed` version for purple backgrounds), favicon and share image
- `assets/photos/`: photographs and illustrations

## Brand

| Colour | Hex |
| --- | --- |
| Purple | `#280068` |
| Gold | `#D7A74F` |
| Lime | `#C7B40E` |
| Palm green | `#5F721C` |

Headings use Archivo (wide, extra bold). Text uses DM Sans.

## Changing the header, menu or footer

They are shared by every page. Edit the templates in `tools/build_layout.py`, then run:

```bash
python3 tools/build_layout.py
```

Do not edit the copies between `<!-- layout:... -->` comments; the script replaces them.

## Forms

Forms are delivered by FormSubmit to the address in `FORM_ACTION` (`tools/build_layout.py`) and in each page's form `action`. The first message sent from the live site triggers an activation email; click the link in it once.
