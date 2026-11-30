# Builds bumpa-live.html (artifact body), bumpa-live-standalone.html (open directly in a browser)
# and index.html (the same standalone page, served at the site root by Vercel or any static host).
import pathlib
here = pathlib.Path(__file__).parent
page = (here / "bumpa-live.template.html").read_text().replace("__RINGS__", (here / "land-rings.json").read_text().strip())
(here.parent / "bumpa-live.html").write_text(page)
head = '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><style>body{margin:0}[hidden]{display:none!important}</style></head><body>'
standalone = head + page + "</body></html>"
(here.parent / "bumpa-live-standalone.html").write_text(standalone)
(here.parent / "index.html").write_text(standalone)
print("built")
