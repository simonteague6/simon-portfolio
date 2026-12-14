# Study — editable artwork

These offline sources draw `public/study.webp`. All paths, key legends and textures are defined here.

- `etch.py`: draws the 1100 × 810 plate at 3×. `lid` and `deck` project the laptop onto two planes sharing a hinge. The screen picks up the silhouette of the olive leaves. Keep the seeds and plant sequence offset fixed for a matching print.
- `grain.cpp`: ink displacement, print grain and color adjustments.
- `finish.py`: resizes the plate, exports the transparent WebP and decodes it for previews on `#212121`.

Original environment: little-endian Linux, Python 3.14.10, Pycairo 1.29.2 with Cairo 1.18.6, Pillow 13.0.0 with libwebp 1.6.0, and g++ 16.2.1 (C++17 or newer). Different renderer or compiler versions may change the final bytes.

Run in Bash from `art/source`. The scripts write to the current directory, so build in a scratch folder:

```bash
set -e
src=$PWD
cd "$(mktemp -d)"
pwd
python3 "$src/etch.py"
g++ -O3 -ffast-math -o ink "$src/grain.cpp"
./ink
python3 "$src/finish.py"
sha256sum study.webp
cmp study.webp "$src/../../public/study.webp"
```

The scratch folder contains `study.webp` (1540 × 1134) and `study-1100.png`, `study-570.png` and `study-345.png`. The shipped WebP's SHA-256 is `c38c1b6f17cfdbce1942aa9f995e3a37c79bd9db1b4f3b4e1b8c5f38cf2f8825`.
