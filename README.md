# HANAN social media assets

This branch (`social-assets`) holds the photos and brand files used to make HANAN's Instagram and TikTok posts. It is separate from `main`, so nothing here affects the website.

## What's here

- `products.json` lists every product: name, line, colour, collection, shop link and its photos, in the same order as Shopify. The photo marked `"main_photo": true` is the product's first Shopify image.
- `products/everyday/<product>/NN.jpg` and `products/occasion/<product>/NN.jpg` are the full-resolution product photos (1086×1448 for most).
- `brand/logo-full-transparent.png` is the calligraphy, wordmark and tagline on a transparent background, with the empty margins trimmed.
- `brand/logo-mark-transparent.png` is the calligraphy inside its circle, on a transparent background.
- `brand/palette.jpg` is the brand colour palette.
- `instagram/context.md` is a snapshot of what's already on @hanan.tmodesty (posts, captions, visual and caption style, what's performing), with images of the posts. Read it before planning new posts.
- `templates/launch-video/` holds the HTML scenes and render script used for the public launch video (Mon 7 Dec 2026), as a style reference. To render it, run `npm install @fontsource/cormorant @fontsource/jost` in that folder, then `python3 render.py full`.

## Products

| Collection | Line | Colours |
|---|---|---|
| Everyday | Riwa | Mushroom Taupe, Sage Mist, Dusty Blue, Stone Grey |
| Everyday | Raya | Pearl Frost, Onyx Weave, Ivory Bouclé, Sapphire Noir |
| Occasion | Jouri | Layl, Lulwa, Qahwa, Ruman |

## Brand basics

- Palette: Signature Gold #AB7A37, Soft Champagne Gold #C9A063, Warm Taupe #A18F7A, Ivory #F8F5F0, Cream #F2EDE5, Mocha #5A4631, Charcoal #2C2A28, White #FFFFFF
- Fonts: Cormorant (headlines), Jost (body)
- Tagline: Timeless Modesty

## Updating

When products or photos change in Shopify, update the matching folder and `products.json` in the same commit.
