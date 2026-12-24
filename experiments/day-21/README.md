# Pixel Works · 24 December 2026

[Explore Pixel Works](https://thinh-2149.github.io/semiconductor-labs/experiments/day-21/)

- [Darkroom](https://thinh-2149.github.io/semiconductor-labs/experiments/day-21/black-level/) · [Black level](labs/black-level/)
- [Iris](https://thinh-2149.github.io/semiconductor-labs/experiments/day-21/shading-correction/) · [Shading correction](labs/shading-correction/)
- [Fireflies](https://thinh-2149.github.io/semiconductor-labs/experiments/day-21/hot-pixel-repair/) · [Hot-pixel repair](labs/hot-pixel-repair/)
- [Rank five](https://thinh-2149.github.io/semiconductor-labs/experiments/day-21/median-filter/) · [Median filter](labs/median-filter/)
- [Prism](https://thinh-2149.github.io/semiconductor-labs/experiments/day-21/rgb-to-luma/) · [RGB to luma](labs/rgb-to-luma/)
- [Chroma](https://thinh-2149.github.io/semiconductor-labs/experiments/day-21/color-spread/) · [Color spread](labs/color-spread/)
- [Soft focus](https://thinh-2149.github.io/semiconductor-labs/experiments/day-21/gaussian-blur/) · [Gaussian blur](labs/gaussian-blur/)
- [Etching](https://thinh-2149.github.io/semiconductor-labs/experiments/day-21/laplacian-sharpen/) · [Laplacian sharpen](labs/laplacian-sharpen/)
- [Fault lines](https://thinh-2149.github.io/semiconductor-labs/experiments/day-21/sobel-edges/) · [Sobel edges](labs/sobel-edges/)
- [Paper cut](https://thinh-2149.github.io/semiconductor-labs/experiments/day-21/adaptive-threshold/) · [Adaptive threshold](labs/adaptive-threshold/)

Run python3 build.py to generate and verify all eleven approved pages. Open deliverables/Day-21-Pixel-Works.html locally. Pick a tile, choose Beacon, City or Chart, then tap a pixel to pause. The step buttons move by one address in row-major order. Play scans selected samples at an illustrative speed. The paired link opens a related experiment. Each labs subfolder has its own index.html with the same navigation and a download for its RTL.

## Scope

Ten independent 8-bit combinational image-processing kernels. Three original synthetic 64 × 40 scenes use replicated borders. Input windows, gain maps, test defects and frame addressing are supplied by the Python harness. The educational simulations exclude sensor physics, streaming line buffers, FPGA timing and physical silicon measurements. Color samples use RGB bytes. Other studies start from an arithmetic gray average with study-specific preprocessing. Gallery thumbnails may use false color. Reported outputs are actual Icarus results.

## Reproduce

Use Python 3.10+, Icarus Verilog and Yosys on PATH. In a fresh copy run python verify.py, then python build.py. The first command checks committed RTL and benches, then regenerates test vectors, logs and recorded output. Generate vectors before editing a kernel, then follow the per-lab README for manual runs. CI saves the rerun under day-21 in the verification artifact. For UI checks install playwright-core, set CHROME to a local Chrome executable and run node browser.cjs.

Each kernel checks 7,680 image windows, 512 binary masks, 256 constant gray levels and 1,536 seeded random vectors. The self-checking bench stops at any mismatched or unknown output. Python independently checks actual.txt. Yosys performs generic synthesis and check -assert. No claim of exhaustive 8-bit verification or technology mapping is made.

## Navigation

- Sensor pair — slide the exposure divider and move a lens across the radial gain map.
- Repair pair — jump between changed samples and tap an order statistic to locate the corresponding neighbor.
- Color pair — probe RGB mixing and pick a channel ring to seek a dominant component.
- Spatial pair — shift the weighted window and inspect a row before and after sharpening.
- Feature pair — point the compass toward a gradient and roll the threshold mask over the original.

The browser log covers 1366 and 390 CSS pixel widths, including reduced motion at the narrow width. The browser checks exercise all three scenes, stepping, extrema, canvas interaction, partner navigation, and ten exact standalone source downloads.
