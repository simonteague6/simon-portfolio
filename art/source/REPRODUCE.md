# Study — editable artwork

These are the original offline sources for `public/study.webp` in commit `f7ad608`. All drawing and texture data live in the source files.

- `etch.py`: composition, geometry, colors, hatching and botanical details. Coordinates use a 1100 × 810 canvas rendered at 3×. Keep seed `403` for the original random sequence.
- `grain.cpp`: ink displacement, print grain and color adjustments.
- `finish.py`: resize, transparent WebP export and two previews on `#212121`.

Original environment: little-endian Linux, Python 3.14.10, Pycairo 1.29.2 with Cairo 1.18.6, Pillow 13.0.0 with libwebp 1.6.0, and g++ 16.2.1 (C++17 or newer). Different renderer or compiler versions may change the final bytes.

Run in Bash from this folder. The originals use `/tmp/opencode/` for intermediate files. These commands redirect working copies into `render/` so each run leaves the source and website untouched.

```bash
set -e
mkdir -p render
for f in etch.py grain.cpp finish.py; do
  sed 's|/tmp/opencode/|./|g' "$f" > "render/$f"
done
cd render
python3 etch.py
g++ -O3 -ffast-math -o ink grain.cpp
./ink
python3 finish.py
sha256sum study.webp
```

The final files are `render/study.webp` (1540 × 1134), `render/study-570.png` and `render/study-1100.png`. The shipped WebP's SHA-256 is `963cc27b26ad4fb04552d33977ea35e22c76319404a9aa3475a2963dd5c4059a`.
