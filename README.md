<div align="center">

<img src="assets/banners/hero-banner.svg" width="100%" alt="Awesome Code-to-Image Banner"/>

<br/>

# Awesome Code-to-Image [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

**A Curated List of Code-Driven Image Generation, Editable Vector Graphics, Vision-to-Code Reconstruction, and Programmatic Visual Synthesis**

<p align="center">
  <a href="README.md"><img src="https://img.shields.io/badge/Lang-English-0F172A?style=flat-square" alt="English"/></a>
  <a href="README_CN.md"><img src="https://img.shields.io/badge/%E8%AF%AD%E8%A8%80-%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-EA580C?style=flat-square" alt="简体中文"/></a>
  <a href="#papers"><img src="https://img.shields.io/badge/Featured_Works-71-0EA5E9?style=flat-square&logo=arxiv&logoColor=white" alt="Papers"/></a>
  <a href="#benchmarks"><img src="https://img.shields.io/badge/Benchmarks_%26_Datasets-30%2B-8B5CF6?style=flat-square" alt="Benchmarks"/></a>
  <a href="references.bib"><img src="https://img.shields.io/badge/BibTeX-Citations-2563EB?style=flat-square" alt="BibTeX"/></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-Welcome-EC4899?style=flat-square" alt="PRs Welcome"/></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-10B981?style=flat-square" alt="License"/></a>
</p>

<p align="center">
  <a href="#why-code-to-image">Why Code-to-Image?</a> •
  <a href="#taxonomy">Taxonomy</a> •
  <a href="#paradigm-1">Code-as-Canvas</a> •
  <a href="#paradigm-2">Programmatic Drawing</a> •
  <a href="#paradigm-3">SVG Generation</a> •
  <a href="#paradigm-4">Vision-to-Code</a> •
  <a href="#paradigm-5">Structured Visuals</a> •
  <a href="#benchmarks">Benchmarks</a> •
  <a href="#tools">Engines &amp; Tools</a>
</p>

</div>

---

> [!TIP]
> **🔥 Why is Code-to-Image surging right now?**
> Instead of treating image synthesis purely as black-box latent/pixel sampling, **Code-to-Image** empowers LLMs, VLMs, and Coding Agents to **construct, reconstruct, and edit visual worlds through executable programs** (`SVG`, `HTML/CSS`, `Canvas 2D`, `WebGL`, `Three.js`, `Blender Python`, `TikZ`, `Matplotlib`). Every featured paper in this repository is paired with its **visual teaser preview**, **structured resource badges**, and a **concise technical introduction** (available in [English](README.md) and [简体中文](README_CN.md)).

## 🔥 Recent Highlights (2025 – 2026)

