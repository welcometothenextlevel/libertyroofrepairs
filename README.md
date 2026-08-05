# Liberty Roof Repairs — website rebuild

Static site (plain HTML, CSS and vanilla JS — no framework, no build step at
serve time) for Liberty Roof Repairs, Glen Waverley VIC.

- 26 pages: home, services index + 6 service pages, service areas index +
  12 suburb pages, about, gallery, reviews, contact, 404
- All paths relative, so it runs from a GitHub Pages subfolder
- Critical CSS inlined, the rest loaded non-blocking; images lazy loaded,
  WebP with JPG/PNG fallback
- LocalBusiness (RoofingContractor), Service and Review schema, sitemap.xml,
  robots.txt

## Rebuilding

`build/` holds the generator. Edit `build/data.py` (content) or
`build/css.py` (styles), then:

```
cd build && python3 gen.py
```

Every HTML file in the repo root is generated output — edit the generator,
not the output.
