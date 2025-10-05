
# Offline Slideshow Kit

A zero-dependency slideshow that runs locally on a tablet/phone/laptop with no internet.

## Files
- `index.html` — the slideshow app (open this in your browser).
- `slides/` — put all images here (you can create subfolders like `instagram/`, `website/`, `uploads/`).
- `make_slides_list.py` — helper that scans `slides/` and generates `slides-data.js`.
- `slides-data.example.js` — sample; copy to `slides-data.js` if you want to start by hand.

## Quick Start
1. Unzip this folder somewhere on your computer.
2. Drop images into the `slides/` folder. Example subfolders:
   - `slides/instagram/` — photos you exported from Instagram.
   - `slides/website/` — product photos saved from your site.
   - `slides/uploads/` — anything else.
3. (Recommended) Generate the slide list automatically:
   - If you have Python 3 installed, open a terminal in the unzipped folder and run:
     ```bash
     python3 make_slides_list.py
     ```
     This creates `slides-data.js` listing all images and basic captions (based on filenames).
   - If you prefer blank captions:
     ```bash
     python3 make_slides_list.py --no-captions
     ```
4. Copy the whole folder to your tablet:
   - **Android**: put it in `Downloads/OfflineSlideshow` (or anywhere) and open `index.html` in Chrome.
   - **iPad (Safari)**: add the folder via Files app. Safari will open `index.html`, but some iOS versions block local file access for scripts. If captions/images don't load, use a lightweight local server app or an Android tablet for best results.
5. Optional: Tap the **Full Screen** button and keep the screen awake in your tablet settings.

## Controls
- Play/Pause: space or the **Play** button
- Next/Prev: arrow keys, on-screen buttons, or swipe left/right
- Shuffle: randomize order
- Fit: toggle between **Contain** (show full image) and **Cover** (fill screen)

## Getting Your Images Offline
- **Instagram**: In the Instagram app or web, use *Your activity → Download your information* to export your posts, then copy the images into `slides/instagram/`. Alternatively, save individual posts you own as images.
- **Website**: Save your product images (right-click → Save Image As) or pull from your product photo originals. Place in `slides/website/`.

## Tips
- Keep filenames short; the script turns file names into captions you can edit later inside `slides-data.js`.
- For best performance on a cheap tablet, keep image sizes under ~3000 px on the long edge.

## Troubleshooting
- **Blank slideshow or "Missing slides-data.js"**: run `make_slides_list.py` or copy the example to `slides-data.js` and edit paths.
- **Some images don't show**: Ensure the file extensions are one of: jpg, jpeg, png, gif, webp, bmp, avif.
- **Out of order**: Edit `slides-data.js` to reorder, or press **Shuffle**.
