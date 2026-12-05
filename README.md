# SD13 Tienda v2

Imported from the Claude Design project "SD13 Tienda v2.dc.html".

- `public/` — the site. `index.html` is the design file, run by its own runtime
  (`support.js`, which loads React 18 + Babel from unpkg at page load) and `image-slot.js`.
- `public/assets/` — logos, textures, category, store and product photos.
- `design-src/` — untouched copies of the downloaded source files.

Run locally:

    cd public && python3 -m http.server 8813
    # open http://localhost:8813/

## Incomplete images

The design connector caps downloads at 192 KB, so these files are cut off
(the lower part shows grey). Replace them with the originals from the project:

- assets/p/sd13-genova.jpg
- assets/cat/jeans.jpg, assets/cat/piel.jpg
- assets/photos/: bolsas-sd13, chaqueta-urban-force, taller-camiseta,
  taller-herramientas, tienda-gorras, tienda-perchero (.jpg)
- assets/p/: ante-marron-3, biker-camel-1, biker-camel-3, lamborghini-1,
  parka-piel-3, vaquera-bm-1 (.jpg)

## Deployment

Deployed on Vercel as a static site (no build step): `vercel.json` serves
`public/` as the output directory. The Vercel project is linked to this GitHub
repo, so every push to `main` deploys to production and other branches get
preview deployments.