- **`[2026.12]`** 🎵 **[Qwen-SVG](https://arxiv.org/abs/2612.15631)** unifies editable typography/calligraphy, vector graphics, CSS/SVG motion, subtitles, and browser-JS-decoded MDCT audio inside a single pure-code SVG file ([GitHub](https://github.com/QwenLM/Qwen-SVG)).
- **`[2026.12]`** 🧬 **[Code as Pixels](https://arxiv.org/abs/2612.17346)** & **[FigArchitect](https://arxiv.org/abs/2612.16979)** advance localized programmatic control—intervening mid-diffusion with Python pixel edits + region-only re-denoising, and repairing scientific figures at the individual object level.
- **`[2026.12]`** 🧪 **[Code-Native Visual Intelligence](https://arxiv.org/abs/2612.14575)** & **[PaperAvocado](https://arxiv.org/abs/2612.11037)** decouple canvas expressiveness from visual reasoning across 420 standalone Python/NumPy drawing tasks and compile port-attached academic SVG diagrams.
- **`[2026.12]`** 🚀 **[Pictor-27B (Code-based Image Generation)](https://arxiv.org/abs/2612.02434)** trains open-weight LLMs with SFT + GRPO and a joint **Image+Program Reward (IPR)** to write browser-rendered JavaScript visuals, matching or beating its teacher mix on GenEval2.
- **`[2026.12]`** ⚡ **[Unlimited-SVG](https://github.com/baidu/Unlimited-SVG)** (& community **[Unlimited-SVG2Real](https://github.com/gulucaptain/Unlimited-SVG2Real)**) compresses `2048×2048` images into `1,024` optical tokens to decode `10,000+` editable SVG tokens with `~0.5B` active MoE parameters.
- **`[2026.11]`** 🦖 **[CodingDINO](https://arxiv.org/abs/2611.40817)** extends DINO's consistency principle to executable programs across `SVG`, `HTML`, `Three.js`, `Blender`, and animations via multi-turn Agentic RL, ranking #1 on 10 of 12 headline metrics.
- **`[2026.11]`** 🧩 **[Nemotron-Labs-VisualCreation](https://arxiv.org/abs/2611.31358)** unifies discrete raster tokens and explicit visual programs under a *Pixel as Code* agentic creation and targeted-repair harness.
- **`[2026.10]`** 🎨 **[How Far Can Coding Agents Go in Visual Generation? (AgentDrawBench)](https://arxiv.org/abs/2610.19025)** systematically probes coding agents across 7 drawing harnesses and formulates the *Visual Language-of-Thought* hypothesis.
- **`[2026.09]`** ✨ **[Editable Visual Design](https://arxiv.org/abs/2609.04034)** & **[MaLiang-Harness](https://arxiv.org/abs/2609.34309)** bring closed-loop visual self-healing, standalone neural asset synthesis, and persistent revision states to programmable visual creation.
- **`[2026.05]`** 🖌️ **[GenClaw](https://arxiv.org/abs/2605.30248)** pioneers *Conceptualize → Sketch with Code → Color*, using executable `SVG / HTML / Three.js` code as a controllable digital brush before photorealistic neural rendering.

---

<a id="toc"></a>

## 📑 Table of Contents

- [🧭 Why Code-to-Image?](#why-code-to-image)
- [🗺️ Taxonomy & Paradigm Comparison](#taxonomy)
- [📚 Research Papers](#papers)
  - [🖌️ I. Code-as-Canvas & Hybrid Agentic Image Generation](#paradigm-1)
  - [⚡ II. Pure Programmatic Synthesis & Coding Agents as Drawers](#paradigm-2)
  - [🎨 III. Vector Graphics & SVG Code Generation](#paradigm-3)
  - [🔄 IV. Vision-to-Code & Inverse Graphics Reconstruction](#paradigm-4)
  - [📐 V. Domain-Specialized Structured Visual Synthesis](#paradigm-5)
- [📊 Benchmarks & Datasets](#benchmarks)
- [🛠️ Rendering Engines, Harnesses & Tools](#tools)
- [📖 Related Surveys & Awesome Lists](#surveys)
- [🤝 Contributing & Citation](#citation)

---

<a id="why-code-to-image"></a>

## 🧭 Why Code-to-Image?

End-to-end diffusion and autoregressive pixel models excel at natural textures, lighting, and photorealism, yet leave spatial construction implicit inside dense neural weights—frequently struggling with **exact object counts, complex spatial relations, dense multilingual typography, physical geometry, and post-generation layer editability**.

Representing images as **executable code** introduces four transformative properties:
1. **Deterministic & Verifiable Execution**: A fixed engine (Browser, SVG rasterizer, LaTeX/TikZ, Blender Cycles) renders the program deterministically—turning visual synthesis into inspectable, debuggable software engineering.
2. **Explicit Symbolic Control & Editability**: Coordinates, layer occlusion (`z`-order), font hierarchy, geometric primitives, and 3D camera/lighting parameters are explicitly exposed for lossless local editing and infinite-resolution scaling.
3. **Scaling with Frontier Coding & Agentic RL**: Better coding models naturally become stronger visual generators, and render-in-the-loop environments provide verifiable execution gates, DINO/depth consistency signals, and joint Image+Program rewards for GRPO.
4. **Natural Complementarity with Pixel Generators**: In hybrid *Code-as-Canvas* agents (e.g., *GenClaw*, *Editable Visual Design*, *CoCo*), code governs logic, layout, physics, and typography while diffusion/image models supply rich textures and standalone visual assets.

---

<a id="taxonomy"></a>

## 🗺️ Taxonomy & Paradigm Comparison

<div align="center">
  <img src="assets/banners/taxonomy.svg" width="100%" alt="Taxonomy of Code-Driven Image and Visual Generation"/>
</div>

<br/>

| Paradigm | Input → Intermediate → Output | Spatial & Count Precision | Typography & Symbols | Naturalistic Texture | Post-Editability | Representative Systems |
|:---|:---|:---:|:---:|:---:|:---:|:---|
| **End-to-End Pixel Gen** *(Baseline)* | `Prompt → Latent/Pixel Tokens → Bitmap` | Medium | Medium–High | **Very High** | Low (Flat Bitmap) | GPT-Image, FLUX, Qwen-Image |
| **I. Hybrid Code-as-Canvas** | `Prompt → Code Sketch / Assets → T2I / HTML` | **Very High** | **Very High** | **High–Very High** | **High (Layered)** | GenClaw, Editable Design, CoCo, Nemotron-VisualCreation |
| **II. Pure Programmatic Drawing** | `Prompt → JS / Canvas2D / p5.js → Render` | **Very High** | **Very High** | Low–Medium | **Very High (Source)** | Pictor-27B, AgentDrawBench, MaLiang-Harness, JanusCoder |
| **III. Vector & SVG Synthesis** | `Text / MM → SVG Tokens / Paths → Vector` | **High** | **High** | Stylized / Flat | **Native Vector** | OmniSVG, DuetSVG, IntroSVG, Reason-SVG, LLM4SVG |
| **IV. Vision-to-Code (Inverse)** | `Image / Video → Code ↔ Render Loop` | **Very High** | **High** | Matches Target Domain | **Full De-rendering** | CodingDINO, Unlimited-SVG, Lang-SVG, RefineSVG, StarVector |
| **V. Domain Visual Programs** | `Spec / Data → TikZ / Plot / UI / Blender` | **Exact** | **Exact** | Engine-Dependent (3D Raytrace) | **Native Engineering** | 3DCodeVerse, TikZilla, VisCoder2, Code2World, Paper2Poster |

---

<a id="papers"></a>

## 📚 Research Papers

> Papers within each paradigm are ordered **chronologically from newest to oldest**, each accompanied by its official teaser/architecture preview, venue & resource badges, representation keywords, and technical summary.

<a id="paradigm-1"></a>

### 🖌️ I. Code-as-Canvas & Hybrid Agentic Image Generation (12)

> Coding agents author executable visual sketches, layouts, typography, or 3D proxies (`SVG`, `HTML/CSS`, `Matplotlib`, `Three.js`) or orchestrate standalone assets alongside neural image generators—combining symbolic controllability and editable layers with photorealistic rendering.

<table>
  <thead>
    <tr>
      <th width="52%" align="center">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Preview&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</th>
      <th width="48%" align="left">Paper, Resources &amp; Brief Introduction</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2612.17346"><img src="assets/teasers/code_as_pixels.jpg" width="480" alt="code_as_pixels"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2612.17346"><b>Code as Pixels: Language Model Programs for Better Image Diffusion</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.12</code> <a href="https://arxiv.org/abs/2612.17346"><img src="https://img.shields.io/badge/arXiv-2612.17346-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/Hongyang-Du/code_as_pixels"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/Hongyang-Du/code_as_pixels/stargazers"><img src="https://img.shields.io/github/stars/Hongyang-Du/code_as_pixels?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://hongyang-du.github.io/code_as_pixels/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>Keywords:</b> <code>Python / NumPy Pixel Edits</code> · <code>Mid-Diffusion Intervention</code> · <code>Localized Re-Denoising</code> · <code>Hybrid T2I &amp; Editing</code></sub><br/><br/>
        Pairs pixel-space Python programs with frozen diffusion denoising inside a unified generation-and-editing loop. Rather than relying solely on prompt rewrites or flat code renders, a VLM writes executable Python edits on intermediate denoised previews to precisely relocate, resize, or reshape objects, then resumes diffusion denoising only on modified regions to seamlessly blend programmatic structure into natural bitmap imagery.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://github.com/gulucaptain/Unlimited-SVG2Real"><img src="assets/teasers/unlimited_svg2real.jpg" width="480" alt="unlimited_svg2real"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://github.com/gulucaptain/Unlimited-SVG2Real"><b>Unlimited-SVG2Real: Photorealistic Image Synthesis Guided by Editable SVG Composition</b></a><br/>
        <img src="https://img.shields.io/badge/Open--Source%202026-10B981?style=flat-square" alt="Open-Source 2026"/> <code>2026.12</code> <a href="https://github.com/gulucaptain/Unlimited-SVG2Real"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/gulucaptain/Unlimited-SVG2Real/stargazers"><img src="https://img.shields.io/github/stars/gulucaptain/Unlimited-SVG2Real?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://huggingface.co/gulucaptain/Unlimited-SVG2Image"><img src="https://img.shields.io/badge/HuggingFace-Resource-FFD21E?style=flat-square&amp;logo=huggingface&amp;logoColor=000" alt="HuggingFace"/></a><br/>
        <sub><b>Keywords:</b> <code>SVG-to-Photorealistic</code> · <code>FLUX.2 Conditioning</code> · <code>Path &amp; Occlusion Control</code> · <code>Code Layout + Neural Texture</code></sub><br/><br/>
        Demonstrates a lightweight &#x27;code-for-composition, diffusion-for-texture&#x27; workflow that turns structured SVG drawings—preserving explicit path geometry, color palettes, and layer occlusion order—into photorealistic raster PNGs via FLUX.2.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2611.31358"><img src="assets/teasers/nemotron_visualcreation.jpg" width="480" alt="nemotron_visualcreation"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2611.31358"><b>Nemotron-Labs-VisualCreation: Pixel as Code for Agentic Visual Creation</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.11</code> <a href="https://arxiv.org/abs/2611.31358"><img src="https://img.shields.io/badge/arXiv-2611.31358-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://huggingface.co/nvidia/Nemotron-Labs-Image-30B-A3B"><img src="https://img.shields.io/badge/HuggingFace-Resource-FFD21E?style=flat-square&amp;logo=huggingface&amp;logoColor=000" alt="HuggingFace"/></a><br/>
        <sub><b>Keywords:</b> <code>Pixel-as-Code</code> · <code>SVG / HTML / Doc</code> · <code>Discrete Visual Tokens</code> · <code>Agentic Repair</code></sub><br/><br/>
        Connects expressive raster synthesis and precise structured layout through a unified &#x27;Pixel as Code&#x27; agentic interface. Combines Nemotron-Labs-Image-30B-A3B (discrete visual tokens) with Nemotron-Labs-VisionCode (explicit SVG, HTML/CSS/JS, plotting, and document programs) inside a shared rendering-and-feedback harness for targeted repair across hybrid visual artifacts.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2609.04034"><img src="assets/teasers/editable_design.jpg" width="480" alt="editable_design"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2609.04034"><b>Editable Visual Design</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.09</code> <a href="https://arxiv.org/abs/2609.04034"><img src="https://img.shields.io/badge/arXiv-2609.04034-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/yejy53/Editable-Design"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/yejy53/Editable-Design/stargazers"><img src="https://img.shields.io/github/stars/yejy53/Editable-Design?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://yejy53.github.io/Editable-Design/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a> <a href="https://huggingface.co/papers/2609.04034"><img src="https://img.shields.io/badge/HuggingFace-Resource-FFD21E?style=flat-square&amp;logo=huggingface&amp;logoColor=000" alt="HuggingFace"/></a><br/>
        <sub><b>Keywords:</b> <code>HTML/CSS</code> · <code>Coding Agent</code> · <code>Standalone Assets</code> · <code>Editable Layers</code></sub><br/><br/>
        Introduces a coding-agent-driven paradigm for production-grade graphic design under an &#x27;imagine first, then act&#x27; closed loop. A VLM acts as the creative brain while an image generator serves as an on-demand visual simulator for standalone assets; the agent authors native HTML/CSS, performs visual self-healing from rendered previews, and delivers decoupled layers with real editable text.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2605.30248"><img src="assets/teasers/genclaw.jpg" width="480" alt="genclaw"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2605.30248"><b>GenClaw: Code-Driven Agentic Image Generation</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.05</code> <a href="https://arxiv.org/abs/2605.30248"><img src="https://img.shields.io/badge/arXiv-2605.30248-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/yejy53/GenClaw"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/yejy53/GenClaw/stargazers"><img src="https://img.shields.io/github/stars/yejy53/GenClaw?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://huggingface.co/papers/2605.30248"><img src="https://img.shields.io/badge/HuggingFace-Resource-FFD21E?style=flat-square&amp;logo=huggingface&amp;logoColor=000" alt="HuggingFace"/></a><br/>
        <sub><b>Keywords:</b> <code>SVG / HTML / Three.js</code> · <code>Code-as-Brush</code> · <code>Agentic T2I</code> · <code>Layered Editing</code></sub><br/><br/>
        Pioneers the &#x27;Conceptualize → Sketch with Code → Color&#x27; agentic image generation workflow that turns executable code into an LLM&#x27;s digital paintbrush. Instead of repeatedly rewriting prompts for black-box pixel generators, GenClaw searches/reasons for grounded facts, writes executable SVG, HTML/CSS, or Three.js sketches to lock object counts, typography, and 3D physics, and invokes image models to render rich textures and photorealism.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2605.30611"><img src="assets/teasers/crafter.jpg" width="480" alt="crafter"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2605.30611"><b>Crafter: A Multi-Agent Harness for Editable Scientific Figure Generation from Diverse Inputs</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.05</code> <a href="https://arxiv.org/abs/2605.30611"><img src="https://img.shields.io/badge/arXiv-2605.30611-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/HaozheZhao/Crafter"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/HaozheZhao/Crafter/stargazers"><img src="https://img.shields.io/github/stars/HaozheZhao/Crafter?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a><br/>
        <sub><b>Keywords:</b> <code>SVG</code> · <code>Multi-Agent Harness</code> · <code>Scientific Figures</code> · <code>Hybrid Vectorization</code></sub><br/><br/>
        Orchestrates a multi-agent workflow that bridges expressive raster figure synthesis and coordinate-faithful editable SVG code. Specialized planning, rendering, and vectorization agents iteratively decompose generated scientific illustrations into clean, independently editable vector primitives, icons, and text boxes.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2604.09691"><img src="assets/teasers/cage_diagram.jpg" width="480" alt="cage_diagram"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2604.09691"><b>CAGE: Bridging the Accuracy-Aesthetics Gap in Educational Diagrams via Code-Anchored Generative Enhancement</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.04</code> <a href="https://arxiv.org/abs/2604.09691"><img src="https://img.shields.io/badge/arXiv-2604.09691-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a><br/>
        <sub><b>Keywords:</b> <code>Code-Anchored Layout</code> · <code>Educational Diagrams</code> · <code>Hybrid Enhancement</code> · <code>Typography</code></sub><br/><br/>
        Resolves the trade-off between structural accuracy in pure code diagrams and visual appeal in pixel diffusion models. Anchors geometric relations, arrows, and exact scientific labels in executable graphics code while applying generative visual enhancement for rich educational illustrations.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2603.08652"><img src="assets/teasers/coco.jpg" width="480" alt="coco"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2603.08652"><b>CoCo: Code as CoT for Text-to-Image Preview and Rare Concept Generation</b></a><br/>
        <img src="https://img.shields.io/badge/ECCV%202026-4F46E5?style=flat-square" alt="ECCV 2026"/> <code>2026.03</code> <a href="https://arxiv.org/abs/2603.08652"><img src="https://img.shields.io/badge/arXiv-2603.08652-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/micky-li-hd/CoCo"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/micky-li-hd/CoCo/stargazers"><img src="https://img.shields.io/github/stars/micky-li-hd/CoCo?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a><br/>
        <sub><b>Keywords:</b> <code>Python / Matplotlib</code> · <code>Code-as-CoT</code> · <code>Unified MLLM</code> · <code>Draft-to-Image</code></sub><br/><br/>
        Formulates executable code as verifiable Chain-of-Thought (Code-as-CoT) inside unified multimodal models. Given a complex or rare-concept prompt, CoCo writes Python/Matplotlib code executed in a sandbox to render a structural draft image, verifies semantic alignment, and refines the draft into a high-fidelity final image, boosting StructT2IBench by +68.8%.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2602.14443"><img src="assets/teasers/vec2pix.jpg" width="480" alt="vec2pix"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2602.14443"><b>Controlling Your Image via Simplified Vector Graphics</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.02</code> <a href="https://arxiv.org/abs/2602.14443"><img src="https://img.shields.io/badge/arXiv-2602.14443-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://guolanqing.github.io/Vec2Pix/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>Keywords:</b> <code>Hierarchical SVG</code> · <code>Vector-to-Pixel</code> · <code>Element-Level Control</code> · <code>Controllable Editing</code></sub><br/><br/>
        Establishes element-level controllable image generation and editing bridged by hierarchical simplified vector graphics (Vec2Pix). Parses scenes into semantic-aligned vector layers so users or agents can directly manipulate shapes, colors, and objects in vector space and seamlessly translate edits into photorealistic raster outputs.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2602.03828"><img src="assets/teasers/autofigure.jpg" width="480" alt="autofigure"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2602.03828"><b>AutoFigure &amp; AutoFigure-Edit: Generating and Refining Publication-Ready Editable Scientific Illustrations</b></a><br/>
        <img src="https://img.shields.io/badge/ICLR%202026-0D9488?style=flat-square" alt="ICLR 2026"/> <code>2026.02</code> <a href="https://arxiv.org/abs/2602.03828"><img src="https://img.shields.io/badge/arXiv-2602.03828-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/ResearAI/AutoFigure-Edit"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/ResearAI/AutoFigure-Edit/stargazers"><img src="https://img.shields.io/github/stars/ResearAI/AutoFigure-Edit?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a><br/>
        <sub><b>Keywords:</b> <code>SVG / mxGraph XML</code> · <code>Paper-to-Figure</code> · <code>SAM3 Decomposition</code> · <code>OCR Refinement</code></sub><br/><br/>
        Automates publication-ready scientific figure creation from long-form methodology text via dual-agent layout planning, symbolic SVG / draw.io XML templating, and SAM3-based icon extraction. Delivers cleanly layered vector diagrams where text, connectors, and modular visual icons remain losslessly editable.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2411.16602"><img src="assets/teasers/chat2svg.jpg" width="480" alt="chat2svg"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2411.16602"><b>Chat2SVG: Vector Graphics Generation with Large Language Models and Image Diffusion Models</b></a><br/>
        <img src="https://img.shields.io/badge/CVPR%202025-2563EB?style=flat-square" alt="CVPR 2025"/> <code>2024.11</code> <a href="https://arxiv.org/abs/2411.16602"><img src="https://img.shields.io/badge/arXiv-2411.16602-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/kingnobro/chat2svg"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/kingnobro/chat2svg/stargazers"><img src="https://img.shields.io/github/stars/kingnobro/chat2svg?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://chat2svg.github.io/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>Keywords:</b> <code>SVG</code> · <code>LLM + Diffusion</code> · <code>Geometric Primitives</code> · <code>Path Refinement</code></sub><br/><br/>
        Combines the structural semantics of LLMs with the visual priors of image diffusion models in a two-stage hybrid pipeline. An LLM first synthesizes a semantically organized SVG template from basic geometric primitives, which is then enhanced by diffusion-guided detail synthesis and dual-stage path optimization.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2305.15328"><img src="assets/teasers/vpgen.jpg" width="480" alt="vpgen"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2305.15328"><b>Visual Programming for Text-to-Image Generation and Evaluation</b></a><br/>
        <img src="https://img.shields.io/badge/NeurIPS%202023-7C3AED?style=flat-square" alt="NeurIPS 2023"/> <code>2023.05</code> <a href="https://arxiv.org/abs/2305.15328"><img src="https://img.shields.io/badge/arXiv-2305.15328-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/aszala/VPGen"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/aszala/VPGen/stargazers"><img src="https://img.shields.io/github/stars/aszala/VPGen?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://vp-gen.github.io/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>Keywords:</b> <code>Visual Programs</code> · <code>Layout-to-Image</code> · <code>Interpretable T2I</code> · <code>VPEval</code></sub><br/><br/>
        An early milestone decomposing text-to-image synthesis into interpretable visual programs (VPGen) for object/count/spatial layout planning followed by layout-grounded gligen/diffusion rendering, paired with VPEval for skill-specific programmatic evaluation via executable visual modules.
      </td>
    </tr>
  </tbody>
</table>

<p align="right"><a href="#toc">↑ Back to Top</a></p>

<a id="paradigm-2"></a>

### ⚡ II. Pure Programmatic Synthesis & Coding Agents as Drawers (11)

> Language models and coding agents directly synthesize self-contained drawing programs (`JavaScript / Canvas 2D`, `WebGL`, `SVG`, `p5.js`, `Python`, `Stroke DSLs`) executed by deterministic renderers, scaling visual generation through coding capability, SFT distillation, and reinforcement learning.

<table>
  <thead>
    <tr>
      <th width="52%" align="center">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Preview&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</th>
      <th width="48%" align="left">Paper, Resources &amp; Brief Introduction</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2612.14575"><img src="assets/teasers/code_native_vi.jpg" width="480" alt="code_native_vi"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2612.14575"><b>Code-Native Visual Intelligence</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.12</code> <a href="https://arxiv.org/abs/2612.14575"><img src="https://img.shields.io/badge/arXiv-2612.14575-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/River-Zhang/cvi-base-harness"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/River-Zhang/cvi-base-harness/stargazers"><img src="https://img.shields.io/github/stars/River-Zhang/cvi-base-harness?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://river-zhang.github.io/code-native-visual-intelligence/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>Keywords:</b> <code>Standalone Python / NumPy</code> · <code>Fixed Canvas Harness</code> · <code>420 Tasks / 9 Domains</code> · <code>Expressiveness vs Reasoning</code></sub><br/><br/>
        Evaluates whether multimodal LLMs can express visual predictions directly by writing standalone Python/NumPy canvas-drawing programs without invoking external vision models across 420 tasks spanning 9 vision categories. Crucially decouples &#x27;whether the programmatic canvas can express the target&#x27; (via ground-truth oracle reference programs) from &#x27;whether the model can infer what to draw&#x27;.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2612.02434"><img src="assets/teasers/pictor.jpg" width="480" alt="pictor"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2612.02434"><b>Code-based Image Generation: Benchmarking, Baselines, and Improved Rewards (Pictor-27B)</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.12</code> <a href="https://arxiv.org/abs/2612.02434"><img src="https://img.shields.io/badge/arXiv-2612.02434-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://codeimagegen.github.io/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a> <a href="https://huggingface.co/CodeImageGen/Pictor-27B"><img src="https://img.shields.io/badge/HuggingFace-Resource-FFD21E?style=flat-square&amp;logo=huggingface&amp;logoColor=000" alt="HuggingFace"/></a><br/>
        <sub><b>Keywords:</b> <code>JavaScript / Canvas / SVG / WebGL</code> · <code>GRPO</code> · <code>Image+Program Reward</code> · <code>Pictor-27B</code></sub><br/><br/>
        Systematically benchmarks frontier and open-weight LLMs on Code-based Image Generation (CIG)—writing self-contained JavaScript programs (2D Canvas, WebGL, SVG, HTML/CSS) rendered in headless Chrome—and trains Pictor-27B via SFT distillation and GRPO. Introduces a joint Image+Program Reward (IPR) that lets the judge verify programmatic intent against visible rendered pixels while preventing dead-code reward hacking.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2610.20538"><img src="assets/teasers/prismacoder.jpg" width="480" alt="prismacoder"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2610.20538"><b>PrismaCoder: Pushing the Boundaries of Open Multimodal Code Intelligence through Decomposed Rubric Synthesis</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.10</code> <a href="https://arxiv.org/abs/2610.20538"><img src="https://img.shields.io/badge/arXiv-2610.20538-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/QiushiSun/PrismaCoder"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/QiushiSun/PrismaCoder/stargazers"><img src="https://img.shields.io/github/stars/QiushiSun/PrismaCoder?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://qiushisun.github.io/PrismaCoder-Home/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>Keywords:</b> <code>Multimodal Visual Code</code> · <code>Rubric Synthesis</code> · <code>HTML / SVG / Plots</code> · <code>Open Foundation</code></sub><br/><br/>
        Advances open-weight multimodal visual-code models through decomposed rubric synthesis, breaking down complex visual and functional requirements into fine-grained verifiable criteria for data curation and training across webpages, vector graphics, and scientific visualizations.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2610.19025"><img src="assets/teasers/agentdrawbench.jpg" width="480" alt="agentdrawbench"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2610.19025"><b>How Far Can Coding Agents Go in Visual Generation? (AgentDrawBench)</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.10</code> <a href="https://arxiv.org/abs/2610.19025"><img src="https://img.shields.io/badge/arXiv-2610.19025-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://hengguangzhou.github.io/0shotdrawer/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>Keywords:</b> <code>Canvas 2D / SVG / Blender</code> · <code>Zero-Shot Drawers</code> · <code>Visual LoT</code> · <code>AgentDrawBench</code></sub><br/><br/>
        Investigates general-purpose coding agents as zero-shot drawers across seven harnesses (Pixel, Shapes, Canvas 2D, SVG, JS Paint GUI, Blender Cycles, and Stroke workflows) on the 200-prompt AgentDrawBench. Reveals 92% win rates on symbolic/design tasks, demonstrates reconstructed SVG as an external visual language-of-thought for VQA, and uncovers shared internal scene imagery across independent pixel and multi-harness probes.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2609.34309"><img src="assets/teasers/maliang_harness.jpg" width="480" alt="maliang_harness"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2609.34309"><b>MaLiang-Harness: A Programmable Path to Image and Video Generation</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.09</code> <a href="https://arxiv.org/abs/2609.34309"><img src="https://img.shields.io/badge/arXiv-2609.34309-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/gulucaptain/MaLiang-Harness"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/gulucaptain/MaLiang-Harness/stargazers"><img src="https://img.shields.io/github/stars/gulucaptain/MaLiang-Harness?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a><br/>
        <sub><b>Keywords:</b> <code>Canvas / SVG / Three.js</code> · <code>Persistent Harness</code> · <code>Program-to-Visual Gap</code> · <code>Revision Loop</code></sub><br/><br/>
        Identifies the Program-to-Visual (P2V) gap—where runnable code still violates visual composition or appearance—and builds MaLiang-Harness with Persistent Executable Generation (PEG), Traceable Generation Process (TGP), and Revision-aware Editing &amp; Verification (REV) across Canvas, SVG, Scene2d, and Three.js.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2601.17027"><img src="assets/teasers/scigenbench.jpg" width="480" alt="scigenbench"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2601.17027"><b>Scientific Image Synthesis: Benchmarking, Methodologies, and Downstream Utility (ImgCoder)</b></a><br/>
        <img src="https://img.shields.io/badge/ECCV%202026-4F46E5?style=flat-square" alt="ECCV 2026"/> <code>2026.01</code> <a href="https://arxiv.org/abs/2601.17027"><img src="https://img.shields.io/badge/arXiv-2601.17027-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/SciGenBench/SciGenBench"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/SciGenBench/SciGenBench/stargazers"><img src="https://img.shields.io/github/stars/SciGenBench/SciGenBench?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://scigenbench.github.io/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>Keywords:</b> <code>Python Graphics</code> · <code>ImgCoder</code> · <code>SciGenBench</code> · <code>Verifiable Synthesis</code></sub><br/><br/>
        Introduces SciGenBench and the ImgCoder framework, decoupling scientific comprehension and layout planning from deterministic Python code execution to synthesize logically rigorous, factually verifiable scientific images.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2511.00391"><img src="assets/teasers/vincicoder.jpg" width="480" alt="vincicoder"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2511.00391"><b>VinciCoder: Unifying Multimodal Code Generation via Coarse-to-fine Visual Reinforcement Learning</b></a><br/>
        <img src="https://img.shields.io/badge/EMNLP%202026-EA580C?style=flat-square" alt="EMNLP 2026"/> <code>2025.11</code> <a href="https://arxiv.org/abs/2511.00391"><img src="https://img.shields.io/badge/arXiv-2511.00391-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/DocTron-hub/VinciCoder"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/DocTron-hub/VinciCoder/stargazers"><img src="https://img.shields.io/github/stars/DocTron-hub/VinciCoder?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a><br/>
        <sub><b>Keywords:</b> <code>Multimodal Code</code> · <code>Coarse-to-Fine Visual RL</code> · <code>SVG / Web / Charts</code> · <code>Self-Refinement</code></sub><br/><br/>
        Unifies multimodal visual-program generation across vector graphics, charts, and web UIs through a two-stage coarse-to-fine reinforcement learning recipe that aligns syntactic code validity with rendered fine-grained visual fidelity.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2510.23538"><img src="assets/teasers/januscoder.jpg" width="480" alt="januscoder"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2510.23538"><b>JanusCoder: Towards a Foundational Visual-Programmatic Interface for Code Intelligence</b></a><br/>
        <img src="https://img.shields.io/badge/ICLR%202026-0D9488?style=flat-square" alt="ICLR 2026"/> <code>2025.10</code> <a href="https://arxiv.org/abs/2510.23538"><img src="https://img.shields.io/badge/arXiv-2510.23538-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/InternLM/JanusCoder"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/InternLM/JanusCoder/stargazers"><img src="https://img.shields.io/github/stars/InternLM/JanusCoder?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://huggingface.co/collections/internlm/januscoder"><img src="https://img.shields.io/badge/HuggingFace-Resource-FFD21E?style=flat-square&amp;logo=huggingface&amp;logoColor=000" alt="HuggingFace"/></a><br/>
        <sub><b>Keywords:</b> <code>Visual-Programmatic Foundation</code> · <code>JanusCode-800K</code> · <code>UI / Charts / Animation</code> · <code>Open Weights</code></sub><br/><br/>
        Establishes a foundational visual-programmatic model suite (JanusCoder-8B/14B and JanusCoderV-7B/8B) backed by a synthesis toolkit and the JanusCode-800K corpus, bridging text-to-visual-code generation, visual-driven code editing, and interactive theorem/UI artifacts.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2509.05208"><img src="assets/teasers/sgp_genbench.jpg" width="480" alt="sgp_genbench"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2509.05208"><b>Symbolic Graphics Programming with Large Language Models (SGP-GenBench &amp; SGP-RL)</b></a><br/>
        <img src="https://img.shields.io/badge/TMLR%202026-059669?style=flat-square" alt="TMLR 2026"/> <code>2025.09</code> <a href="https://arxiv.org/abs/2509.05208"><img src="https://img.shields.io/badge/arXiv-2509.05208-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/Sphere-AI-Lab/SGP-RL"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/Sphere-AI-Lab/SGP-RL/stargazers"><img src="https://img.shields.io/github/stars/Sphere-AI-Lab/SGP-RL?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://spherelab.ai/SGP-Gen/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>Keywords:</b> <code>Symbolic Graphics</code> · <code>SVG</code> · <code>RLVR</code> · <code>SigLIP + DINO Rewards</code></sub><br/><br/>
        Studies text-to-symbolic-graphics-program synthesis via SGP-GenBench (object fidelity, scene fidelity, attribute binding, spatial relations, numeracy) and trains open LLMs with verifiable renderable-format gates plus cross-modal SigLIP/DINO rewards to rival frontier proprietary models.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2508.09945"><img src="assets/teasers/viscodex.jpg" width="480" alt="viscodex"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2508.09945"><b>VisCodex: Unified Multimodal Code Generation via Merging Vision and Coding Models</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202025-64748B?style=flat-square" alt="arXiv 2025"/> <code>2025.08</code> <a href="https://arxiv.org/abs/2508.09945"><img src="https://img.shields.io/badge/arXiv-2508.09945-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/JackLingjie/VisCodex"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/JackLingjie/VisCodex/stargazers"><img src="https://img.shields.io/github/stars/JackLingjie/VisCodex?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a><br/>
        <sub><b>Keywords:</b> <code>Model Merging</code> · <code>Multimodal Coding</code> · <code>Rendered Artifacts</code> · <code>Instruction Tuning</code></sub><br/><br/>
        Merges strong coding backbones with vision-language models in parameter space and fine-tunes on diverse rendered visual-code artifacts, unlocking strong visual generation and code reconstruction without sacrificing core programming skill.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2411.17673"><img src="assets/teasers/sketchagent.jpg" width="480" alt="sketchagent"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2411.17673"><b>SketchAgent: Language-Driven Sequential Sketch Generation</b></a><br/>
        <img src="https://img.shields.io/badge/CVPR%202025-2563EB?style=flat-square" alt="CVPR 2025"/> <code>2024.11</code> <a href="https://arxiv.org/abs/2411.17673"><img src="https://img.shields.io/badge/arXiv-2411.17673-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/yael-vinker/sketchagent"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/yael-vinker/sketchagent/stargazers"><img src="https://img.shields.io/github/stars/yael-vinker/sketchagent?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://yael-vinker.github.io/sketch_agent/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>Keywords:</b> <code>Sequential Stroke DSL</code> · <code>In-Context Sketching</code> · <code>Interactive Editing</code> · <code>Training-Free</code></sub><br/><br/>
        Teaches off-the-shelf multimodal LLMs an intuitive coordinate-based sketching language via in-context learning, enabling sequential stroke-by-stroke vector drawing, multi-turn conversational refinement, and human-AI collaborative sketching.
      </td>
    </tr>
  </tbody>
</table>

<p align="right"><a href="#toc">↑ Back to Top</a></p>

<a id="paradigm-3"></a>

### 🎨 III. Vector Graphics & SVG Code Generation (17)

> Autoregressive LLMs/VLMs, compact coordinate tokenizers, structured 'Drawing-with-Thought' reasoning-RL models, and neural/diffusion vector frameworks that generate resolution-independent, human-editable SVG programs.

<table>
  <thead>
    <tr>
      <th width="52%" align="center">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Preview&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</th>
      <th width="48%" align="left">Paper, Resources &amp; Brief Introduction</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2612.15631"><img src="assets/teasers/qwen_svg.jpg" width="480" alt="qwen_svg"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2612.15631"><b>Qwen-SVG: Unified Vision-Language-Audio Generation via Pure Code Representation</b></a><br/>
        <img src="https://img.shields.io/badge/Tech%20Report%202026-0284C7?style=flat-square" alt="Tech Report 2026"/> <code>2026.12</code> <a href="https://arxiv.org/abs/2612.15631"><img src="https://img.shields.io/badge/arXiv-2612.15631-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/QwenLM/Qwen-SVG"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/QwenLM/Qwen-SVG/stargazers"><img src="https://img.shields.io/github/stars/QwenLM/Qwen-SVG?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a><br/>
        <sub><b>Keywords:</b> <code>Pure Code Representation</code> · <code>SVG + CSS Motion + MDCT Audio</code> · <code>Multilingual Calligraphy</code> · <code>Unified Multimodal</code></sub><br/><br/>
        Unifies vision, language, motion, and audio synthesis into a single pure-code SVG document representation: CodeLanguage (editable <code>&amp;lt;text&amp;gt;</code> typesetting and calligraphic <code>&amp;lt;path&amp;gt;</code> contours), CodeImage (paths and lighting gradients), CodeVideo (CSS/SVG keyframe motion), and CodeAudio (quantized MDCT coefficients decoded into waveforms via inline browser JavaScript).
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2609.25270"><img src="assets/teasers/ruler_svg.jpg" width="480" alt="ruler_svg"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2609.25270"><b>RULER: Instance-aware Rubric Rewards for SVG Generation</b></a><br/>
        <img src="https://img.shields.io/badge/EMNLP%20Findings%202026-EA580C?style=flat-square" alt="EMNLP Findings 2026"/> <code>2026.09</code> <a href="https://arxiv.org/abs/2609.25270"><img src="https://img.shields.io/badge/arXiv-2609.25270-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/HangyuRan/RULER"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/HangyuRan/RULER/stargazers"><img src="https://img.shields.io/github/stars/HangyuRan/RULER?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://hangyuran.github.io/RULER/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>Keywords:</b> <code>SVG</code> · <code>Instance-Aware Rubrics</code> · <code>Reinforcement Learning</code> · <code>Fine-Grained Alignment</code></sub><br/><br/>
        Replaces coarse global similarity scores with instance-specific visual rubrics tailored to each prompt&#x27;s objects, attributes, and spatial constraints, providing dense, reliable reward signals for reinforcement learning of text-to-SVG models.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2609.14657"><img src="assets/teasers/comp_svg.jpg" width="480" alt="comp_svg"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2609.14657"><b>Compositional SVG Generation via VLM-Driven Hierarchical Semantic Parsing</b></a><br/>
        <img src="https://img.shields.io/badge/EMNLP%202026-EA580C?style=flat-square" alt="EMNLP 2026"/> <code>2026.09</code> <a href="https://arxiv.org/abs/2609.14657"><img src="https://img.shields.io/badge/arXiv-2609.14657-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a><br/>
        <sub><b>Keywords:</b> <code>Compositional SVG</code> · <code>Hierarchical Parsing</code> · <code>Semantic Grouping</code> · <code>Editable Parts</code></sub><br/><br/>
        Decomposes complex scene prompts into hierarchical part trees before synthesizing and assembling grouped <code>&amp;lt;g&amp;gt;</code> SVG components, preventing flat-path entanglement and preserving semantic part-level editability.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2604.20730"><img src="assets/teasers/render_in_the_loop.jpg" width="480" alt="render_in_the_loop"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2604.20730"><b>Render-in-the-Loop: Vector Graphics Generation via Visual Self-Feedback</b></a><br/>
        <img src="https://img.shields.io/badge/ECCV%202026-4F46E5?style=flat-square" alt="ECCV 2026"/> <code>2026.04</code> <a href="https://arxiv.org/abs/2604.20730"><img src="https://img.shields.io/badge/arXiv-2604.20730-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a><br/>
        <sub><b>Keywords:</b> <code>SVG</code> · <code>Render-in-the-Loop</code> · <code>Visual Self-Feedback</code> · <code>Incremental Canvas</code></sub><br/><br/>
        Interleaves autoregressive SVG code synthesis with intermediate canvas rasterizations during both training and inference, allowing the generator to observe partial renders on the fly and prevent occlusion and coordinate drift.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2604.05072"><img src="assets/teasers/hivg.jpg" width="480" alt="hivg"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2604.05072"><b>Hierarchical SVG Tokenization: Learning Compact Visual Programs for Scalable Vector Graphics Modeling (HiVG)</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.04</code> <a href="https://arxiv.org/abs/2604.05072"><img src="https://img.shields.io/badge/arXiv-2604.05072-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/ximinng/HiVG"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/ximinng/HiVG/stargazers"><img src="https://img.shields.io/github/stars/ximinng/HiVG?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://hy-hivg.github.io/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>Keywords:</b> <code>Hierarchical SVG Tokens</code> · <code>Compact Programs</code> · <code>Geometry-Aware</code> · <code>Long-Horizon SVG</code></sub><br/><br/>
        Addresses sequence-length explosion in complex vector graphics by introducing geometry-aware hierarchical SVG tokenization, compressing verbose XML path commands into compact, semantically structured visual tokens.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2603.09312"><img src="assets/teasers/introsvg.jpg" width="480" alt="introsvg"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2603.09312"><b>IntroSVG: Learning from Rendering Feedback for Text-to-SVG Generation via an Introspective Generator–Critic Framework</b></a><br/>
        <img src="https://img.shields.io/badge/CVPR%202026-2563EB?style=flat-square" alt="CVPR 2026"/> <code>2026.03</code> <a href="https://arxiv.org/abs/2603.09312"><img src="https://img.shields.io/badge/arXiv-2603.09312-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/gitcat-404/IntroSVG"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/gitcat-404/IntroSVG/stargazers"><img src="https://img.shields.io/github/stars/gitcat-404/IntroSVG?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://gitcat-404.github.io/IntroSVGProject/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>Keywords:</b> <code>Text-to-SVG</code> · <code>Generator-Critic</code> · <code>DPO</code> · <code>Introspective Loop</code></sub><br/><br/>
        Trains a single unified VLM to alternate between SVG Generator and Visual Critic roles via SFT on direct/critique/correction trajectories followed by DPO, enabling closed-loop &#x27;draft → render → critique → revise&#x27; inference.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2512.10894"><img src="assets/teasers/duetsvg.jpg" width="480" alt="duetsvg"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2512.10894"><b>DuetSVG: Unified Multimodal SVG Generation with Internal Visual Guidance</b></a><br/>
        <img src="https://img.shields.io/badge/CVPR%202026-2563EB?style=flat-square" alt="CVPR 2026"/> <code>2025.12</code> <a href="https://arxiv.org/abs/2512.10894"><img src="https://img.shields.io/badge/arXiv-2512.10894-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://intchous.github.io/DuetSVG-site"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>Keywords:</b> <code>Image + SVG Tokens</code> · <code>Internal Visual Guidance</code> · <code>Test-Time Scaling</code> · <code>SVG Editing</code></sub><br/><br/>
        Jointly generates discrete image tokens and SVG code tokens end-to-end within a single multimodal model, leveraging the model&#x27;s own predicted visual tokens as internal guidance and test-time scaling across text-to-SVG, image-to-SVG, and semantic SVG editing.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2510.22684"><img src="assets/teasers/robosvg.jpg" width="480" alt="robosvg"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2510.22684"><b>RoboSVG: A Unified Framework for Interactive SVG Generation with Multi-modal Guidance</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202025-64748B?style=flat-square" alt="arXiv 2025"/> <code>2025.10</code> <a href="https://arxiv.org/abs/2510.22684"><img src="https://img.shields.io/badge/arXiv-2510.22684-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a><br/>
        <sub><b>Keywords:</b> <code>Interactive SVG</code> · <code>Multimodal Guidance</code> · <code>SVG Completion</code> · <code>Coordinate Control</code></sub><br/><br/>
        Unifies text-guided, image-guided, and partial-canvas interactive SVG generation by conditioning on combined textual, visual, and numerical bounding-box guidance.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2510.11341"><img src="assets/teasers/internsvg.jpg" width="480" alt="internsvg"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2510.11341"><b>InternSVG: Towards Unified SVG Tasks with Multimodal Large Language Models</b></a><br/>
        <img src="https://img.shields.io/badge/ICLR%202026-0D9488?style=flat-square" alt="ICLR 2026"/> <code>2025.10</code> <a href="https://arxiv.org/abs/2510.11341"><img src="https://img.shields.io/badge/arXiv-2510.11341-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/hmwang2002/InternSVG"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/hmwang2002/InternSVG/stargazers"><img src="https://img.shields.io/github/stars/hmwang2002/InternSVG?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://hmwang2002.github.io/release/internsvg/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>Keywords:</b> <code>Unified SVG MLLM</code> · <code>Static &amp; Animated SVG</code> · <code>SAgoge Dataset</code> · <code>SArena Benchmark</code></sub><br/><br/>
        Introduces the InternSVG data-benchmark-model suite—featuring SAgoge (covering icons, long-sequence illustrations, scientific diagrams, and SVG animations), SArena, and an SVG-tokenized MLLM trained progressively for unified SVG understanding, editing, and generation.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2509.24299"><img src="assets/teasers/svgthinker.jpg" width="480" alt="svgthinker"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2509.24299"><b>SVGThinker: Instruction-Aligned and Reasoning-Driven Text-to-SVG Generation</b></a><br/>
        <img src="https://img.shields.io/badge/ACM%20MM%202025-D97706?style=flat-square" alt="ACM MM 2025"/> <code>2025.09</code> <a href="https://arxiv.org/abs/2509.24299"><img src="https://img.shields.io/badge/arXiv-2509.24299-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a><br/>
        <sub><b>Keywords:</b> <code>Text-to-SVG</code> · <code>Stepwise Reasoning</code> · <code>Incremental Rendering</code> · <code>Instruction Alignment</code></sub><br/><br/>
        Aligns chain-of-thought design reasoning with the sequential painter&#x27;s-algorithm order of SVG primitive construction, improving compositional coherence and layer ordering.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2508.09168"><img src="assets/teasers/svgen.jpg" width="480" alt="svgen"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2508.09168"><b>SVGen: Interpretable Vector Graphics Generation with Large Language Models</b></a><br/>
        <img src="https://img.shields.io/badge/ACM%20MM%202025-D97706?style=flat-square" alt="ACM MM 2025"/> <code>2025.08</code> <a href="https://arxiv.org/abs/2508.09168"><img src="https://img.shields.io/badge/arXiv-2508.09168-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/gitcat-404/SVGen"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/gitcat-404/SVGen/stargazers"><img src="https://img.shields.io/github/stars/gitcat-404/SVGen?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a><br/>
        <sub><b>Keywords:</b> <code>SVG-1M Dataset</code> · <code>Curriculum Learning</code> · <code>CoT + RL</code> · <code>Interpretable SVG</code></sub><br/><br/>
        Constructs the 1-million-pair SVG-1M dataset and trains an end-to-end code LLM with curriculum learning, chain-of-thought planning, and reinforcement learning to synthesize clean, human-interpretable SVG code from text.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2505.24499"><img src="assets/teasers/reasonsvg.jpg" width="480" alt="reasonsvg"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2505.24499"><b>Reason-SVG: Enhancing Structured Reasoning for Vector Graphics Generation with Reinforcement Learning</b></a><br/>
        <img src="https://img.shields.io/badge/CVPR%202026-2563EB?style=flat-square" alt="CVPR 2026"/> <code>2025.05</code> <a href="https://arxiv.org/abs/2505.24499"><img src="https://img.shields.io/badge/arXiv-2505.24499-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://ximinng.github.io/ReasonSVGProject/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>Keywords:</b> <code>Drawing-with-Thought</code> · <code>GRPO</code> · <code>Hybrid Visual Reward</code> · <code>SVGX-DwT-10k</code></sub><br/><br/>
        Pioneers the &#x27;Drawing-with-Thought&#x27; (DwT) paradigm where the model emits explicit structural design rationales before SVG code, optimized via SFT on SVGX-DwT-10k and GRPO with a hybrid validity, semantic, and aesthetic reward.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2504.06263"><img src="assets/teasers/omnisvg.jpg" width="480" alt="omnisvg"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2504.06263"><b>OmniSVG: A Unified Scalable Vector Graphics Generation Model</b></a><br/>
        <img src="https://img.shields.io/badge/NeurIPS%202025-7C3AED?style=flat-square" alt="NeurIPS 2025"/> <code>2025.04</code> <a href="https://arxiv.org/abs/2504.06263"><img src="https://img.shields.io/badge/arXiv-2504.06263-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/OmniSVG/OmniSVG"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/OmniSVG/OmniSVG/stargazers"><img src="https://img.shields.io/github/stars/OmniSVG/OmniSVG?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://omnisvg.github.io/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a> <a href="https://huggingface.co/OmniSVG"><img src="https://img.shields.io/badge/HuggingFace-Resource-FFD21E?style=flat-square&amp;logo=huggingface&amp;logoColor=000" alt="HuggingFace"/></a><br/>
        <sub><b>Keywords:</b> <code>Parameterized SVG Tokens</code> · <code>VLM Backbone</code> · <code>MMSVG-2M</code> · <code>Icons to Illustrations</code></sub><br/><br/>
        Parameterizes SVG commands and coordinates into compact discrete tokens on top of a pretrained VLM (Qwen2.5-VL) and releases MMSVG-2M (2M annotated assets), scaling end-to-end multimodal SVG generation from simple icons to intricate color illustrations and characters.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2501.03992"><img src="assets/teasers/neuralsvg.jpg" width="480" alt="neuralsvg"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2501.03992"><b>NeuralSVG: An Implicit Representation for Text-to-Vector Generation</b></a><br/>
        <img src="https://img.shields.io/badge/ICCV%202025-1D4ED8?style=flat-square" alt="ICCV 2025"/> <code>2025.01</code> <a href="https://arxiv.org/abs/2501.03992"><img src="https://img.shields.io/badge/arXiv-2501.03992-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/SagiPolaczek/NeuralSVG"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/SagiPolaczek/NeuralSVG/stargazers"><img src="https://img.shields.io/github/stars/SagiPolaczek/NeuralSVG?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://sagipolaczek.github.io/NeuralSVG/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>Keywords:</b> <code>Implicit Neural SVG</code> · <code>SDS Optimization</code> · <code>Ordered Layers</code> · <code>Aspect-Ratio Control</code></sub><br/><br/>
        Encodes an entire vector scene in the weights of a compact MLP conditioned on layer index via Score Distillation Sampling and dropout regularization, supporting inference-time control over layer hierarchy, color palette, and canvas aspect ratio.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2412.11102"><img src="assets/teasers/llm4svg.jpg" width="480" alt="llm4svg"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2412.11102"><b>LLM4SVG: Empowering LLMs to Understand and Generate Complex Vector Graphics</b></a><br/>
        <img src="https://img.shields.io/badge/CVPR%202025-2563EB?style=flat-square" alt="CVPR 2025"/> <code>2024.12</code> <a href="https://arxiv.org/abs/2412.11102"><img src="https://img.shields.io/badge/arXiv-2412.11102-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/ximinng/LLM4SVG"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/ximinng/LLM4SVG/stargazers"><img src="https://img.shields.io/github/stars/ximinng/LLM4SVG?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://ximinng.github.io/LLM4SVGProject/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>Keywords:</b> <code>Semantic SVG Tokens</code> · <code>SVGX-SFT-580K</code> · <code>SVG Understanding &amp; Gen</code> · <code>Modular LLM</code></sub><br/><br/>
        Equips LLMs with 55 learnable semantic SVG tokens and geometric coordinate encoders trained on the 580K SVGX-SFT instruction dataset, bridging natural language semantics and structured vector primitive generation.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2411.17832"><img src="assets/teasers/svgdreamer.jpg" width="480" alt="svgdreamer"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2411.17832"><b>SVGDreamer &amp; SVGDreamer++: Advancing Editability and Diversity in Text-Guided SVG Generation</b></a><br/>
        <img src="https://img.shields.io/badge/CVPR%202024%20/%20TPAMI%202025-2563EB?style=flat-square" alt="CVPR 2024 / TPAMI 2025"/> <code>2024.11</code> <a href="https://arxiv.org/abs/2411.17832"><img src="https://img.shields.io/badge/arXiv-2411.17832-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/ximinng/SVGDreamer"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/ximinng/SVGDreamer/stargazers"><img src="https://img.shields.io/github/stars/ximinng/SVGDreamer?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://ximinng.github.io/SVGDreamer-project/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>Keywords:</b> <code>DiffVG Optimization</code> · <code>Semantic Component-Driven</code> · <code>Vectorized Particle VSD</code> · <code>6 Vector Styles</code></sub><br/><br/>
        Combines Semantic-driven Image Vectorization (SIVE) with Vectorized Particle-based Score Distillation across iconography, pixel art, sketch, and low-poly styles, yielding decoupled foreground/background editable vector paths with high visual richness.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2304.14400"><img src="assets/teasers/iconshop.jpg" width="480" alt="iconshop"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2304.14400"><b>IconShop: Text-Guided Vector Icon Synthesis with Autoregressive Transformers</b></a><br/>
        <img src="https://img.shields.io/badge/SIGGRAPH%20Asia%202023-DB2777?style=flat-square" alt="SIGGRAPH Asia 2023"/> <code>2023.04</code> <a href="https://arxiv.org/abs/2304.14400"><img src="https://img.shields.io/badge/arXiv-2304.14400-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/kingnobro/IconShop"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/kingnobro/IconShop/stargazers"><img src="https://img.shields.io/github/stars/kingnobro/IconShop?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://icon-shop.github.io/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>Keywords:</b> <code>Autoregressive SVG</code> · <code>Sequential Path Tokens</code> · <code>Text-to-Icon</code> · <code>Mask Infilling</code></sub><br/><br/>
        A foundational autoregressive Transformer method that serializes SVG path commands and text tokens into a single causal sequence, enabling fast, editable text-to-icon synthesis and region-masked icon editing.
      </td>
    </tr>
  </tbody>
</table>

<p align="right"><a href="#toc">↑ Back to Top</a></p>

<a id="paradigm-4"></a>

### 🔄 IV. Vision-to-Code & Inverse Graphics Reconstruction (12)

> Reconstructing raster images and videos into executable, locally editable programs (`SVG`, `HTML`, `Three.js`, `Blender`) via optical token compression, DINO/depth consistency reinforcement learning, and render-diff-revise loops.

<table>
  <thead>
    <tr>
      <th width="52%" align="center">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Preview&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</th>
      <th width="48%" align="left">Paper, Resources &amp; Brief Introduction</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://unlimited-svg.github.io/"><img src="assets/teasers/unlimited_svg.jpg" width="480" alt="unlimited_svg"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://unlimited-svg.github.io/"><b>Unlimited-SVG: Trace On — Projection of Visual Worlds into SVG-Anything</b></a><br/>
        <img src="https://img.shields.io/badge/Tech%20Release%202026-0EA5E9?style=flat-square" alt="Tech Release 2026"/> <code>2026.12</code> <a href="https://github.com/baidu/Unlimited-SVG"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/baidu/Unlimited-SVG/stargazers"><img src="https://img.shields.io/github/stars/baidu/Unlimited-SVG?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://unlimited-svg.github.io/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a> <a href="https://huggingface.co/baidu/Unlimited-SVG"><img src="https://img.shields.io/badge/HuggingFace-Resource-FFD21E?style=flat-square&amp;logo=huggingface&amp;logoColor=000" alt="HuggingFace"/></a><br/>
        <sub><b>Keywords:</b> <code>Image-to-SVG</code> · <code>1024 Optical Tokens</code> · <code>0.5B Active MoE</code> · <code>10K+ SVG Tokens</code></sub><br/><br/>
        Breaks the long-context bottleneck of high-resolution image-to-SVG reconstruction from both ends: built on DeepSeek-OCR&#x27;s optical encoder to compress a full 2048×2048 canvas into just 1,024 vision tokens while activating only ~0.5B MoE parameters per decoded token, sustaining real-time generation well past 10,000 editable SVG tokens.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2611.40817"><img src="assets/teasers/codingdino.jpg" width="480" alt="codingdino"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2611.40817"><b>CodingDINO: Learning to Represent What We See as Code with Agentic Reinforcement Learning</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.11</code> <a href="https://arxiv.org/abs/2611.40817"><img src="https://img.shields.io/badge/arXiv-2611.40817-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/Skywalker-yqz/CodingDINO"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/Skywalker-yqz/CodingDINO/stargazers"><img src="https://img.shields.io/github/stars/Skywalker-yqz/CodingDINO?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://skywalker-yqz.github.io/CodingDINO/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a> <a href="https://huggingface.co/Skywalker0410/CodingDINO"><img src="https://img.shields.io/badge/HuggingFace-Resource-FFD21E?style=flat-square&amp;logo=huggingface&amp;logoColor=000" alt="HuggingFace"/></a><br/>
        <sub><b>Keywords:</b> <code>SVG / HTML / Three.js / Blender</code> · <code>Agentic RL (GRPO)</code> · <code>DINO + Depth Consistency</code> · <code>2D / 3D / Video</code></sub><br/><br/>
        Extends DINO&#x27;s self-supervised view-consistency principle from float embeddings to executable programs across 2D, 3D, and video domains. Couples a unified execution-and-rendering harness (SVG, HTML, Three.js, Blender, animation) with multi-turn GRPO rewarded by frozen DINO features and relative depth; ranks #1 on 10/12 headline metrics while its single-pass variant retains 85.4% quality without rendering feedback.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2611.15941"><img src="assets/teasers/lang_svg.jpg" width="480" alt="lang_svg"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2611.15941"><b>Lang-SVG: Hierarchical Image Vectorization with Language Priors</b></a><br/>
        <img src="https://img.shields.io/badge/NeurIPS%202026-7C3AED?style=flat-square" alt="NeurIPS 2026"/> <code>2026.11</code> <a href="https://arxiv.org/abs/2611.15941"><img src="https://img.shields.io/badge/arXiv-2611.15941-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://xiliu8006.github.io/Lang-SVG/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>Keywords:</b> <code>Hierarchical SVG</code> · <code>Image Vectorization</code> · <code>Language Priors</code> · <code>Part-Level Editing</code></sub><br/><br/>
        Leverages vision-language semantic priors to vectorize raster images into a semantically labeled object-and-part SVG hierarchy, enabling intuitive group-level selection and artifact-free local editing.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2608.00548"><img src="assets/teasers/drawai.jpg" width="480" alt="drawai"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2608.00548"><b>DrawAI: Agentic Benchmark and Workflow for Making Raster Images Editable</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.08</code> <a href="https://arxiv.org/abs/2608.00548"><img src="https://img.shields.io/badge/arXiv-2608.00548-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/Renaissance-Mind/DrawAI"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/Renaissance-Mind/DrawAI/stargazers"><img src="https://img.shields.io/github/stars/Renaissance-Mind/DrawAI?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://drawai.renaissancemind.ai/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>Keywords:</b> <code>Raster-to-Editable</code> · <code>SVG / PPTX</code> · <code>Formulas &amp; Text Boxes</code> · <code>DrawAI-Bench</code></sub><br/><br/>
        Benchmarks and orchestrates agentic workflows that convert flattened raster slides, posters, and scientific figures back into fully editable SVG and PPTX documents with recoverable text boxes, LaTeX formulas, and cropped visual assets.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2607.27699"><img src="assets/teasers/refinesvg.jpg" width="480" alt="refinesvg"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2607.27699"><b>RefineSVG: Visual Feedback-Driven Reinforcement Learning for Image-to-SVG Generation</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.07</code> <a href="https://arxiv.org/abs/2607.27699"><img src="https://img.shields.io/badge/arXiv-2607.27699-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/liuxiaobo66/RefineSVG"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/liuxiaobo66/RefineSVG/stargazers"><img src="https://img.shields.io/github/stars/liuxiaobo66/RefineSVG?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a><br/>
        <sub><b>Keywords:</b> <code>Image-to-SVG</code> · <code>Diff-Map Feedback</code> · <code>52% Token Compression</code> · <code>Agentic RL</code></sub><br/><br/>
        Replaces open-loop image-to-SVG decoding with a closed-loop &#x27;render → residual Diff-Map → ReAct self-correction&#x27; pipeline, paired with a semantic SVG vocabulary that shrinks token length by over 52% and end-to-end RL alignment.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2606.31732"><img src="assets/teasers/unicoder.jpg" width="480" alt="unicoder"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2606.31732"><b>UniCoder: Unified Visual-to-Code Generation via Symbolic Rewards and Reference-Guided Code Optimization</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.06</code> <a href="https://arxiv.org/abs/2606.31732"><img src="https://img.shields.io/badge/arXiv-2606.31732-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/JimmyZhengyz/unicoder"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/JimmyZhengyz/unicoder/stargazers"><img src="https://img.shields.io/github/stars/JimmyZhengyz/unicoder?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a><br/>
        <sub><b>Keywords:</b> <code>Unified Visual-to-Code</code> · <code>Symbolic Rewards</code> · <code>SVG / Plots / HTML</code> · <code>RL Optimization</code></sub><br/><br/>
        Unifies visual-to-code synthesis across SVG vectorization, scientific plot replication, and webpage reconstruction using structural symbolic rewards combined with reference-guided policy optimization.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2603.24575"><img src="assets/teasers/vfig.jpg" width="480" alt="vfig"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2603.24575"><b>VFIG: Vectorizing Complex Figures in SVG with Vision-Language Models</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.03</code> <a href="https://arxiv.org/abs/2603.24575"><img src="https://img.shields.io/badge/arXiv-2603.24575-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/RAIVNLab/VFig"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/RAIVNLab/VFig/stargazers"><img src="https://img.shields.io/github/stars/RAIVNLab/VFig?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://vfig-proj.github.io/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>Keywords:</b> <code>Complex Figures to SVG</code> · <code>VFIG-Data &amp; VFIG-Bench</code> · <code>Editable Primitives</code> · <code>Structural Fidelity</code></sub><br/><br/>
        Introduces VFIG-Data and VFIG-Bench to train and evaluate VLMs on reconstructing intricate multi-component scientific diagrams as clean, primitive-based editable SVG programs rather than fragmented traced curves.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2601.11109"><img src="assets/teasers/vig_agent.jpg" width="480" alt="vig_agent"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2601.11109"><b>VIGA: Vision-as-Inverse-Graphics Agent via Interleaved Multimodal Reasoning</b></a><br/>
        <img src="https://img.shields.io/badge/ECCV%202026-4F46E5?style=flat-square" alt="ECCV 2026"/> <code>2026.01</code> <a href="https://arxiv.org/abs/2601.11109"><img src="https://img.shields.io/badge/arXiv-2601.11109-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/Fugtemypt123/VIGA"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/Fugtemypt123/VIGA/stargazers"><img src="https://img.shields.io/github/stars/Fugtemypt123/VIGA?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://fugtemypt123.github.io/VIGA-website/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>Keywords:</b> <code>Inverse Graphics Agent</code> · <code>Interleaved Reasoning</code> · <code>2D / 3D Scene Code</code> · <code>Render Verification</code></sub><br/><br/>
        Frames visual scene understanding and reconstruction as interleaved inverse-graphics reasoning, where an MLLM agent alternates between writing executable scene programs, rendering views, and visually inspecting discrepancies.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2511.02778"><img src="assets/teasers/vcode.jpg" width="480" alt="vcode"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2511.02778"><b>VCode: A Multimodal Coding Benchmark with SVG as Symbolic Visual Representation (VCoder)</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202025-64748B?style=flat-square" alt="arXiv 2025"/> <code>2025.11</code> <a href="https://arxiv.org/abs/2511.02778"><img src="https://img.shields.io/badge/arXiv-2511.02778-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/CSU-JPG/VCode"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/CSU-JPG/VCode/stargazers"><img src="https://img.shields.io/github/stars/CSU-JPG/VCode?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://csu-jpg.github.io/VCode/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>Keywords:</b> <code>Symbolic Visual Representation</code> · <code>CodeVQA</code> · <code>VCoder Agent</code> · <code>Tool-Augmented Revision</code></sub><br/><br/>
        Advocates SVG as a compact symbolic visual representation evaluated via CodeVQA (answering downstream reasoning questions purely from rendered SVGs), and proposes VCoder—combining iterative Thinking-with-Revision and external visual detection/OCR tools.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2505.23740"><img src="assets/teasers/layerpeeler.jpg" width="480" alt="layerpeeler"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2505.23740"><b>LayerPeeler: Autoregressive Peeling for Layer-wise Image Vectorization</b></a><br/>
        <img src="https://img.shields.io/badge/SIGGRAPH%20Asia%202025-DB2777?style=flat-square" alt="SIGGRAPH Asia 2025"/> <code>2025.05</code> <a href="https://arxiv.org/abs/2505.23740"><img src="https://img.shields.io/badge/arXiv-2505.23740-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/kingnobro/LayerPeeler"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/kingnobro/LayerPeeler/stargazers"><img src="https://img.shields.io/github/stars/kingnobro/LayerPeeler?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://layerpeeler.github.io/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>Keywords:</b> <code>Layer-Wise Vectorization</code> · <code>Autoregressive Peeling</code> · <code>Occlusion Completion</code> · <code>Clean Topology</code></sub><br/><br/>
        Vectorizes raster illustrations layer-by-layer in an autoregressive &#x27;peel-and-inpaint&#x27; loop: identifies the topmost unoccluded foreground shape, vectorizes and removes it while inpainting the background, yielding clean occluding vector layers.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2505.20793"><img src="assets/teasers/rlrf.jpg" width="480" alt="rlrf"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2505.20793"><b>RLRF: Rendering-Aware Reinforcement Learning for Vector Graphics Generation</b></a><br/>
        <img src="https://img.shields.io/badge/NeurIPS%202025-7C3AED?style=flat-square" alt="NeurIPS 2025"/> <code>2025.05</code> <a href="https://arxiv.org/abs/2505.20793"><img src="https://img.shields.io/badge/arXiv-2505.20793-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a><br/>
        <sub><b>Keywords:</b> <code>RL from Rendering Feedback</code> · <code>Autoregressive VLM</code> · <code>SVG Rollouts</code> · <code>Visual Reward</code></sub><br/><br/>
        Overcomes the lack of differentiable gradients in discrete SVG token decoding by introducing Reinforcement Learning from Rendering Feedback (RLRF), rendering sampled SVG rollouts and scoring visual reconstruction fidelity, code efficiency, and structural validity.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2312.11556"><img src="assets/teasers/starvector.jpg" width="480" alt="starvector"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2312.11556"><b>StarVector: Generating Scalable Vector Graphics Code from Images and Text</b></a><br/>
        <img src="https://img.shields.io/badge/CVPR%202025-2563EB?style=flat-square" alt="CVPR 2025"/> <code>2023.12</code> <a href="https://arxiv.org/abs/2312.11556"><img src="https://img.shields.io/badge/arXiv-2312.11556-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/joanrod/star-vector"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/joanrod/star-vector/stargazers"><img src="https://img.shields.io/github/stars/joanrod/star-vector?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://starvector.github.io/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a> <a href="https://huggingface.co/starvector"><img src="https://img.shields.io/badge/HuggingFace-Resource-FFD21E?style=flat-square&amp;logo=huggingface&amp;logoColor=000" alt="HuggingFace"/></a><br/>
        <sub><b>Keywords:</b> <code>Image &amp; Text to SVG</code> · <code>SVG-Stack (2M)</code> · <code>SVG-Bench</code> · <code>Native SVG Primitives</code></sub><br/><br/>
        A landmark multimodal code-LLM for image vectorization and text-to-SVG generation trained on the 2M-sample SVG-Stack corpus and evaluated on SVG-Bench, directly predicting compact native primitives (<code>&amp;lt;circle&amp;gt;</code>, <code>&amp;lt;rect&amp;gt;</code>, <code>&amp;lt;polygon&amp;gt;</code>, <code>&amp;lt;text&amp;gt;</code>) rather than raw traced curves.
      </td>
    </tr>
  </tbody>
</table>

<p align="right"><a href="#toc">↑ Back to Top</a></p>

<a id="paradigm-5"></a>

### 📐 V. Domain-Specialized Structured Visual Synthesis (19)

> Representative landmark works synthesizing domain-specific visual artifacts via `TikZ / draw.io`, `Matplotlib / Vega-Lite`, `HTML / React`, `python-pptx`, and `Blender Python` scene scripts.

<table>
  <thead>
    <tr>
      <th width="52%" align="center">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Preview&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</th>
      <th width="48%" align="left">Paper, Resources &amp; Brief Introduction</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2612.16979"><img src="assets/teasers/fig_architect.jpg" width="480" alt="fig_architect"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2612.16979"><b>FigArchitect: Multimodal Agent Policies for Native Editable Scientific Figure Generation</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.12</code> <a href="https://arxiv.org/abs/2612.16979"><img src="https://img.shields.io/badge/arXiv-2612.16979-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/SGYSY/FigArchitect"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/SGYSY/FigArchitect/stargazers"><img src="https://img.shields.io/github/stars/SGYSY/FigArchitect?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://sgysy.github.io/figarchitect/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>Keywords:</b> <code>Object-Level Editable Figures</code> · <code>Localized Inspect &amp; Repair</code> · <code>SVG / Shapes / Connectors</code> · <code>FigureBench</code></sub><br/><br/>
        Constructs scientific illustrations as native collections of independently editable objects (panels, shapes, labels, charts, and connectors) governed by explicit readability contracts. When rendered inspection detects crowded labels or missing arrows, the agent repairs only the offending object rather than regenerating the entire SVG, lifting FigureBench scores from 7.419 to 8.468 on the same Qwen backbone.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2612.11037"><img src="assets/teasers/paper_avocado.jpg" width="480" alt="paper_avocado"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2612.11037"><b>PaperAvocado: Text-to-SVG Generation for Academic Illustrations</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.12</code> <a href="https://arxiv.org/abs/2612.11037"><img src="https://img.shields.io/badge/arXiv-2612.11037-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a><br/>
        <sub><b>Keywords:</b> <code>Academic Text-to-SVG</code> · <code>Port-Attached Arrow Compiler</code> · <code>Text2SVG-11K &amp; Bench</code> · <code>Topology vs Geometry</code></sub><br/><br/>
        Translates paper methodology descriptions into editable SVG architecture diagrams by decoupling semantic module/topology prediction from a deterministic port-routing compiler that attaches arrows cleanly to designated anchor ports. Separately evaluates geometric attachment validity vs. semantic connection correctness on Text2SVG-Bench, reaching 54.56 overall vs. 42.58 for the strongest zero-shot proprietary baseline.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2612.13330"><img src="assets/teasers/exec_verified_nl2vis.jpg" width="480" alt="exec_verified_nl2vis"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2612.13330"><b>Execution-Verified Multiagent Pipelines for Natural Language Visualization Code Generation</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.12</code> <a href="https://arxiv.org/abs/2612.13330"><img src="https://img.shields.io/badge/arXiv-2612.13330-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/arian47/execution-verified-multiagent-nl2vis"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/arian47/execution-verified-multiagent-nl2vis/stargazers"><img src="https://img.shields.io/github/stars/arian47/execution-verified-multiagent-nl2vis?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://openreview.net/forum?id=lypVVJ4SRj"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>Keywords:</b> <code>Execution-Verified NL2Vis</code> · <code>Multi-Agent Chart Code</code> · <code>VisEval</code> · <code>Render Rate vs Semantic Accuracy</code></sub><br/><br/>
        Investigates multi-agent orchestration with mandatory runtime execution and structural checks before delivering natural-language-to-visualization (NL2Vis) charts. Highlights the critical evaluation distinction and latency trade-off between raw render success rate (143/150 vs. 140/150 on VisEval) and strict chart-type/data/order correctness (82/150 vs. 81/150 at 51s vs. 9.3s latency).
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2611.10768"><img src="assets/teasers/blenderforge.jpg" width="480" alt="blenderforge"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2611.10768"><b>BlenderFORGE: Framework for Optimizing Reactive 3D-Graphics Editing Ability of MLLMs</b></a><br/>
        <img src="https://img.shields.io/badge/NeurIPS%202026-7C3AED?style=flat-square" alt="NeurIPS 2026"/> <code>2026.11</code> <a href="https://arxiv.org/abs/2611.10768"><img src="https://img.shields.io/badge/arXiv-2611.10768-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/SenseTime-FVG/BlenderFORGE"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/SenseTime-FVG/BlenderFORGE/stargazers"><img src="https://img.shields.io/github/stars/SenseTime-FVG/BlenderFORGE?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://sensetime-fvg.github.io/BlenderFORGE/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>Keywords:</b> <code>Blender Python</code> · <code>Reactive 3D Editing</code> · <code>Scene-State Verification</code> · <code>MLLM Optimization</code></sub><br/><br/>
        Trains multimodal LLMs for reactive, multi-turn 3D scene creation and editing via Blender Python scripts, pairing rendered visual inspection with deterministic engine scene-state verification.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2610.22341"><img src="assets/teasers/3dcodeverse.jpg" width="480" alt="3dcodeverse"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2610.22341"><b>3DCodeVerse: Exploring 3D Worlds as Code</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.10</code> <a href="https://arxiv.org/abs/2610.22341"><img src="https://img.shields.io/badge/arXiv-2610.22341-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/gaoypeng/3dcodeverse"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/gaoypeng/3dcodeverse/stargazers"><img src="https://img.shields.io/github/stars/gaoypeng/3dcodeverse?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://3dcodeverse.com/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a> <a href="https://huggingface.co/datasets/ilabai/3dcodeverse"><img src="https://img.shields.io/badge/HuggingFace-Resource-FFD21E?style=flat-square&amp;logo=huggingface&amp;logoColor=000" alt="HuggingFace"/></a><br/>
        <sub><b>Keywords:</b> <code>Multi-Backend 3D Code</code> · <code>Blender / Three.js / CAD</code> · <code>Multi-Agent DAG</code> · <code>Verified Trajectories</code></sub><br/><br/>
        Pairs a large-scale executable 3D-code corpus spanning graphics and CAD backends with a multi-agent DAG harness for feedback-driven 3D object and scene synthesis, collecting verified trajectories to train open 3D coding models.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2604.05514"><img src="assets/teasers/omnidiagram.jpg" width="480" alt="omnidiagram"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2604.05514"><b>OmniDiagram: Advancing Unified Diagram Code Generation via Visual Interrogation Reward</b></a><br/>
        <img src="https://img.shields.io/badge/ACL%202026-DC2626?style=flat-square" alt="ACL 2026"/> <code>2026.04</code> <a href="https://arxiv.org/abs/2604.05514"><img src="https://img.shields.io/badge/arXiv-2604.05514-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/Haoyue-Yang/OmniDiagram"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/Haoyue-Yang/OmniDiagram/stargazers"><img src="https://img.shields.io/github/stars/Haoyue-Yang/OmniDiagram?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a><br/>
        <sub><b>Keywords:</b> <code>Multi-Language Diagrams</code> · <code>Mermaid / DOT / TikZ / SVG</code> · <code>Visual Interrogation Reward</code> · <code>RL</code></sub><br/><br/>
        Unifies diagram-code synthesis across multiple declarative and procedural languages and introduces a Visual Interrogation Reward that queries rendered diagrams with targeted VQA checks during RL training.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2604.01600"><img src="assets/teasers/mm_recoder.jpg" width="480" alt="mm_recoder"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2604.01600"><b>MM-ReCoder: Advancing Chart-to-Code Generation with Reinforcement Learning and Self-Correction</b></a><br/>
        <img src="https://img.shields.io/badge/CVPR%202026-2563EB?style=flat-square" alt="CVPR 2026"/> <code>2026.04</code> <a href="https://arxiv.org/abs/2604.01600"><img src="https://img.shields.io/badge/arXiv-2604.01600-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://zitiantang.github.io/MM-ReCoder"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>Keywords:</b> <code>Chart-to-Code</code> · <code>Python / Matplotlib</code> · <code>RL + Self-Correction</code> · <code>Execution Feedback</code></sub><br/><br/>
        Trains multimodal chart-to-code models with execution-grounded reinforcement learning and multi-turn visual self-correction, substantially improving data accuracy and stylistic fidelity on scientific plots.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2603.03072"><img src="assets/teasers/tikzilla.jpg" width="480" alt="tikzilla"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2603.03072"><b>TikZilla: Scaling Text-to-TikZ with High-Quality Data and Reinforcement Learning</b></a><br/>
        <img src="https://img.shields.io/badge/ICLR%202026-0D9488?style=flat-square" alt="ICLR 2026"/> <code>2026.03</code> <a href="https://arxiv.org/abs/2603.03072"><img src="https://img.shields.io/badge/arXiv-2603.03072-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/NL2G/TikZilla"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/NL2G/TikZilla/stargazers"><img src="https://img.shields.io/github/stars/NL2G/TikZilla?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://huggingface.co/collections/nllg/tikzilla"><img src="https://img.shields.io/badge/HuggingFace-Resource-FFD21E?style=flat-square&amp;logo=huggingface&amp;logoColor=000" alt="HuggingFace"/></a><br/>
        <sub><b>Keywords:</b> <code>LaTeX / TikZ</code> · <code>Compilation + Visual RL</code> · <code>Scientific Vector Graphics</code> · <code>Open Suite</code></sub><br/><br/>
        Scales text-to-TikZ scientific illustration synthesis via curated high-quality TikZ-caption pairs and reinforcement learning rewarded by LaTeX compilation success and rendered semantic alignment.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2602.09856"><img src="assets/teasers/code2world.jpg" width="480" alt="code2world"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2602.09856"><b>Code2World: A GUI World Model via Renderable Code Generation</b></a><br/>
        <img src="https://img.shields.io/badge/NeurIPS%202026-7C3AED?style=flat-square" alt="NeurIPS 2026"/> <code>2026.02</code> <a href="https://arxiv.org/abs/2602.09856"><img src="https://img.shields.io/badge/arXiv-2602.09856-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/AMAP-ML/Code2World"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/AMAP-ML/Code2World/stargazers"><img src="https://img.shields.io/github/stars/AMAP-ML/Code2World?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://amap-ml.github.io/Code2World/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a> <a href="https://huggingface.co/GD-ML/Code2World"><img src="https://img.shields.io/badge/HuggingFace-Resource-FFD21E?style=flat-square&amp;logo=huggingface&amp;logoColor=000" alt="HuggingFace"/></a><br/>
        <sub><b>Keywords:</b> <code>Renderable HTML</code> · <code>GUI World Model</code> · <code>Next-Screen Synthesis</code> · <code>AndroidCode</code></sub><br/><br/>
        Models visual GUI state transitions by predicting structured HTML/CSS code rendered deterministically into the next screen image rather than diffusing pixels, enabling crisp text and exact structural state simulation.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2510.23642"><img src="assets/teasers/viscoder2.jpg" width="480" alt="viscoder2"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2510.23642"><b>VisCoder2: Building Multi-Language Visualization Coding Agents</b></a><br/>
        <img src="https://img.shields.io/badge/ICLR%202026-0D9488?style=flat-square" alt="ICLR 2026"/> <code>2025.10</code> <a href="https://arxiv.org/abs/2510.23642"><img src="https://img.shields.io/badge/arXiv-2510.23642-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/TIGER-AI-Lab/VisCoder2"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/TIGER-AI-Lab/VisCoder2/stargazers"><img src="https://img.shields.io/github/stars/TIGER-AI-Lab/VisCoder2?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://tiger-ai-lab.github.io/VisCoder2/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>Keywords:</b> <code>Python / JS / R / Vega</code> · <code>VisCode-Multi-679K</code> · <code>Visualization Agents</code> · <code>Iterative Repair</code></sub><br/><br/>
        Releases VisCode-Multi-679K and VisPlotBench across 12 visualization libraries and languages, training multi-language coding agents capable of execution-verified chart synthesis and iterative visual debugging.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2510.11498"><img src="assets/teasers/relook.jpg" width="480" alt="relook"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2510.11498"><b>ReLook: Vision-Grounded RL with a Multimodal LLM Critic for Agentic Web Coding</b></a><br/>
        <img src="https://img.shields.io/badge/ACL%202026-DC2626?style=flat-square" alt="ACL 2026"/> <code>2025.10</code> <a href="https://arxiv.org/abs/2510.11498"><img src="https://img.shields.io/badge/arXiv-2510.11498-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a><br/>
        <sub><b>Keywords:</b> <code>HTML/CSS/JS</code> · <code>Vision-Grounded RL</code> · <code>MLLM Critic</code> · <code>Forced Optimization</code></sub><br/><br/>
        Trains front-end visual coding agents in a generate–render–diagnose–refine loop using screenshot rewards from a multimodal LLM critic and Forced Optimization that rejects non-improving code edits.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2508.14879"><img src="assets/teasers/meshcoder.jpg" width="480" alt="meshcoder"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2508.14879"><b>MeshCoder: LLM-Powered Structured Mesh Code Generation from Point Clouds</b></a><br/>
        <img src="https://img.shields.io/badge/NeurIPS%202025-7C3AED?style=flat-square" alt="NeurIPS 2025"/> <code>2025.08</code> <a href="https://arxiv.org/abs/2508.14879"><img src="https://img.shields.io/badge/arXiv-2508.14879-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/InternRobotics/MeshCoder"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/InternRobotics/MeshCoder/stargazers"><img src="https://img.shields.io/github/stars/InternRobotics/MeshCoder?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://daibingquan.github.io/MeshCoder/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>Keywords:</b> <code>Blender Python</code> · <code>Point-Cloud-to-Code</code> · <code>Part-Structured 3D</code> · <code>Editable Parametric Mesh</code></sub><br/><br/>
        Translates raw 3D point clouds into human-readable, part-structured Blender Python scripts, enabling semantic part understanding and effortless programmatic geometry editing.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2507.22827"><img src="assets/teasers/screencoder.jpg" width="480" alt="screencoder"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2507.22827"><b>ScreenCoder: Advancing Visual-to-Code Generation for Front-End Automation via Modular Multimodal Agents</b></a><br/>
        <img src="https://img.shields.io/badge/EMNLP%202026-EA580C?style=flat-square" alt="EMNLP 2026"/> <code>2025.07</code> <a href="https://arxiv.org/abs/2507.22827"><img src="https://img.shields.io/badge/arXiv-2507.22827-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/leigest519/ScreenCoder"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/leigest519/ScreenCoder/stargazers"><img src="https://img.shields.io/github/stars/leigest519/ScreenCoder?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://huggingface.co/spaces/Jimmyzheng-10/ScreenCoder"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a> <a href="https://huggingface.co/datasets/leigest519/ScreenBench"><img src="https://img.shields.io/badge/HuggingFace-Resource-FFD21E?style=flat-square&amp;logo=huggingface&amp;logoColor=000" alt="HuggingFace"/></a><br/>
        <sub><b>Keywords:</b> <code>Screenshot-to-HTML</code> · <code>Modular Grounding + Planning</code> · <code>ScreenBench</code> · <code>SFT + RL</code></sub><br/><br/>
        Decomposes UI screenshot-to-code reconstruction into modular visual grounding, hierarchical layout planning, and HTML/CSS synthesis, while also serving as a scalable data engine for training open UI-to-code models.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2505.21497"><img src="assets/teasers/paper2poster.jpg" width="480" alt="paper2poster"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2505.21497"><b>Paper2Poster: Towards Multimodal Poster Automation from Scientific Papers</b></a><br/>
        <img src="https://img.shields.io/badge/NeurIPS%202025-7C3AED?style=flat-square" alt="NeurIPS 2025"/> <code>2025.05</code> <a href="https://arxiv.org/abs/2505.21497"><img src="https://img.shields.io/badge/arXiv-2505.21497-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/Paper2Poster/Paper2Poster"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/Paper2Poster/Paper2Poster/stargazers"><img src="https://img.shields.io/github/stars/Paper2Poster/Paper2Poster?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://paper2poster.github.io/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>Keywords:</b> <code>python-pptx / Programmatic Layout</code> · <code>Paper-to-Poster</code> · <code>Visual-In-The-Loop</code> · <code>PosterBench</code></sub><br/><br/>
        Transforms full-length scientific PDFs into structured, editable academic posters via coordinated parsing, tree-based spatial layout planning, programmatic <code>python-pptx</code> rendering, and VLM visual-in-the-loop layout repair.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2405.15306"><img src="assets/teasers/detikzify.jpg" width="480" alt="detikzify"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2405.15306"><b>DeTikZify: Synthesizing Graphics Programs for Scientific Figures and Sketches with TikZ</b></a><br/>
        <img src="https://img.shields.io/badge/NeurIPS%202024-7C3AED?style=flat-square" alt="NeurIPS 2024"/> <code>2024.05</code> <a href="https://arxiv.org/abs/2405.15306"><img src="https://img.shields.io/badge/arXiv-2405.15306-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/potamides/DeTikZify"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/potamides/DeTikZify/stargazers"><img src="https://img.shields.io/github/stars/potamides/DeTikZify?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://huggingface.co/spaces/potamides/DeTikZify"><img src="https://img.shields.io/badge/HuggingFace-Resource-FFD21E?style=flat-square&amp;logo=huggingface&amp;logoColor=000" alt="HuggingFace"/></a><br/>
        <sub><b>Keywords:</b> <code>Sketch/Figure-to-TikZ</code> · <code>MCTS Refinement</code> · <code>DaTikZv2</code> · <code>Compiler + Visual Reward</code></sub><br/><br/>
        Converts hand-drawn sketches and raster scientific figures into compilable, editable TikZ programs, coupling a fine-tuned multimodal language model with Monte Carlo Tree Search (MCTS) guided by compiler diagnostics and visual similarity.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2404.17672"><img src="assets/teasers/blenderalchemy.jpg" width="480" alt="blenderalchemy"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2404.17672"><b>BlenderAlchemy: Editing 3D Graphics with Vision-Language Models</b></a><br/>
        <img src="https://img.shields.io/badge/ECCV%202024-4F46E5?style=flat-square" alt="ECCV 2024"/> <code>2024.04</code> <a href="https://arxiv.org/abs/2404.17672"><img src="https://img.shields.io/badge/arXiv-2404.17672-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://ianhuang0630.github.io/BlenderAlchemyWeb/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>Keywords:</b> <code>Blender Python</code> · <code>Iterative Program Search</code> · <code>VLM Visual Judge</code> · <code>3D Material/Geometry/Lighting</code></sub><br/><br/>
        Edits procedural 3D geometry, materials, and lighting in Blender by iteratively proposing candidate Python program edits, rendering views, and selecting winners with a tuned VLM visual critic.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2403.01248"><img src="assets/teasers/scenecraft.jpg" width="480" alt="scenecraft"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2403.01248"><b>SceneCraft: An LLM Agent for Synthesizing 3D Scenes as Blender Code</b></a><br/>
        <img src="https://img.shields.io/badge/ICML%202024-0284C7?style=flat-square" alt="ICML 2024"/> <code>2024.03</code> <a href="https://arxiv.org/abs/2403.01248"><img src="https://img.shields.io/badge/arXiv-2403.01248-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a><br/>
        <sub><b>Keywords:</b> <code>Blender Python</code> · <code>Spatial Scene Graph</code> · <code>Dual-Loop Agent</code> · <code>VLM Critique</code></sub><br/><br/>
        Translates natural-language descriptions into complex 3D Blender scenes through an inner-loop VLM render-inspect-revise coder and an outer-loop reusable asset/layout library builder.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2402.11453"><img src="assets/teasers/matplotagent.jpg" width="480" alt="matplotagent"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2402.11453"><b>MatPlotAgent: Method and Evaluation for LLM-Based Agentic Scientific Data Visualization</b></a><br/>
        <img src="https://img.shields.io/badge/ACL%20Findings%202024-DC2626?style=flat-square" alt="ACL Findings 2024"/> <code>2024.02</code> <a href="https://arxiv.org/abs/2402.11453"><img src="https://img.shields.io/badge/arXiv-2402.11453-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/thunlp/MatPlotAgent"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/thunlp/MatPlotAgent/stargazers"><img src="https://img.shields.io/github/stars/thunlp/MatPlotAgent?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a><br/>
        <sub><b>Keywords:</b> <code>Python / Matplotlib</code> · <code>Query Expansion + Visual Debug</code> · <code>MatPlotBench</code> · <code>Agentic Plotting</code></sub><br/><br/>
        Introduces a three-module plotting agent (query expansion, code generation with execution debugging, and VLM visual feedback) alongside the 100-task MatPlotBench for scientific data visualization.
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2310.00367"><img src="assets/teasers/automatikz.jpg" width="480" alt="automatikz"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2310.00367"><b>AutomaTikZ: Text-Guided Synthesis of Scientific Vector Graphics with TikZ</b></a><br/>
        <img src="https://img.shields.io/badge/ICLR%202024-0D9488?style=flat-square" alt="ICLR 2024"/> <code>2023.10</code> <a href="https://arxiv.org/abs/2310.00367"><img src="https://img.shields.io/badge/arXiv-2310.00367-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/potamides/AutomaTikZ"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/potamides/AutomaTikZ/stargazers"><img src="https://img.shields.io/github/stars/potamides/AutomaTikZ?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://huggingface.co/collections/nllg/automatikz-651d54c864f9595c01cdbf9d"><img src="https://img.shields.io/badge/HuggingFace-Resource-FFD21E?style=flat-square&amp;logo=huggingface&amp;logoColor=000" alt="HuggingFace"/></a><br/>
        <sub><b>Keywords:</b> <code>Text-to-TikZ</code> · <code>DaTikZ (120K)</code> · <code>CLiMA</code> · <code>Scientific Vector Graphics</code></sub><br/><br/>
        Pioneers text-conditioned scientific vector graphics synthesis via LaTeX/TikZ, introducing the 120K-pair DaTikZ dataset and the CLIP-augmented LLaMA model CLiMA.
      </td>
    </tr>
  </tbody>
</table>

<p align="right"><a href="#toc">↑ Back to Top</a></p>

---

<a id="benchmarks"></a>

## 📊 Benchmarks & Datasets

| Benchmark / Dataset | Year | Modality & Code Target | Scale / Tasks | Highlights & Links |
|:---|:---:|:---|:---|:---|
| **CVI-Bench (Code-Native VI)** | `2026.12` | `Standalone Python / NumPy Canvas` | 420 tasks across 9 vision categories | Separates canvas expressiveness (via oracle reference programs) from model visual reasoning · [arXiv](https://arxiv.org/abs/2612.14575) · [GitHub](https://github.com/River-Zhang/cvi-base-harness) |
| **Text2SVG-11K & Text2SVG-Bench** | `2026.12` | `Academic Text → Editable SVG` | 11K diagrams + port-routing benchmark | Decouples geometric arrow attachment validity from semantic connection accuracy · [arXiv](https://arxiv.org/abs/2612.11037) |
| **GenEval2 / CIG Suite** | `2026.12` | `JS / Canvas2D / SVG / WebGL` | 800 compositional prompts + 35K SFT programs | Compositional T2I evaluation & teacher program suite for Code-based Image Generation · [Paper](https://arxiv.org/abs/2612.02434) · [Page](https://codeimagegen.github.io/) |
| **SVGFaith** | `2026.11` | `Text-to-SVG Evaluation` | Controlled & human-rated SVG pairs | Two-layer meta-evaluation testing whether SVG metrics capture fine-grained prompt faithfulness · [arXiv](https://arxiv.org/abs/2611.06048) |
| **AgentDrawBench** | `2026.10` | `Canvas2D / SVG / Shapes / Blender` | 200 prompts across 7 visual families | Evaluates structural checklists, 10 perceptual rubrics, and holistic win rates of coding agents · [arXiv](https://arxiv.org/abs/2610.19025) · [Page](https://hengguangzhou.github.io/0shotdrawer/) |
| **3DCodeVerse** | `2026.10` | `Blender / Three.js / CAD` | Multi-backend verified 3D code corpus | Executable 3D world-as-code dataset & DAG evaluation suite · [arXiv](https://arxiv.org/abs/2610.22341) · [HF Data](https://huggingface.co/datasets/ilabai/3dcodeverse) |
| **MaLiang-IBench & VBench** | `2026.09` | `Canvas / SVG / Scene2d / Three.js` | Programmable image & video tasks | Evaluates execution success, Program-to-Visual (P2V) alignment, and revision efficiency · [arXiv](https://arxiv.org/abs/2609.34309) · [GitHub](https://github.com/gulucaptain/MaLiang-Harness) |
| **3DHarnessBench** | `2026.09` | `Image-to-Blender Python` | 4 agentic harness levels | Probes multi-view appearance (SigLIP2/DINOv3) and 3D geometry (Chamfer/Betti) · [arXiv](https://arxiv.org/abs/2609.06535) |
| **SVG-Score** | `2026.09` | `Text-to-SVG Reward / Eval` | Human-preference SVG pairs | Learned human-aligned evaluator diagnosing SVG-specific alignment failures · [arXiv](https://arxiv.org/abs/2609.03806) |
| **DrawAI-Bench** | `2026.08` | `Raster → Editable SVG / PPTX` | Scientific figures, slides & posters | Measures SSIM, Edge F1, Text-box recall, and formula editability · [arXiv](https://arxiv.org/abs/2608.00548) · [GitHub](https://github.com/Renaissance-Mind/DrawAI) |
| **Vision2Code** | `2026.05` | `Charts / Diagrams / Docs / 3D` | Multi-domain image-to-code tasks | Unified cross-domain benchmark for executable visual reconstruction · [arXiv](https://arxiv.org/abs/2605.11307) |
| **VFIG-Data & VFIG-Bench** | `2026.03` | `Complex Figures → SVG` | Scientific figure-SVG pairs | Evaluates both perceptual similarity (1/LPIPS, VisualSim) and primitive cleanliness (`Clean`) · [arXiv](https://arxiv.org/abs/2603.24575) · [GitHub](https://github.com/RAIVNLab/VFig) |
| **CoCo-10K** | `2026.03` | `Python Draft → Final Image` | 10K code-draft & final-image pairs | Supports Code-as-CoT training and draft-guided visual refinement · [arXiv](https://arxiv.org/abs/2603.08652) · [GitHub](https://github.com/micky-li-hd/CoCo) |
| **SciGenBench** | `2026.01` | `Python Scientific Visuals` | Verifiable scientific synthesis tasks | Evaluates factual validity, reasoning, and downstream utility of scientific images · [arXiv](https://arxiv.org/abs/2601.17027) · [GitHub](https://github.com/SciGenBench/SciGenBench) |
| **VCode (CodeVQA)** | `2025.11` | `Image → Symbolic SVG` | MM-Vet, MMMU & CV-Bench subsets | Measures symbolic preservation by answering VQA purely over rendered SVG reconstructions · [arXiv](https://arxiv.org/abs/2511.02778) · [GitHub](https://github.com/CSU-JPG/VCode) |
| **JanusCode-800K** | `2025.10` | `UI / Charts / SVG / Animation` | 800K multimodal visual-code pairs | Largest open visual-programmatic instruction corpus across diverse renderable artifacts · [arXiv](https://arxiv.org/abs/2510.23538) · [HF](https://huggingface.co/collections/internlm/januscoder) |
| **VisCode-Multi-679K / VisPlotBench** | `2025.10` | `12 Plotting Languages/Libs` | 679K programs + multi-turn repairs | Multi-language visualization synthesis and iterative debugging suite · [arXiv](https://arxiv.org/abs/2510.23642) · [GitHub](https://github.com/TIGER-AI-Lab/VisCoder2) |
| **SAgoge & SArena** | `2025.10` | `Static & Animated SVG` | Icons, illustrations, diagrams, motion | Comprehensive unified MLLM dataset & benchmark for SVG understanding, editing, and generation · [arXiv](https://arxiv.org/abs/2510.11341) · [GitHub](https://github.com/hmwang2002/InternSVG) |
| **HeisenVec** | `2025.09` | `Long-Context Text-to-SVG` | 2.2M standardized SVGs (many >8K tokens) | NeurIPS 2025 Datasets & Benchmarks corpus for long-sequence symbolic SVG modeling · [Paper](https://proceedings.neurips.cc/paper_files/paper/2025/file/20b5750c81b8ef055bd99b4915fe29a3-Paper-Datasets_and_Benchmarks_Track.pdf) |
| **SGP-GenBench** | `2025.09` | `Symbolic SVG Programs` | Object, scene & compositionality splits | Benchmarks attribute binding, spatial relations, and numeracy in LLM-written graphics programs · [arXiv](https://arxiv.org/abs/2509.05208) · [Page](https://spherelab.ai/SGP-Gen/) |
| **CC-HARD (LaTCoder)** | `2025.08` | `Complex Webpage → HTML/CSS` | Hard real-world webpage layouts | Evaluates TreeBLEU, Block-Match, and VisualScore on intricate UI reconstructions · [arXiv](https://arxiv.org/abs/2508.03560) |
| **SVG-1M** | `2025.08` | `Text-to-SVG` | 1M text–SVG pairs | Large-scale interpretable text-to-SVG corpus introduced with SVGen · [arXiv](https://arxiv.org/abs/2508.09168) · [GitHub](https://github.com/gitcat-404/SVGen) |
| **SVGenius** | `2025.06` | `SVG Understanding / Edit / Gen` | Complexity-stratified real-world SVGs | Multi-task benchmark probing LLM/MLLM capabilities across structural difficulty levels · [arXiv](https://arxiv.org/abs/2506.03139) |
| **MMSVG-2M & MMSVG-Bench** | `2025.04` | `Multimodal SVG` | 2M richly annotated SVG assets | Flagship dataset & benchmark accompanying OmniSVG across icons, characters, and illustrations · [arXiv](https://arxiv.org/abs/2504.06263) · [HF](https://huggingface.co/OmniSVG) |
| **BlenderGym** | `2025.04` | `Blender Python Editing` | Programmatic 3D editing tasks | CVPR 2025 benchmark for foundational model systems on 3D graphics code editing · [arXiv](https://arxiv.org/abs/2504.01786) |
| **SVGX-SFT-580K** | `2024.12` | `SVG Instruction Tuning` | 580K instruction-following pairs | Structured semantic-token training dataset accompanying LLM4SVG · [arXiv](https://arxiv.org/abs/2412.11102) · [GitHub](https://github.com/ximinng/LLM4SVG) |
| **Image2Struct** | `2024.10` | `HTML / LaTeX / Music` | NeurIPS 2024 structure extraction suite | Evaluates VLM image-to-code extraction via round-trip rendering similarity · [arXiv](https://arxiv.org/abs/2410.22456) |
| **ChartMimic & Plot2Code** | `2024.06` | `Scientific Plot → Python` | Chart–instruction–code triplets | Standard benchmarks for evaluating visual-grounded chart replication · [ChartMimic](https://arxiv.org/abs/2406.09961) · [Plot2Code](https://arxiv.org/abs/2405.07990) |
| **Design2Code & WebCode2M** | `2024.03` | `Screenshot → HTML/CSS` | Real-world webpage code & benchmarks | Foundational UI-to-code evaluation and 2M-scale training corpus · [Design2Code](https://arxiv.org/abs/2403.03163) · [WebCode2M](https://arxiv.org/abs/2404.06369) |
| **SVG-Stack & SVG-Bench** | `2023.12` | `Image/Text → SVG` | 2M training SVGs + 10-dataset benchmark | Foundational vector-code corpus and evaluation suite from StarVector · [arXiv](https://arxiv.org/abs/2312.11556) · [HF](https://huggingface.co/datasets/starvector/svg-stack) |

<p align="right"><a href="#toc">↑ Back to Top</a></p>

---

<a id="tools"></a>

## 🛠️ Rendering Engines, Harnesses & Tools

| Tool / Engine | Category | Input Representation → Output | Why It Matters in Code-to-Image | Link |
|:---|:---|:---|:---|:---|
| **Playwright / Headless Chromium** | Browser Sandbox | `HTML / CSS / JS / Canvas / SVG / WebGL` → `PNG / DOM` | Universal deterministic rendering & screenshot feedback engine used in Pictor-27B, GenClaw, CodingDINO, and UI2Code RL loops | [GitHub](https://github.com/microsoft/playwright) |
| **CairoSVG & Resvg** | Fast Vector Rasterizer | `SVG XML` → `PNG / PDF` | High-throughput headless SVG rasterizers powering rollout reward evaluation in RLRF, Reason-SVG, OmniSVG, and InternSVG | [CairoSVG](https://github.com/Kozea/CairoSVG) · [Resvg](https://github.com/linebender/resvg) |
| **DiffVG** | Differentiable Renderer | `2D Bézier / SVG Primitives` ↔ `Gradients` | Differentiable vector graphics rasterizer enabling gradient-based SDS/VPSD path optimization (VectorFusion, SVGDreamer, NeuralSVG) | [GitHub](https://github.com/BachiLi/diffvg) |
| **VTracer** | Classical Vectorizer | `Raster Bitmap` → `Compact Colored SVG` | Fast clustering-and-spline raster-to-vector converter widely used as a baseline and hybrid asset vectorizer | [GitHub](https://github.com/visioncortex/vtracer) |
| **SVGO & picosvg** | Vector Optimizer / Canonicalizer | `Raw Verbose SVG` → `Canonical Minimal SVG` | Essential pre-processing tools for simplifying paths, flattening transforms, and shrinking token counts before LLM training | [SVGO](https://github.com/svg/svgo) · [picosvg](https://github.com/googlefonts/picosvg) |
| **p5.js & HTML5 Canvas 2D** | Creative Coding Runtime | `JavaScript Procedural Drawing` → `Raster Frame` | Expressive procedural drawing APIs supporting loops, gradients, curves, and generative art in AgentDrawBench, Pictor, and Spatula | [p5.js](https://github.com/processing/p5.js) |
| **Three.js** | Web 3D / Physics Proxy | `JavaScript Scene & Shaders` → `WebGL Render` | Lightweight browser-native 3D & lighting/reflection simulator used in CodingDINO, GenClaw, MaLiang-Harness, and 3DCodeVerse | [GitHub](https://github.com/mrdoob/three.js) |
| **Blender Python (`bpy` + Cycles)** | Photorealistic 3D Engine | `Python Scene / Mesh / Material Script` → `Ray-Traced Render` | Gold-standard programmable 3D modeling and physically-based rendering backend for CodingDINO, SceneCraft, BlenderAlchemy, and MeshCoder | [Docs](https://docs.blender.org/api/current/) |
| **CadQuery & OpenSCAD** | Parametric CAD | `Python / Constructive Solid Geometry` → `STEP / Mesh` | Precision engineering & B-Rep solid modeling scripts with exact geometric verification | [CadQuery](https://github.com/CadQuery/cadquery) · [OpenSCAD](https://github.com/openscad/openscad) |
| **PGF / TikZ & Penrose** | Scientific Vector DSLs | `LaTeX TikZ / Declarative Math DSL` → `Vector PDF / SVG` | Publication-grade mathematical and scientific diagram compilers (AutomaTikZ, DeTikZify, TikZilla, Feynman) | [PGF/TikZ](https://github.com/pgf-tikz/pgf) · [Penrose](https://github.com/penrose/penrose) |
| **Matplotlib / Vega-Lite / D3.js** | Data Visualization | `Python / JSON Spec / Data-Driven DOM` → `Charts` | Standard programmatic plotting backends for CoCo, MatPlotAgent, VisCoder2, and MM-ReCoder | [Matplotlib](https://github.com/matplotlib/matplotlib) · [Vega-Lite](https://github.com/vega/vega-lite) · [D3.js](https://github.com/d3/d3) |
| **draw.io (`mxGraph`) & Mermaid** | Structured Diagram XML/DSL | `XML / Markdown Graph Spec` → `Editable Diagrams` | Node-edge layout engines with native human GUI editors used in AutoFigure, Crafter, SAGE, and OmniDiagram | [draw.io](https://github.com/jgraph/drawio) · [Mermaid](https://github.com/mermaid-js/mermaid) |
| **iso-topology** | 2.5D Isometric Architecture SVG | `D2 / YAML / JSON + Project State` → `Isometric SVG` | Renders structured specs into 2.5D architecture SVGs with axis-isolated layout edits and persistent project-file handoff between humans and coding agents | [GitHub](https://github.com/NexusFox88/iso-topology) · [Docs](https://iso-topology.mintlify.site/agent/skill-handoff) |
| **`python-pptx` & Slidev** | Editable Deck / Poster Engines | `Python / HTML-Markdown` → `Native PPTX / PDF` | Deterministic layout compilers producing print-ready, element-editable posters and slides (Paper2Poster, PPTAgent, AutoPresent) | [python-pptx](https://github.com/scanny/python-pptx) · [Slidev](https://github.com/slidevjs/slidev) |

<p align="right"><a href="#toc">↑ Back to Top</a></p>

---

<a id="surveys"></a>

## 📖 Related Surveys & Awesome Lists

### Survey Papers
- **[Advances in Agentic Computer Graphics](https://arxiv.org/abs/2611.01860)** *(arXiv 2026.11)* — Reviews LLM agents that write and iteratively refine executable graphics code across 2D SVG, 3D modeling, and 4D dynamic scenes.
- **[Agentic Visual Generation: From Generative Models to Agentic Control](https://arxiv.org/abs/2609.06758)** *(arXiv 2026.09)* — Organizes visual generation systems along L0–L4 controller decision-making capabilities.
- **[Agentic Artifact Creation: Systems, Evaluation, Principles, and Opportunities](https://arxiv.org/abs/2608.28122)** *(arXiv 2026.08)* — Surveys agentic construction of persistent executable visual, document, and media artifacts.
- **[Beyond NL2Code: A Structured Survey of Multimodal Code Intelligence](https://arxiv.org/abs/2606.15932)** *(TMLR 2026)* — Comprehensive taxonomy of multimodal code generation spanning UI reconstruction, visualization, and structured graphics.
- **[Leveraging Large Language Models for Scalable Vector Graphics Processing: A Review](https://arxiv.org/abs/2503.04983)** *(arXiv 2025.03)* — Focused review of LLM-based SVG understanding, generation, and editing.

### Related Awesome Repositories
- **[YinmingHuang/Awesome-agentic-visual-generation-model](https://github.com/YinmingHuang/Awesome-agentic-visual-generation-model)** — Taxonomy-driven catalog of L0–L4 agentic visual generation systems.
- **[boyuh/Awesome-Code2Generation](https://github.com/boyuh/Awesome-Code2Generation)** — Broad bibliography across Code2Image, Code2Video, and Code2Audio.
- **[DuHeng0128/Code-to-Everything](https://github.com/DuHeng0128/Code-to-Everything)** — Coding agents across visual reasoning, graphics, robotics, and science.
- **[kissshhot/Awesome-Visual-Coding](https://github.com/kissshhot/Awesome-Visual-Coding)** — Focused research catalog on UI/screenshot-to-code and render-feedback programming.
- **[StyleX-Research/Awesome-SVG-AIGC](https://github.com/StyleX-Research/Awesome-SVG-AIGC)** & **[Melmaphother/Awesome-SVG-Generation](https://github.com/Melmaphother/Awesome-SVG-Generation)** — Paper and tool collections for SVG generation.
- **[BunnySoCrazy/Awesome-3D-Generation](https://github.com/BunnySoCrazy/Awesome-3D-Generation)** — Visual preview catalog of 3D generation research.

---

<a id="citation"></a>

## 🤝 Contributing & Citation

We welcome Pull Requests and Issues! Please see **[CONTRIBUTING.md](CONTRIBUTING.md)** for guidelines on adding new papers, benchmarks, tools, or updating teaser previews. All curated BibTeX entries are available in **[references.bib](references.bib)**.

```bibtex
@misc{awesome_code_to_image_2026,
  title        = {Awesome Code-to-Image: A Curated List of Code-Driven Image Generation, Editable Vector Graphics, and Programmatic Visual Synthesis},
  year         = {2026},
  howpublished = {\url{https://github.com/lyc61c/Awesome-Code-to-Image}}
}
```

## ⭐ Star History

<div align="center">

<a href="https://star-history.com/#lyc61c/Awesome-Code-to-Image&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=lyc61c/Awesome-Code-to-Image&type=Date&theme=dark" />
    <img src="https://api.star-history.com/svg?repos=lyc61c/Awesome-Code-to-Image&type=Date" alt="Star History Chart" width="720" />
  </picture>
</a>

<br/>

<sub>If you find <b>Awesome Code-to-Image</b> helpful in your research, please consider giving it a ⭐!</sub>

</div>
