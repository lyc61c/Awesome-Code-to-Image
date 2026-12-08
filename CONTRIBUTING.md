# Contributing to Awesome Code-to-Image

Contributions are warmly welcomed! If you have authored or discovered a paper, benchmark, dataset, or open-source framework on **code-driven image generation, vector graphics synthesis, vision-to-code reconstruction, or programmatic visual creation**, please feel free to open an Issue or submit a Pull Request.

## Inclusion Criteria

An entry fits **Awesome Code-to-Image** when **executable code or structured symbolic programs** (such as `SVG`, `HTML/CSS`, `Canvas 2D`, `WebGL`, `Three.js`, `p5.js`, `TikZ`, `Matplotlib/Vega-Lite`, `draw.io XML`, or `Blender Python`) play a central role in **constructing, reconstructing, conditioning, or editing visual imagery**:

1. **Code-as-Canvas & Hybrid Agentic Image Generation**: Coding agents generate executable layouts/sketches/3D proxies or compose standalone visual assets alongside diffusion/autoregressive image models.
2. **Pure Programmatic & Agentic Drawing**: LLMs or coding agents directly emit executable drawing programs rendered deterministically into images.
3. **Vector Graphics & SVG Code Generation**: Autoregressive LLMs/VLMs, reasoning-RL models, or structured vector generators producing editable SVG programs.
4. **Vision-to-Code & Inverse Graphics Reconstruction**: Reconstructing raster images or videos into editable visual programs via render-in-the-loop consistency rewards or self-correction.
5. **Domain-Specialized Structured Visual Synthesis**: Scientific diagrams, charts, UI/web visuals, slides/posters, and rendered 3D scenes synthesized through code.

## How to Add a Paper via Pull Request

1. **Teaser Image**: Add a clean, legible teaser/overview figure (`JPG` or `PNG`, width `<= 960px`, white background if transparent so it renders clearly in both GitHub Light and Dark modes) under `assets/teasers/<slug>.jpg`.
2. **Metadata & Summary**: Add the entry in chronological order (newest first within its category) in both `README.md` (English) and `README_CN.md` (Chinese), including:
   - Official title, venue/year, and release month (`YYYY.MM`)
   - Representation & mechanism tags (e.g., `SVG`, `HTML/CSS`, `Agentic RL`, `Hybrid T2I`)
   - Links (`arXiv`, `Code`, `Project`, `Model` / `Dataset` where available)
   - Concise **2–3 sentence summary** highlighting how executable code enters the visual generation pipeline and the core technical contribution.
3. **Verify Links**: Ensure all URLs and relative image paths resolve cleanly before opening the PR.

## Copyright & Fair Use Notice

All paper teaser figures included in `assets/teasers/` are sourced from the respective public preprints, project pages, or open-source repositories solely for academic indexing and educational overview, with full attribution and direct links back to the original authors' work. Authors who wish to update their teaser figure or refine their paper summary are welcome to open an Issue or Pull Request at any time.
