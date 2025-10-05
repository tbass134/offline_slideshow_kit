#!/usr/bin/env python3

import os, sys, json, argparse, pathlib, re

IMAGE_EXTS = {'.jpg','.jpeg','.png','.gif','.webp','.bmp','.avif'}

def scan(root, prefix="slides"):
    slides = []
    base = pathlib.Path(root) / prefix
    if not base.exists():
        print(f"Folder '{prefix}' not found in {root}. Create it and add images.")
        return slides
    for p in base.rglob("*"):
        if p.is_file() and p.suffix.lower() in IMAGE_EXTS:
            rel = p.relative_to(root).as_posix()
            # Derive a sensible caption from filename (you can edit later)
            stem = p.stem.replace("_", " ").replace("-", " ").strip()
            stem = re.sub(r"\s+", " ", stem)
            caption = stem.title()
            slides.append({"src": rel, "caption": caption})
    slides.sort(key=lambda x: x["src"])
    return slides

def main():
    ap = argparse.ArgumentParser(description="Build slides-data.js from images in ./slides")
    ap.add_argument("--root", default=".", help="Project root containing index.html and slides/")
    ap.add_argument("--out", default="slides-data.js", help="Output JS filename")
    ap.add_argument("--no-captions", action="store_true", help="Leave captions empty")
    args = ap.parse_args()

    root = os.path.abspath(args.root)
    slides = scan(root)
    if args.no_captions:
        for s in slides: s["caption"] = ""

    js = "const SLIDES = " + json.dumps(slides, indent=2) + ";\n"
    out_path = os.path.join(root, args.out)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(js)
    print(f"Wrote {out_path} with {len(slides)} slides.")

if __name__ == "__main__":
    main()
