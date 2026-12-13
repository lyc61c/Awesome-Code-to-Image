<div align="center">

<img src="assets/banners/hero-banner.svg" width="100%" alt="Awesome Code-to-Image Banner"/>

<br/>

# Awesome Code-to-Image [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

**利用代码生成图像、可编辑矢量图形、视觉逆向编码与程序化视觉合成的前沿研究精选**

<p align="center">
  <a href="README.md"><img src="https://img.shields.io/badge/Lang-English-0F172A?style=flat-square" alt="English"/></a>
  <a href="README_CN.md"><img src="https://img.shields.io/badge/%E8%AF%AD%E8%A8%80-%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-EA580C?style=flat-square" alt="简体中文"/></a>
  <a href="#papers"><img src="https://img.shields.io/badge/%E7%B2%BE%E9%80%89%E5%B7%A5%E4%BD%9C-71-0EA5E9?style=flat-square&logo=arxiv&logoColor=white" alt="Papers"/></a>
  <a href="#benchmarks"><img src="https://img.shields.io/badge/%E5%9F%BA%E5%87%86%E4%B8%8E%E6%95%B0%E6%8D%AE%E9%9B%86-30%2B-8B5CF6?style=flat-square" alt="Benchmarks"/></a>
  <a href="references.bib"><img src="https://img.shields.io/badge/BibTeX-%E4%B8%80%E9%94%AE%E5%BC%95%E7%94%A8-2563EB?style=flat-square" alt="BibTeX"/></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-Welcome-EC4899?style=flat-square" alt="PRs Welcome"/></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-10B981?style=flat-square" alt="License"/></a>
</p>

<p align="center">
  <a href="#why-code-to-image">核心动机</a> •
  <a href="#taxonomy">分类体系</a> •
  <a href="#paradigm-1">代码即画布</a> •
  <a href="#paradigm-2">程序化生图</a> •
  <a href="#paradigm-3">SVG 生成</a> •
  <a href="#paradigm-4">视觉转代码</a> •
  <a href="#paradigm-5">垂直结构化视觉</a> •
  <a href="#benchmarks">基准与数据集</a> •
  <a href="#tools">渲染引擎与工具</a>
</p>

</div>

---

> [!TIP]
> **🔥 仓库导览：用可执行代码重塑视觉生成与表征！**
> 不同于将图像生成完全寄托于黑盒扩散/像素自回归采样，**Code-to-Image（代码驱动视觉生成）** 让大语言模型、多模态模型与 Coding Agent 通过编写可执行程序（`SVG`、`HTML/CSS`、`Canvas 2D`、`WebGL`、`Three.js`、`Blender Python`、`TikZ`、`Matplotlib`）来**规划、构建、逆向重建与精细编辑视觉世界**。本仓库精选 **71 项代表性工作**，每项工作均配有**高清论文主图预览**、**论文/代码/主页/模型徽章**与**精炼中文导读**（同时提供 [English](README.md) 与 [简体中文](README_CN.md) 双语版本）。

## 🔥 近期重磅进展（2025 – 2026）

- **`[2026.12]`** 🎵 **[Qwen-SVG](https://arxiv.org/abs/2612.15631)** 将排版/书法、矢量图形、关键帧动画、字幕及经浏览器 JavaScript 解码的 MDCT 声音统一在单个可直接打开的可编辑 SVG 源码文件中（[GitHub](https://github.com/QwenLM/Qwen-SVG)）。
- **`[2026.12]`** 🧬 **[Code as Pixels](https://arxiv.org/abs/2612.17346)** 与 **[FigArchitect](https://arxiv.org/abs/2612.16979)** 推进局部代码级精修——前者在扩散中途用 Python 代码改预览图并仅对改动区继续去噪，后者将科研图拆为独立对象实现免整图重画的定向修复。
- **`[2026.12]`** 🧪 **[Code-Native Visual Intelligence](https://arxiv.org/abs/2612.14575)** 与 **[PaperAvocado](https://arxiv.org/abs/2612.11037)** 在 420 道独立 Python/NumPy 作画题上解耦“画布表达上限”与“模型推理能力”，并通过端口路由编译器将论文方法文本编译为高连通度 SVG 架构图。
- **`[2026.12]`** 🚀 **[Pictor-27B (Code-based Image Generation)](https://arxiv.org/abs/2612.02434)** 系统建立基于 JavaScript 浏览器渲染的代码生图（CIG）训练与评测体系，提出同时检视渲染图与源码的 **Image+Program Reward（IPR）** 强化学习奖励，在 GenEval2 上追平并超越教师模型组合。
- **`[2026.12]`** ⚡ **[Unlimited-SVG](https://github.com/baidu/Unlimited-SVG)**（及衍生方案 **[Unlimited-SVG2Real](https://github.com/gulucaptain/Unlimited-SVG2Real)**）通过光学视觉压缩将 `2048×2048` 图像浓缩为 `1024` 个视觉 Token，配合仅 `~0.5B` 激活参数的轻量 MoE 解码器实时生成超 `10,000` Token 的精细分层可编辑 SVG。
- **`[2026.11]`** 🦖 **[CodingDINO](https://arxiv.org/abs/2611.40817)** 将 DINO 的自监督一致性准则推广到跨 `SVG / HTML / Three.js / Blender / 动画` 的统一智能体强化学习（GRPO）中，在 6 大基准 12 项核心指标中斩获 10 项第一，单次直出即可保留 85.4% 多轮性能。
- **`[2026.11]`** 🧩 **[Nemotron-Labs-VisualCreation](https://arxiv.org/abs/2611.31358)** 提出 *Pixel as Code* 智能体框架，在同一生成-渲染接口中打通离散视觉 Token 与结构化代码修复。
- **`[2026.10]`** 🎨 **[How Far Can Coding Agents Go in Visual Generation? (AgentDrawBench)](https://arxiv.org/abs/2610.19025)** 在 7 种程序化绘画接口上全面评测通用编程智能体的零样本作画边界，提出“视觉思维语言（Visual Language-of-Thought）”假说。
- **`[2026.09]`** ✨ **[Editable Visual Design](https://arxiv.org/abs/2609.04034)** 与 **[MaLiang-Harness](https://arxiv.org/abs/2609.34309)** 探索 Coding Agent 驱动的独立素材按需合成、原生 HTML/CSS 可编辑视觉设计与持久化修订校验框架。
- **`[2026.05]`** 🖌️ **[GenClaw](https://arxiv.org/abs/2605.30248)** 开创“先检索推理构思 → 用可执行代码画结构草图 → 调用生图模型上色渲染”的混合智能体生图新范式。

---

<a id="toc"></a>

## 📑 目录导航

- [🧭 为什么选择代码驱动图像生成？](#why-code-to-image)
- [🗺️ 研究版图与范式对比](#taxonomy)
- [📚 核心论文与项目精选](#papers)
  - [🖌️ 一、代码即画布与混合智能体图像生成](#paradigm-1)
  - [⚡ 二、纯程序化图像合成与代码绘画智能体](#paradigm-2)
  - [🎨 三、矢量图形与 SVG 代码生成](#paradigm-3)
  - [🔄 四、视觉转代码与逆向图形学重建](#paradigm-4)
  - [📐 五、垂直领域结构化视觉代码合成](#paradigm-5)
- [📊 评测基准与大规模数据集](#benchmarks)
- [🛠️ 确定性渲染引擎、执行环境与工具链](#tools)
- [📖 相关综述与推荐仓库](#surveys)
- [🤝 参与贡献与引用](#citation)

---

<a id="why-code-to-image"></a>

## 🧭 为什么选择代码驱动图像生成？

端到端扩散模型与自回归生图模型在自然纹理、光影氛围和照片级真实感上表现卓越，但其图像构造过程隐式黑盒化地编码在神经网络权重中，在面对**严格物体计数、复杂空间拓扑、密集双语长文本排版、物理几何规律约束以及成图后的图层级二次编辑**时仍屡屡受限。

将图像生成建模为**可执行程序合成（Code-to-Image）**带来了四大核心优势：
1. **确定性渲染与白盒可解释性**：代码经由确定性引擎（无头浏览器、SVG 光栅器、LaTeX/TikZ、Blender 光追引擎）执行成图，任何生成错误均可精准定位到知识检索、代码逻辑或视觉渲染阶段。
2. **原生符号级控制与无损局部编辑**：坐标、尺寸、遮挡层级（`z-order`）、真实字体文本与三维相机/材质参数在源码中显式暴露，天然支持任意分辨率缩放与组件级拖拽修改。
3. **随代码基座与智能体强化学习（Agentic RL）持续进化**：大模型编程能力的提升可直接迁移为更强的视觉构造力；同时“编写→执行→渲染→视觉比对”闭环为 GRPO 提供了语法可编译门控、DINO/深度一致性奖励与图文-代码联合评审信号。
4. **与像素生成模型天然互补**：在 *GenClaw*、*Editable Visual Design*、*CoCo* 等混合智能体范式中，代码专注“骨架、排版与物理逻辑”，图像模型专注“光影、纹理与独立素材合成”，实现可控性与美学的双赢。

---

<a id="taxonomy"></a>

## 🗺️ 研究版图与范式对比

<div align="center">
  <img src="assets/banners/taxonomy.svg" width="100%" alt="Taxonomy of Code-Driven Image and Visual Generation"/>
</div>

<br/>

| 技术范式 | 核心链路（输入 → 中间表征 → 输出） | 空间与计数精度 | 文字与符号排版 | 自然纹理真实感 | 二次图层可编辑性 | 代表性工作 |
|:---|:---|:---:|:---:|:---:|:---:|:---|
| **端到端像素生图** *(对照)* | `Prompt → 潜空间/像素 Token → 位图` | 中 | 中–高 | **极高** | 低（扁平位图） | GPT-Image, FLUX, Qwen-Image |
| **一、代码即画布混合生图** | `Prompt → 代码草图/素材 → 生图精修/HTML` | **极高** | **极高** | **高–极高** | **高（分层解耦）** | GenClaw, Editable Design, CoCo, Nemotron-VisualCreation |
| **二、纯程序化代码生图** | `Prompt → JS / Canvas2D / p5.js → 渲染` | **极高** | **极高** | 低–中 | **极高（源码级）** | Pictor-27B, AgentDrawBench, MaLiang-Harness, JanusCoder |
| **三、矢量与 SVG 代码生成** | `文本/多模态 → SVG Token/路径 → 矢量图` | **高** | **高** | 扁平/插画风格 | **原生矢量可编辑** | OmniSVG, DuetSVG, IntroSVG, Reason-SVG, LLM4SVG |
| **四、视觉转代码逆向重建** | `图像/视频 → 代码 ↔ 渲染一致性闭环` | **极高** | **高** | 取决于目标渲染器 | **完整逆向可编辑化** | CodingDINO, Unlimited-SVG, Lang-SVG, RefineSVG, StarVector |
| **五、垂直领域结构化视觉** | `需求/数据 → TikZ / 图表 / UI / Blender` | **精确可控** | **精确可控** | 取决于引擎（支持3D光追） | **原生工程级可编辑** | 3DCodeVerse, TikZilla, VisCoder2, Code2World, Paper2Poster |

---

<a id="papers"></a>

## 📚 核心论文与项目精选

> 各子方向内部按**发表/公开时间由新到旧**排列，每篇工作均配有论文主图预览、会议/代码/项目/模型徽章、核心技术标签与中文简介。

<a id="paradigm-1"></a>

### 🖌️ 一、代码即画布与混合智能体图像生成（Code-as-Canvas & Hybrid Agentic）（12 篇）

> 智能体将可执行代码（`SVG`、`HTML/CSS`、`Matplotlib`、`Three.js`）作为可控中间画布或数字画笔，锁定物体数量、空间排布、精确文字与三维物理规律，再协同图像生成/编辑模型补充光影材质与高真实感细节，或交付图层解耦的可编辑设计工程。

<table>
  <thead>
    <tr>
      <th width="52%" align="center">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;主图预览&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</th>
      <th width="48%" align="left">论文信息、开源链接与核心简介</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2612.17346"><img src="assets/teasers/code_as_pixels.jpg" width="480" alt="code_as_pixels"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2612.17346"><b>Code as Pixels: Language Model Programs for Better Image Diffusion</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.12</code> <a href="https://arxiv.org/abs/2612.17346"><img src="https://img.shields.io/badge/arXiv-2612.17346-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/Hongyang-Du/code_as_pixels"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/Hongyang-Du/code_as_pixels/stargazers"><img src="https://img.shields.io/github/stars/Hongyang-Du/code_as_pixels?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://hongyang-du.github.io/code_as_pixels/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>核心标签：</b> <code>Python / NumPy Pixel Edits</code> · <code>Mid-Diffusion Intervention</code> · <code>Localized Re-Denoising</code> · <code>Hybrid T2I &amp; Editing</code></sub><br/><br/>
        在扩散去噪中途引入可执行 Python 像素操作闭环：多模态模型在扩散中间预览图上直接编写代码精确修改物体位置、数量或几何形状，随后仅对改动局部区域继续去噪以自然融入全图光影材质，兼顾代码级空间控制精度与扩散模型的自然图像先验。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://github.com/gulucaptain/Unlimited-SVG2Real"><img src="assets/teasers/unlimited_svg2real.jpg" width="480" alt="unlimited_svg2real"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://github.com/gulucaptain/Unlimited-SVG2Real"><b>Unlimited-SVG2Real: Photorealistic Image Synthesis Guided by Editable SVG Composition</b></a><br/>
        <img src="https://img.shields.io/badge/Open--Source%202026-10B981?style=flat-square" alt="Open-Source 2026"/> <code>2026.12</code> <a href="https://github.com/gulucaptain/Unlimited-SVG2Real"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/gulucaptain/Unlimited-SVG2Real/stargazers"><img src="https://img.shields.io/github/stars/gulucaptain/Unlimited-SVG2Real?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://huggingface.co/gulucaptain/Unlimited-SVG2Image"><img src="https://img.shields.io/badge/HuggingFace-Resource-FFD21E?style=flat-square&amp;logo=huggingface&amp;logoColor=000" alt="HuggingFace"/></a><br/>
        <sub><b>核心标签：</b> <code>SVG-to-Photorealistic</code> · <code>FLUX.2 Conditioning</code> · <code>Path &amp; Occlusion Control</code> · <code>Code Layout + Neural Texture</code></sub><br/><br/>
        探索“代码控构图、扩散补纹理”的轻量化开源方案：利用结构化 SVG 的路径几何、配色与前后遮挡关系严格锁定画面构图，再驱动 FLUX.2 渲染生成具备细腻自然纹理的照片级 PNG 图像。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2611.31358"><img src="assets/teasers/nemotron_visualcreation.jpg" width="480" alt="nemotron_visualcreation"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2611.31358"><b>Nemotron-Labs-VisualCreation: Pixel as Code for Agentic Visual Creation</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.11</code> <a href="https://arxiv.org/abs/2611.31358"><img src="https://img.shields.io/badge/arXiv-2611.31358-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://huggingface.co/nvidia/Nemotron-Labs-Image-30B-A3B"><img src="https://img.shields.io/badge/HuggingFace-Resource-FFD21E?style=flat-square&amp;logo=huggingface&amp;logoColor=000" alt="HuggingFace"/></a><br/>
        <sub><b>核心标签：</b> <code>Pixel-as-Code</code> · <code>SVG / HTML / Doc</code> · <code>Discrete Visual Tokens</code> · <code>Agentic Repair</code></sub><br/><br/>
        提出“Pixel as Code”统一智能体视觉创作框架，将离散视觉 Token 自回归生图模型（Nemotron-Labs-Image-30B-A3B）与结构化视觉代码模型族（Nemotron-Labs-VisionCode，覆盖 SVG、HTML/CSS/JS、图表与文档程序）接入同一生成-渲染反馈闭环，实现兼具高表现力与局部精确可编辑修复的混合视觉生成。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2609.04034"><img src="assets/teasers/editable_design.jpg" width="480" alt="editable_design"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2609.04034"><b>Editable Visual Design</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.09</code> <a href="https://arxiv.org/abs/2609.04034"><img src="https://img.shields.io/badge/arXiv-2609.04034-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/yejy53/Editable-Design"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/yejy53/Editable-Design/stargazers"><img src="https://img.shields.io/github/stars/yejy53/Editable-Design?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://yejy53.github.io/Editable-Design/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a> <a href="https://huggingface.co/papers/2609.04034"><img src="https://img.shields.io/badge/HuggingFace-Resource-FFD21E?style=flat-square&amp;logo=huggingface&amp;logoColor=000" alt="HuggingFace"/></a><br/>
        <sub><b>核心标签：</b> <code>HTML/CSS</code> · <code>Coding Agent</code> · <code>Standalone Assets</code> · <code>Editable Layers</code></sub><br/><br/>
        提出由 Coding Agent 驱动的可编辑视觉设计新范式：以多模态大模型作为“创意大脑”负责审美规划与版式决策，按需调用图像生成模型合成独立视觉素材，并通过原生 HTML/CSS 编写结构化图层与渲染自修复闭环，最终交付文字真实可改、图层解耦可拖拽的海报与信息图作品。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2605.30248"><img src="assets/teasers/genclaw.jpg" width="480" alt="genclaw"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2605.30248"><b>GenClaw: Code-Driven Agentic Image Generation</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.05</code> <a href="https://arxiv.org/abs/2605.30248"><img src="https://img.shields.io/badge/arXiv-2605.30248-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/yejy53/GenClaw"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/yejy53/GenClaw/stargazers"><img src="https://img.shields.io/github/stars/yejy53/GenClaw?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://huggingface.co/papers/2605.30248"><img src="https://img.shields.io/badge/HuggingFace-Resource-FFD21E?style=flat-square&amp;logo=huggingface&amp;logoColor=000" alt="HuggingFace"/></a><br/>
        <sub><b>核心标签：</b> <code>SVG / HTML / Three.js</code> · <code>Code-as-Brush</code> · <code>Agentic T2I</code> · <code>Layered Editing</code></sub><br/><br/>
        提出“构思（Conceptualize）→ 代码草图（Sketch）→ 神经上色（Color）”的代码驱动智能体生图范式，将可执行代码（SVG、HTML/CSS、Python、Three.js）作为大模型的“数字画笔”。智能体先检索与推理构建知识结构，再用代码精确锁定物体数量、空间排布、长文本排版与三维物理规律，最后交由图像生成模型补充材质光影与真实感。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2605.30611"><img src="assets/teasers/crafter.jpg" width="480" alt="crafter"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2605.30611"><b>Crafter: A Multi-Agent Harness for Editable Scientific Figure Generation from Diverse Inputs</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.05</code> <a href="https://arxiv.org/abs/2605.30611"><img src="https://img.shields.io/badge/arXiv-2605.30611-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/HaozheZhao/Crafter"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/HaozheZhao/Crafter/stargazers"><img src="https://img.shields.io/github/stars/HaozheZhao/Crafter?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a><br/>
        <sub><b>核心标签：</b> <code>SVG</code> · <code>Multi-Agent Harness</code> · <code>Scientific Figures</code> · <code>Hybrid Vectorization</code></sub><br/><br/>
        构建面向可编辑科研配图生成的多智能体协作框架，打通高表现力栅格草图生成与坐标保真的可编辑 SVG 转换链路，通过迭代分解与对齐将复杂论文示意图转化为组件独立可调的矢量图形。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2604.09691"><img src="assets/teasers/cage_diagram.jpg" width="480" alt="cage_diagram"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2604.09691"><b>CAGE: Bridging the Accuracy-Aesthetics Gap in Educational Diagrams via Code-Anchored Generative Enhancement</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.04</code> <a href="https://arxiv.org/abs/2604.09691"><img src="https://img.shields.io/badge/arXiv-2604.09691-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a><br/>
        <sub><b>核心标签：</b> <code>Code-Anchored Layout</code> · <code>Educational Diagrams</code> · <code>Hybrid Enhancement</code> · <code>Typography</code></sub><br/><br/>
        针对教学示意图中“纯代码生图缺乏美感、纯扩散生图结构与文字易错”的矛盾，提出代码锚定式生成增强（CAGE），由可执行代码严格锁定几何拓扑与科学标注，再结合生成模型注入视觉风格细节。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2603.08652"><img src="assets/teasers/coco.jpg" width="480" alt="coco"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2603.08652"><b>CoCo: Code as CoT for Text-to-Image Preview and Rare Concept Generation</b></a><br/>
        <img src="https://img.shields.io/badge/ECCV%202026-4F46E5?style=flat-square" alt="ECCV 2026"/> <code>2026.03</code> <a href="https://arxiv.org/abs/2603.08652"><img src="https://img.shields.io/badge/arXiv-2603.08652-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/micky-li-hd/CoCo"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/micky-li-hd/CoCo/stargazers"><img src="https://img.shields.io/github/stars/micky-li-hd/CoCo?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a><br/>
        <sub><b>核心标签：</b> <code>Python / Matplotlib</code> · <code>Code-as-CoT</code> · <code>Unified MLLM</code> · <code>Draft-to-Image</code></sub><br/><br/>
        在统一多模态模型中提出“代码即思维链（Code-as-CoT）”范式：模型先生成 Python/Matplotlib 可执行代码并在沙箱中渲染结构化预览草图，经跨模态语义校验后再精细化编辑为高保真图像，在复杂布局、长文本与罕见概念合成上显著超越自然语言 CoT。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2602.14443"><img src="assets/teasers/vec2pix.jpg" width="480" alt="vec2pix"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2602.14443"><b>Controlling Your Image via Simplified Vector Graphics</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.02</code> <a href="https://arxiv.org/abs/2602.14443"><img src="https://img.shields.io/badge/arXiv-2602.14443-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://guolanqing.github.io/Vec2Pix/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>核心标签：</b> <code>Hierarchical SVG</code> · <code>Vector-to-Pixel</code> · <code>Element-Level Control</code> · <code>Controllable Editing</code></sub><br/><br/>
        提出以分层简化矢量图形（SVG）作为桥梁的可控图像生成与编辑框架 Vec2Pix，支持在语义对齐的矢量层上直观修改几何形状、颜色与增删物体，并将矢量级编辑精确映射为逼真的自然图像。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2602.03828"><img src="assets/teasers/autofigure.jpg" width="480" alt="autofigure"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2602.03828"><b>AutoFigure &amp; AutoFigure-Edit: Generating and Refining Publication-Ready Editable Scientific Illustrations</b></a><br/>
        <img src="https://img.shields.io/badge/ICLR%202026-0D9488?style=flat-square" alt="ICLR 2026"/> <code>2026.02</code> <a href="https://arxiv.org/abs/2602.03828"><img src="https://img.shields.io/badge/arXiv-2602.03828-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/ResearAI/AutoFigure-Edit"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/ResearAI/AutoFigure-Edit/stargazers"><img src="https://img.shields.io/github/stars/ResearAI/AutoFigure-Edit?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a><br/>
        <sub><b>核心标签：</b> <code>SVG / mxGraph XML</code> · <code>Paper-to-Figure</code> · <code>SAM3 Decomposition</code> · <code>OCR Refinement</code></sub><br/><br/>
        面向学术论文方法章节自动生成出版级可编辑科研插图：结合双智能体符号化布局规划、SAM3 图标分割与占位符式 SVG / draw.io XML 模板组装，实现矢量文字、连线与图标组件的无损独立编辑。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2411.16602"><img src="assets/teasers/chat2svg.jpg" width="480" alt="chat2svg"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2411.16602"><b>Chat2SVG: Vector Graphics Generation with Large Language Models and Image Diffusion Models</b></a><br/>
        <img src="https://img.shields.io/badge/CVPR%202025-2563EB?style=flat-square" alt="CVPR 2025"/> <code>2024.11</code> <a href="https://arxiv.org/abs/2411.16602"><img src="https://img.shields.io/badge/arXiv-2411.16602-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/kingnobro/chat2svg"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/kingnobro/chat2svg/stargazers"><img src="https://img.shields.io/github/stars/kingnobro/chat2svg?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://chat2svg.github.io/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>核心标签：</b> <code>SVG</code> · <code>LLM + Diffusion</code> · <code>Geometric Primitives</code> · <code>Path Refinement</code></sub><br/><br/>
        融合大语言模型的语义结构规划能力与图像扩散模型的视觉先验：先由 LLM 用基础几何图元编写结构清晰的初始 SVG 模板，再借助图像扩散引导与路径优化丰富细节轮廓，兼顾图层可编辑性与视觉表现力。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2305.15328"><img src="assets/teasers/vpgen.jpg" width="480" alt="vpgen"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2305.15328"><b>Visual Programming for Text-to-Image Generation and Evaluation</b></a><br/>
        <img src="https://img.shields.io/badge/NeurIPS%202023-7C3AED?style=flat-square" alt="NeurIPS 2023"/> <code>2023.05</code> <a href="https://arxiv.org/abs/2305.15328"><img src="https://img.shields.io/badge/arXiv-2305.15328-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/aszala/VPGen"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/aszala/VPGen/stargazers"><img src="https://img.shields.io/github/stars/aszala/VPGen?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://vp-gen.github.io/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>核心标签：</b> <code>Visual Programs</code> · <code>Layout-to-Image</code> · <code>Interpretable T2I</code> · <code>VPEval</code></sub><br/><br/>
        早期将视觉程序引入文生图与评测的代表性工作：VPGen 通过 LLM 规划物体计数与空间边界框布局代码以引导受控生图，并配套提出基于可执行视觉模块组合的可解释评测框架 VPEval。
      </td>
    </tr>
  </tbody>
</table>

<p align="right"><a href="#toc">↑ 返回顶部</a></p>

<a id="paradigm-2"></a>

### ⚡ 二、纯程序化图像合成与代码绘画智能体（Programmatic Drawing）（11 篇）

> 大语言模型与编程智能体直接编写自包含绘图程序（`Canvas 2D`、`WebGL`、`SVG`、`p5.js`、`Python`、笔触语言），经确定性渲染引擎直接输出图像，并通过蒸馏微调、代码+图像联合奖励强化学习（GRPO / IPR）与持久化执行环境持续扩展生图边界。

<table>
  <thead>
    <tr>
      <th width="52%" align="center">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;主图预览&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</th>
      <th width="48%" align="left">论文信息、开源链接与核心简介</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2612.14575"><img src="assets/teasers/code_native_vi.jpg" width="480" alt="code_native_vi"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2612.14575"><b>Code-Native Visual Intelligence</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.12</code> <a href="https://arxiv.org/abs/2612.14575"><img src="https://img.shields.io/badge/arXiv-2612.14575-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/River-Zhang/cvi-base-harness"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/River-Zhang/cvi-base-harness/stargazers"><img src="https://img.shields.io/github/stars/River-Zhang/cvi-base-harness?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://river-zhang.github.io/code-native-visual-intelligence/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>核心标签：</b> <code>Standalone Python / NumPy</code> · <code>Fixed Canvas Harness</code> · <code>420 Tasks / 9 Domains</code> · <code>Expressiveness vs Reasoning</code></sub><br/><br/>
        提出代码原生视觉智能（CVI）基准与执行框架：要求模型在不调用任何外部视觉模型的前提下，仅靠编写独立 Python/NumPy 程序在固定画布上完成 9 大类共 420 项视觉预测与绘制任务，并通过真值参考程序将“代码画布的表达上限”与“模型的视觉推理能力”清晰解耦评测。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2612.02434"><img src="assets/teasers/pictor.jpg" width="480" alt="pictor"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2612.02434"><b>Code-based Image Generation: Benchmarking, Baselines, and Improved Rewards (Pictor-27B)</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.12</code> <a href="https://arxiv.org/abs/2612.02434"><img src="https://img.shields.io/badge/arXiv-2612.02434-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://codeimagegen.github.io/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a> <a href="https://huggingface.co/CodeImageGen/Pictor-27B"><img src="https://img.shields.io/badge/HuggingFace-Resource-FFD21E?style=flat-square&amp;logo=huggingface&amp;logoColor=000" alt="HuggingFace"/></a><br/>
        <sub><b>核心标签：</b> <code>JavaScript / Canvas / SVG / WebGL</code> · <code>GRPO</code> · <code>Image+Program Reward</code> · <code>Pictor-27B</code></sub><br/><br/>
        系统性定义并评测“基于代码的图像生成（CIG）”范式——由大模型直接编写包含 Canvas 2D、WebGL、SVG 与 HTML/CSS 的自包含 JavaScript 程序并由无头浏览器确定性渲染成图。提出联合读取渲染图与源码的 Image+Program Reward（IPR）进行 GRPO 强化学习，训练出的开源模型 Pictor-27B 在 GenEval2 上超越教师混合基线。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2610.20538"><img src="assets/teasers/prismacoder.jpg" width="480" alt="prismacoder"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2610.20538"><b>PrismaCoder: Pushing the Boundaries of Open Multimodal Code Intelligence through Decomposed Rubric Synthesis</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.10</code> <a href="https://arxiv.org/abs/2610.20538"><img src="https://img.shields.io/badge/arXiv-2610.20538-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/QiushiSun/PrismaCoder"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/QiushiSun/PrismaCoder/stargazers"><img src="https://img.shields.io/github/stars/QiushiSun/PrismaCoder?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://qiushisun.github.io/PrismaCoder-Home/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>核心标签：</b> <code>Multimodal Visual Code</code> · <code>Rubric Synthesis</code> · <code>HTML / SVG / Plots</code> · <code>Open Foundation</code></sub><br/><br/>
        通过细粒度分解式评分准则合成（Decomposed Rubric Synthesis）提升开源多模态视觉代码基座能力，在网页构建、SVG 矢量图形及科学可视化等多类可渲染代码生成任务上显著缩小与闭源前沿模型的差距。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2610.19025"><img src="assets/teasers/agentdrawbench.jpg" width="480" alt="agentdrawbench"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2610.19025"><b>How Far Can Coding Agents Go in Visual Generation? (AgentDrawBench)</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.10</code> <a href="https://arxiv.org/abs/2610.19025"><img src="https://img.shields.io/badge/arXiv-2610.19025-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://hengguangzhou.github.io/0shotdrawer/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>核心标签：</b> <code>Canvas 2D / SVG / Blender</code> · <code>Zero-Shot Drawers</code> · <code>Visual LoT</code> · <code>AgentDrawBench</code></sub><br/><br/>
        在涵盖 7 类绘画接口（逐像素、几何图元、Canvas 2D、SVG、GUI 画板、Blender Cycles 与人类笔触流程）的 AgentDrawBench 上全面探究通用编程智能体的零样本作画能力边界，提出并验证了“外部与内部视觉思维语言（Visual Language-of-Thought）”假说。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2609.34309"><img src="assets/teasers/maliang_harness.jpg" width="480" alt="maliang_harness"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2609.34309"><b>MaLiang-Harness: A Programmable Path to Image and Video Generation</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.09</code> <a href="https://arxiv.org/abs/2609.34309"><img src="https://img.shields.io/badge/arXiv-2609.34309-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/gulucaptain/MaLiang-Harness"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/gulucaptain/MaLiang-Harness/stargazers"><img src="https://img.shields.io/github/stars/gulucaptain/MaLiang-Harness?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a><br/>
        <sub><b>核心标签：</b> <code>Canvas / SVG / Three.js</code> · <code>Persistent Harness</code> · <code>Program-to-Visual Gap</code> · <code>Revision Loop</code></sub><br/><br/>
        针对代码可运行但视觉效果偏离需求的“程序-视觉鸿沟（P2V Gap）”，构建跨 Canvas、SVG、Scene2d 与 Three.js 后端的统一可编程生成框架 MaLiang-Harness，以持久化可执行状态、可追溯编辑轨迹和版本感知视觉校验实现高质量多轮生图与生视频。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2601.17027"><img src="assets/teasers/scigenbench.jpg" width="480" alt="scigenbench"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2601.17027"><b>Scientific Image Synthesis: Benchmarking, Methodologies, and Downstream Utility (ImgCoder)</b></a><br/>
        <img src="https://img.shields.io/badge/ECCV%202026-4F46E5?style=flat-square" alt="ECCV 2026"/> <code>2026.01</code> <a href="https://arxiv.org/abs/2601.17027"><img src="https://img.shields.io/badge/arXiv-2601.17027-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/SciGenBench/SciGenBench"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/SciGenBench/SciGenBench/stargazers"><img src="https://img.shields.io/github/stars/SciGenBench/SciGenBench?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://scigenbench.github.io/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>核心标签：</b> <code>Python Graphics</code> · <code>ImgCoder</code> · <code>SciGenBench</code> · <code>Verifiable Synthesis</code></sub><br/><br/>
        提出科学图像合成基准 SciGenBench 与编程式生成框架 ImgCoder，将科学概念推理规划与确定性 Python 绘图代码执行解耦，大幅提升科学配图的逻辑严密性与事实准确性。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2511.00391"><img src="assets/teasers/vincicoder.jpg" width="480" alt="vincicoder"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2511.00391"><b>VinciCoder: Unifying Multimodal Code Generation via Coarse-to-fine Visual Reinforcement Learning</b></a><br/>
        <img src="https://img.shields.io/badge/EMNLP%202026-EA580C?style=flat-square" alt="EMNLP 2026"/> <code>2025.11</code> <a href="https://arxiv.org/abs/2511.00391"><img src="https://img.shields.io/badge/arXiv-2511.00391-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/DocTron-hub/VinciCoder"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/DocTron-hub/VinciCoder/stargazers"><img src="https://img.shields.io/github/stars/DocTron-hub/VinciCoder?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a><br/>
        <sub><b>核心标签：</b> <code>Multimodal Code</code> · <code>Coarse-to-Fine Visual RL</code> · <code>SVG / Web / Charts</code> · <code>Self-Refinement</code></sub><br/><br/>
        提出由粗到精的视觉强化学习（Coarse-to-fine Visual RL）框架 VinciCoder，在统一模型中联合优化语法可执行性与渲染视觉细粒度保真度，覆盖矢量图形、统计图表与前端页面生成。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2510.23538"><img src="assets/teasers/januscoder.jpg" width="480" alt="januscoder"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2510.23538"><b>JanusCoder: Towards a Foundational Visual-Programmatic Interface for Code Intelligence</b></a><br/>
        <img src="https://img.shields.io/badge/ICLR%202026-0D9488?style=flat-square" alt="ICLR 2026"/> <code>2025.10</code> <a href="https://arxiv.org/abs/2510.23538"><img src="https://img.shields.io/badge/arXiv-2510.23538-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/InternLM/JanusCoder"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/InternLM/JanusCoder/stargazers"><img src="https://img.shields.io/github/stars/InternLM/JanusCoder?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://huggingface.co/collections/internlm/januscoder"><img src="https://img.shields.io/badge/HuggingFace-Resource-FFD21E?style=flat-square&amp;logo=huggingface&amp;logoColor=000" alt="HuggingFace"/></a><br/>
        <sub><b>核心标签：</b> <code>Visual-Programmatic Foundation</code> · <code>JanusCode-800K</code> · <code>UI / Charts / Animation</code> · <code>Open Weights</code></sub><br/><br/>
        构建面向多模态代码智能的“视觉-程序接口”开源基座模型系列（JanusCoder 与 JanusCoderV）及大规模语料 JanusCode-800K，统一支持文生视觉代码、图生代码重建与交互式可视化生成。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2509.05208"><img src="assets/teasers/sgp_genbench.jpg" width="480" alt="sgp_genbench"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2509.05208"><b>Symbolic Graphics Programming with Large Language Models (SGP-GenBench &amp; SGP-RL)</b></a><br/>
        <img src="https://img.shields.io/badge/TMLR%202026-059669?style=flat-square" alt="TMLR 2026"/> <code>2025.09</code> <a href="https://arxiv.org/abs/2509.05208"><img src="https://img.shields.io/badge/arXiv-2509.05208-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/Sphere-AI-Lab/SGP-RL"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/Sphere-AI-Lab/SGP-RL/stargazers"><img src="https://img.shields.io/github/stars/Sphere-AI-Lab/SGP-RL?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://spherelab.ai/SGP-Gen/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>核心标签：</b> <code>Symbolic Graphics</code> · <code>SVG</code> · <code>RLVR</code> · <code>SigLIP + DINO Rewards</code></sub><br/><br/>
        以符号图形编程（SGP）为切入点系统评测大模型的视觉世界建模能力（SGP-GenBench），并提出结合可渲染格式门控与 SigLIP/DINO 跨模态对齐奖励的强化学习方法，使 7B 开源模型在复杂组合生图上媲美前沿闭源模型。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2508.09945"><img src="assets/teasers/viscodex.jpg" width="480" alt="viscodex"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2508.09945"><b>VisCodex: Unified Multimodal Code Generation via Merging Vision and Coding Models</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202025-64748B?style=flat-square" alt="arXiv 2025"/> <code>2025.08</code> <a href="https://arxiv.org/abs/2508.09945"><img src="https://img.shields.io/badge/arXiv-2508.09945-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/JackLingjie/VisCodex"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/JackLingjie/VisCodex/stargazers"><img src="https://img.shields.io/github/stars/JackLingjie/VisCodex?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a><br/>
        <sub><b>核心标签：</b> <code>Model Merging</code> · <code>Multimodal Coding</code> · <code>Rendered Artifacts</code> · <code>Instruction Tuning</code></sub><br/><br/>
        探索通过参数空间模型融合（Model Merging）将强代码大模型与多模态视觉语言模型结合，配合跨领域渲染产物指令微调，实现兼顾底层编程实力与视觉代码生成能力的统一模型 VisCodex。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2411.17673"><img src="assets/teasers/sketchagent.jpg" width="480" alt="sketchagent"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2411.17673"><b>SketchAgent: Language-Driven Sequential Sketch Generation</b></a><br/>
        <img src="https://img.shields.io/badge/CVPR%202025-2563EB?style=flat-square" alt="CVPR 2025"/> <code>2024.11</code> <a href="https://arxiv.org/abs/2411.17673"><img src="https://img.shields.io/badge/arXiv-2411.17673-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/yael-vinker/sketchagent"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/yael-vinker/sketchagent/stargazers"><img src="https://img.shields.io/github/stars/yael-vinker/sketchagent?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://yael-vinker.github.io/sketch_agent/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>核心标签：</b> <code>Sequential Stroke DSL</code> · <code>In-Context Sketching</code> · <code>Interactive Editing</code> · <code>Training-Free</code></sub><br/><br/>
        设计一套面向现成多模态大模型的直观坐标笔触语言，无需额外训练即可通过上下文学习实现逐笔顺序矢量速写、多轮对话式局部修改以及人机协同绘画。
      </td>
    </tr>
  </tbody>
</table>

<p align="right"><a href="#toc">↑ 返回顶部</a></p>

<a id="paradigm-3"></a>

### 🎨 三、矢量图形与 SVG 代码生成（Vector Graphics & SVG Synthesis）（17 篇）

> 聚焦分辨率无关、结构可编辑的矢量图形生成，涵盖离散参数化 SVG 分词、多模态统一自回归建模、“边思考边绘图（Drawing-with-Thought）”强化学习、渲染自反馈闭环以及扩散分数蒸馏矢量化方法。

<table>
  <thead>
    <tr>
      <th width="52%" align="center">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;主图预览&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</th>
      <th width="48%" align="left">论文信息、开源链接与核心简介</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2612.15631"><img src="assets/teasers/qwen_svg.jpg" width="480" alt="qwen_svg"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2612.15631"><b>Qwen-SVG: Unified Vision-Language-Audio Generation via Pure Code Representation</b></a><br/>
        <img src="https://img.shields.io/badge/Tech%20Report%202026-0284C7?style=flat-square" alt="Tech Report 2026"/> <code>2026.12</code> <a href="https://arxiv.org/abs/2612.15631"><img src="https://img.shields.io/badge/arXiv-2612.15631-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/QwenLM/Qwen-SVG"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/QwenLM/Qwen-SVG/stargazers"><img src="https://img.shields.io/github/stars/QwenLM/Qwen-SVG?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a><br/>
        <sub><b>核心标签：</b> <code>Pure Code Representation</code> · <code>SVG + CSS Motion + MDCT Audio</code> · <code>Multilingual Calligraphy</code> · <code>Unified Multimodal</code></sub><br/><br/>
        通义团队发布的纯代码多模态统一生成工作：将排版与书法轮廓（CodeLanguage）、复杂光影矢量图（CodeImage）、关键帧动画（CodeVideo）、字幕以及经浏览器内联 JavaScript 解码合成的量化 MDCT 音频（CodeAudio）全部统一在单个可直接打开的可编辑 SVG 源码文件中。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2609.25270"><img src="assets/teasers/ruler_svg.jpg" width="480" alt="ruler_svg"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2609.25270"><b>RULER: Instance-aware Rubric Rewards for SVG Generation</b></a><br/>
        <img src="https://img.shields.io/badge/EMNLP%20Findings%202026-EA580C?style=flat-square" alt="EMNLP Findings 2026"/> <code>2026.09</code> <a href="https://arxiv.org/abs/2609.25270"><img src="https://img.shields.io/badge/arXiv-2609.25270-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/HangyuRan/RULER"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/HangyuRan/RULER/stargazers"><img src="https://img.shields.io/github/stars/HangyuRan/RULER?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://hangyuran.github.io/RULER/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>核心标签：</b> <code>SVG</code> · <code>Instance-Aware Rubrics</code> · <code>Reinforcement Learning</code> · <code>Fine-Grained Alignment</code></sub><br/><br/>
        针对全局图像相似度奖励难以捕捉细粒度语义的问题，提出实例感知的动态评分准则（RULER），为每条提示词自动构建专属视觉核验项以指导文生 SVG 的强化学习优化。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2609.14657"><img src="assets/teasers/comp_svg.jpg" width="480" alt="comp_svg"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2609.14657"><b>Compositional SVG Generation via VLM-Driven Hierarchical Semantic Parsing</b></a><br/>
        <img src="https://img.shields.io/badge/EMNLP%202026-EA580C?style=flat-square" alt="EMNLP 2026"/> <code>2026.09</code> <a href="https://arxiv.org/abs/2609.14657"><img src="https://img.shields.io/badge/arXiv-2609.14657-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a><br/>
        <sub><b>核心标签：</b> <code>Compositional SVG</code> · <code>Hierarchical Parsing</code> · <code>Semantic Grouping</code> · <code>Editable Parts</code></sub><br/><br/>
        利用多模态大模型对待生成场景进行层级化语义解析，按部件树自底向上生成并组装结构化分组 <code>&amp;lt;g&amp;gt;</code> 的 SVG 程序，避免扁平路径混杂并保障局部语义可编辑性。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2604.20730"><img src="assets/teasers/render_in_the_loop.jpg" width="480" alt="render_in_the_loop"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2604.20730"><b>Render-in-the-Loop: Vector Graphics Generation via Visual Self-Feedback</b></a><br/>
        <img src="https://img.shields.io/badge/ECCV%202026-4F46E5?style=flat-square" alt="ECCV 2026"/> <code>2026.04</code> <a href="https://arxiv.org/abs/2604.20730"><img src="https://img.shields.io/badge/arXiv-2604.20730-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a><br/>
        <sub><b>核心标签：</b> <code>SVG</code> · <code>Render-in-the-Loop</code> · <code>Visual Self-Feedback</code> · <code>Incremental Canvas</code></sub><br/><br/>
        打破开环一次性吐出数千个 SVG Token 的盲写瓶颈，在代码生成过程中交错插入中间画布实时渲染图作为视觉自反馈，有效消除复杂矢量图中的遮挡错位与几何漂移。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2604.05072"><img src="assets/teasers/hivg.jpg" width="480" alt="hivg"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2604.05072"><b>Hierarchical SVG Tokenization: Learning Compact Visual Programs for Scalable Vector Graphics Modeling (HiVG)</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.04</code> <a href="https://arxiv.org/abs/2604.05072"><img src="https://img.shields.io/badge/arXiv-2604.05072-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/ximinng/HiVG"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/ximinng/HiVG/stargazers"><img src="https://img.shields.io/github/stars/ximinng/HiVG?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://hy-hivg.github.io/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>核心标签：</b> <code>Hierarchical SVG Tokens</code> · <code>Compact Programs</code> · <code>Geometry-Aware</code> · <code>Long-Horizon SVG</code></sub><br/><br/>
        针对复杂矢量图形 XML 序列过长的建模难题，提出几何感知的层级化 SVG 分词机制（HiVG），将冗长路径指令压缩为紧凑的视觉程序表示以支撑高复杂度矢量生成。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2603.09312"><img src="assets/teasers/introsvg.jpg" width="480" alt="introsvg"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2603.09312"><b>IntroSVG: Learning from Rendering Feedback for Text-to-SVG Generation via an Introspective Generator–Critic Framework</b></a><br/>
        <img src="https://img.shields.io/badge/CVPR%202026-2563EB?style=flat-square" alt="CVPR 2026"/> <code>2026.03</code> <a href="https://arxiv.org/abs/2603.09312"><img src="https://img.shields.io/badge/arXiv-2603.09312-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/gitcat-404/IntroSVG"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/gitcat-404/IntroSVG/stargazers"><img src="https://img.shields.io/github/stars/gitcat-404/IntroSVG?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://gitcat-404.github.io/IntroSVGProject/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>核心标签：</b> <code>Text-to-SVG</code> · <code>Generator-Critic</code> · <code>DPO</code> · <code>Introspective Loop</code></sub><br/><br/>
        将 SVG 生成器与渲染评审器统一于单一多模态大模型中，通过包含生成、诊断与修正轨迹的监督微调与 DPO 偏好对齐，实现推理阶段自省式的“起草→渲染→自评→修正”闭环。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2512.10894"><img src="assets/teasers/duetsvg.jpg" width="480" alt="duetsvg"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2512.10894"><b>DuetSVG: Unified Multimodal SVG Generation with Internal Visual Guidance</b></a><br/>
        <img src="https://img.shields.io/badge/CVPR%202026-2563EB?style=flat-square" alt="CVPR 2026"/> <code>2025.12</code> <a href="https://arxiv.org/abs/2512.10894"><img src="https://img.shields.io/badge/arXiv-2512.10894-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://intchous.github.io/DuetSVG-site"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>核心标签：</b> <code>Image + SVG Tokens</code> · <code>Internal Visual Guidance</code> · <code>Test-Time Scaling</code> · <code>SVG Editing</code></sub><br/><br/>
        提出端到端联合预测离散图像 Token 与 SVG 代码 Token 的多模态统一模型 DuetSVG，利用模型内生预测的视觉信号引导矢量解码与测试时扩展，同时支持文生 SVG、图生 SVG 与指令式 SVG 编辑。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2510.22684"><img src="assets/teasers/robosvg.jpg" width="480" alt="robosvg"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2510.22684"><b>RoboSVG: A Unified Framework for Interactive SVG Generation with Multi-modal Guidance</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202025-64748B?style=flat-square" alt="arXiv 2025"/> <code>2025.10</code> <a href="https://arxiv.org/abs/2510.22684"><img src="https://img.shields.io/badge/arXiv-2510.22684-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a><br/>
        <sub><b>核心标签：</b> <code>Interactive SVG</code> · <code>Multimodal Guidance</code> · <code>SVG Completion</code> · <code>Coordinate Control</code></sub><br/><br/>
        构建多模态交互式 SVG 生成框架 RoboSVG，融合文本提示、参考图像与数值空间引导信号，统一支持从零生成、局部补全与交互式矢量创作。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2510.11341"><img src="assets/teasers/internsvg.jpg" width="480" alt="internsvg"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2510.11341"><b>InternSVG: Towards Unified SVG Tasks with Multimodal Large Language Models</b></a><br/>
        <img src="https://img.shields.io/badge/ICLR%202026-0D9488?style=flat-square" alt="ICLR 2026"/> <code>2025.10</code> <a href="https://arxiv.org/abs/2510.11341"><img src="https://img.shields.io/badge/arXiv-2510.11341-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/hmwang2002/InternSVG"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/hmwang2002/InternSVG/stargazers"><img src="https://img.shields.io/github/stars/hmwang2002/InternSVG?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://hmwang2002.github.io/release/internsvg/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>核心标签：</b> <code>Unified SVG MLLM</code> · <code>Static &amp; Animated SVG</code> · <code>SAgoge Dataset</code> · <code>SArena Benchmark</code></sub><br/><br/>
        发布涵盖数据集（SAgoge）、评测基准（SArena）与统一多模态模型的 InternSVG 体系，引入专用 SVG 词表初始化与由简入繁的两阶段课程学习，在静态插画、科学图表与动态 SVG 动画的理解、编辑与生成上实现正向迁移。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2509.24299"><img src="assets/teasers/svgthinker.jpg" width="480" alt="svgthinker"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2509.24299"><b>SVGThinker: Instruction-Aligned and Reasoning-Driven Text-to-SVG Generation</b></a><br/>
        <img src="https://img.shields.io/badge/ACM%20MM%202025-D97706?style=flat-square" alt="ACM MM 2025"/> <code>2025.09</code> <a href="https://arxiv.org/abs/2509.24299"><img src="https://img.shields.io/badge/arXiv-2509.24299-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a><br/>
        <sub><b>核心标签：</b> <code>Text-to-SVG</code> · <code>Stepwise Reasoning</code> · <code>Incremental Rendering</code> · <code>Instruction Alignment</code></sub><br/><br/>
        将分步设计推理链与画家算法式的 SVG 图元逐层构建顺序严格对齐，显著提升复杂指令下矢量图形的层次遮挡合理性与语义一致性。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2508.09168"><img src="assets/teasers/svgen.jpg" width="480" alt="svgen"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2508.09168"><b>SVGen: Interpretable Vector Graphics Generation with Large Language Models</b></a><br/>
        <img src="https://img.shields.io/badge/ACM%20MM%202025-D97706?style=flat-square" alt="ACM MM 2025"/> <code>2025.08</code> <a href="https://arxiv.org/abs/2508.09168"><img src="https://img.shields.io/badge/arXiv-2508.09168-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/gitcat-404/SVGen"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/gitcat-404/SVGen/stargazers"><img src="https://img.shields.io/github/stars/gitcat-404/SVGen?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a><br/>
        <sub><b>核心标签：</b> <code>SVG-1M Dataset</code> · <code>Curriculum Learning</code> · <code>CoT + RL</code> · <code>Interpretable SVG</code></sub><br/><br/>
        构建百万级图文-矢量配对语料 SVG-1M，结合课程学习、思维链规划与强化学习微调代码大模型，实现从自然语言直接生成结构清晰、人类可读的 SVG 源码。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2505.24499"><img src="assets/teasers/reasonsvg.jpg" width="480" alt="reasonsvg"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2505.24499"><b>Reason-SVG: Enhancing Structured Reasoning for Vector Graphics Generation with Reinforcement Learning</b></a><br/>
        <img src="https://img.shields.io/badge/CVPR%202026-2563EB?style=flat-square" alt="CVPR 2026"/> <code>2025.05</code> <a href="https://arxiv.org/abs/2505.24499"><img src="https://img.shields.io/badge/arXiv-2505.24499-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://ximinng.github.io/ReasonSVGProject/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>核心标签：</b> <code>Drawing-with-Thought</code> · <code>GRPO</code> · <code>Hybrid Visual Reward</code> · <code>SVGX-DwT-10k</code></sub><br/><br/>
        首创“边思考边绘图（Drawing-with-Thought, DwT）”范式，使模型在输出 SVG 代码前显式生成部件分解与布局推理，并通过混合结构有效性、语义对齐与美学奖励的 GRPO 强化学习实现 99.8% 语法有效率与高视觉质量。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2504.06263"><img src="assets/teasers/omnisvg.jpg" width="480" alt="omnisvg"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2504.06263"><b>OmniSVG: A Unified Scalable Vector Graphics Generation Model</b></a><br/>
        <img src="https://img.shields.io/badge/NeurIPS%202025-7C3AED?style=flat-square" alt="NeurIPS 2025"/> <code>2025.04</code> <a href="https://arxiv.org/abs/2504.06263"><img src="https://img.shields.io/badge/arXiv-2504.06263-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/OmniSVG/OmniSVG"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/OmniSVG/OmniSVG/stargazers"><img src="https://img.shields.io/github/stars/OmniSVG/OmniSVG?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://omnisvg.github.io/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a> <a href="https://huggingface.co/OmniSVG"><img src="https://img.shields.io/badge/HuggingFace-Resource-FFD21E?style=flat-square&amp;logo=huggingface&amp;logoColor=000" alt="HuggingFace"/></a><br/>
        <sub><b>核心标签：</b> <code>Parameterized SVG Tokens</code> · <code>VLM Backbone</code> · <code>MMSVG-2M</code> · <code>Icons to Illustrations</code></sub><br/><br/>
        基于预训练多模态大模型将 SVG 绘图命令与坐标参数化为紧凑离散 Token 序列，并开源两百万规模多模态矢量数据集 MMSVG-2M，首次在统一自回归框架下打通从简约图标到复杂彩色插画与角色的高质量端到端生成。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2501.03992"><img src="assets/teasers/neuralsvg.jpg" width="480" alt="neuralsvg"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2501.03992"><b>NeuralSVG: An Implicit Representation for Text-to-Vector Generation</b></a><br/>
        <img src="https://img.shields.io/badge/ICCV%202025-1D4ED8?style=flat-square" alt="ICCV 2025"/> <code>2025.01</code> <a href="https://arxiv.org/abs/2501.03992"><img src="https://img.shields.io/badge/arXiv-2501.03992-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/SagiPolaczek/NeuralSVG"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/SagiPolaczek/NeuralSVG/stargazers"><img src="https://img.shields.io/github/stars/SagiPolaczek/NeuralSVG?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://sagipolaczek.github.io/NeuralSVG/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>核心标签：</b> <code>Implicit Neural SVG</code> · <code>SDS Optimization</code> · <code>Ordered Layers</code> · <code>Aspect-Ratio Control</code></sub><br/><br/>
        利用隐式神经表示（MLP）结合分数蒸馏采样与层丢弃正则化对整幅矢量场景建模，支持在推理阶段灵活调控笔画层数、配色方案与画布长宽比，生成层次分明的可编辑矢量作品。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2412.11102"><img src="assets/teasers/llm4svg.jpg" width="480" alt="llm4svg"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2412.11102"><b>LLM4SVG: Empowering LLMs to Understand and Generate Complex Vector Graphics</b></a><br/>
        <img src="https://img.shields.io/badge/CVPR%202025-2563EB?style=flat-square" alt="CVPR 2025"/> <code>2024.12</code> <a href="https://arxiv.org/abs/2412.11102"><img src="https://img.shields.io/badge/arXiv-2412.11102-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/ximinng/LLM4SVG"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/ximinng/LLM4SVG/stargazers"><img src="https://img.shields.io/github/stars/ximinng/LLM4SVG?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://ximinng.github.io/LLM4SVGProject/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>核心标签：</b> <code>Semantic SVG Tokens</code> · <code>SVGX-SFT-580K</code> · <code>SVG Understanding &amp; Gen</code> · <code>Modular LLM</code></sub><br/><br/>
        引入 55 个可学习 SVG 语义标记与结构化坐标编码模块，并构建 58 万条指令微调数据 SVGX-SFT，赋予大语言模型精确理解与生成复杂矢量图元序列的能力。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2411.17832"><img src="assets/teasers/svgdreamer.jpg" width="480" alt="svgdreamer"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2411.17832"><b>SVGDreamer &amp; SVGDreamer++: Advancing Editability and Diversity in Text-Guided SVG Generation</b></a><br/>
        <img src="https://img.shields.io/badge/CVPR%202024%20/%20TPAMI%202025-2563EB?style=flat-square" alt="CVPR 2024 / TPAMI 2025"/> <code>2024.11</code> <a href="https://arxiv.org/abs/2411.17832"><img src="https://img.shields.io/badge/arXiv-2411.17832-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/ximinng/SVGDreamer"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/ximinng/SVGDreamer/stargazers"><img src="https://img.shields.io/github/stars/ximinng/SVGDreamer?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://ximinng.github.io/SVGDreamer-project/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>核心标签：</b> <code>DiffVG Optimization</code> · <code>Semantic Component-Driven</code> · <code>Vectorized Particle VSD</code> · <code>6 Vector Styles</code></sub><br/><br/>
        通过语义驱动组件分解（SIVE）与矢量化粒子变分分数蒸馏（VPSD）将扩散模型先验提炼为前景背景解耦的多风格可编辑 SVG 路径，涵盖扁平图标、手绘速写、低多边形等六大矢量风格。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2304.14400"><img src="assets/teasers/iconshop.jpg" width="480" alt="iconshop"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2304.14400"><b>IconShop: Text-Guided Vector Icon Synthesis with Autoregressive Transformers</b></a><br/>
        <img src="https://img.shields.io/badge/SIGGRAPH%20Asia%202023-DB2777?style=flat-square" alt="SIGGRAPH Asia 2023"/> <code>2023.04</code> <a href="https://arxiv.org/abs/2304.14400"><img src="https://img.shields.io/badge/arXiv-2304.14400-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/kingnobro/IconShop"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/kingnobro/IconShop/stargazers"><img src="https://img.shields.io/github/stars/kingnobro/IconShop?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://icon-shop.github.io/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>核心标签：</b> <code>Autoregressive SVG</code> · <code>Sequential Path Tokens</code> · <code>Text-to-Icon</code> · <code>Mask Infilling</code></sub><br/><br/>
        早期自回归文生矢量图形的奠基工作之一，将二维 SVG Bézier 路径指令序列化并与文本提示拼入统一因果 Transformer，实现快速文生矢量图标与局部掩码补全。
      </td>
    </tr>
  </tbody>
</table>

<p align="right"><a href="#toc">↑ 返回顶部</a></p>

<a id="paradigm-4"></a>

### 🔄 四、视觉转代码与逆向图形学重建（Vision-to-Code & Inverse Graphics）（12 篇）

> 将扁平像素观测逆向重构为可执行、可局部编辑的源程序（`SVG`、`HTML`、`Three.js`、`Blender`），核心技术包括高分辨率光学视觉压缩、DINO/深度视觉一致性强化学习（Agentic RL）以及渲染残差图闭环自修正。

<table>
  <thead>
    <tr>
      <th width="52%" align="center">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;主图预览&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</th>
      <th width="48%" align="left">论文信息、开源链接与核心简介</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://unlimited-svg.github.io/"><img src="assets/teasers/unlimited_svg.jpg" width="480" alt="unlimited_svg"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://unlimited-svg.github.io/"><b>Unlimited-SVG: Trace On — Projection of Visual Worlds into SVG-Anything</b></a><br/>
        <img src="https://img.shields.io/badge/Tech%20Release%202026-0EA5E9?style=flat-square" alt="Tech Release 2026"/> <code>2026.12</code> <a href="https://github.com/baidu/Unlimited-SVG"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/baidu/Unlimited-SVG/stargazers"><img src="https://img.shields.io/github/stars/baidu/Unlimited-SVG?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://unlimited-svg.github.io/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a> <a href="https://huggingface.co/baidu/Unlimited-SVG"><img src="https://img.shields.io/badge/HuggingFace-Resource-FFD21E?style=flat-square&amp;logo=huggingface&amp;logoColor=000" alt="HuggingFace"/></a><br/>
        <sub><b>核心标签：</b> <code>Image-to-SVG</code> · <code>1024 Optical Tokens</code> · <code>0.5B Active MoE</code> · <code>10K+ SVG Tokens</code></sub><br/><br/>
        百度 ERNIE 多模态团队开源的超长序列图生可编辑 SVG 模型：输入侧借助光学压缩编码器将 2048×2048 高清全图压缩为仅 1024 个视觉 Token 并完整保留细线与微小文字坐标，解码侧采用每 Token 仅激活约 0.5B 参数的轻量 MoE 架构，实时稳定生成超过 10,000 Token 的分层可编辑 SVG。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2611.40817"><img src="assets/teasers/codingdino.jpg" width="480" alt="codingdino"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2611.40817"><b>CodingDINO: Learning to Represent What We See as Code with Agentic Reinforcement Learning</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.11</code> <a href="https://arxiv.org/abs/2611.40817"><img src="https://img.shields.io/badge/arXiv-2611.40817-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/Skywalker-yqz/CodingDINO"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/Skywalker-yqz/CodingDINO/stargazers"><img src="https://img.shields.io/github/stars/Skywalker-yqz/CodingDINO?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://skywalker-yqz.github.io/CodingDINO/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a> <a href="https://huggingface.co/Skywalker0410/CodingDINO"><img src="https://img.shields.io/badge/HuggingFace-Resource-FFD21E?style=flat-square&amp;logo=huggingface&amp;logoColor=000" alt="HuggingFace"/></a><br/>
        <sub><b>核心标签：</b> <code>SVG / HTML / Three.js / Blender</code> · <code>Agentic RL (GRPO)</code> · <code>DINO + Depth Consistency</code> · <code>2D / 3D / Video</code></sub><br/><br/>
        将 DINO 自监督“视角一致性”思想从隐式浮点特征拓展至可执行代码表征：通过支持 SVG、HTML、Three.js、Blender 与动画的统一执行渲染环境（Harness），利用冻结 DINO 特征与相对深度一致性奖励进行多轮智能体强化学习（GRPO），在 6 大 2D/3D/视频转代码基准的 12 项核心指标中斩获 10 项第一，且单次直出变体无须渲染反馈即可保留 85.4% 性能。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2611.15941"><img src="assets/teasers/lang_svg.jpg" width="480" alt="lang_svg"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2611.15941"><b>Lang-SVG: Hierarchical Image Vectorization with Language Priors</b></a><br/>
        <img src="https://img.shields.io/badge/NeurIPS%202026-7C3AED?style=flat-square" alt="NeurIPS 2026"/> <code>2026.11</code> <a href="https://arxiv.org/abs/2611.15941"><img src="https://img.shields.io/badge/arXiv-2611.15941-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://xiliu8006.github.io/Lang-SVG/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>核心标签：</b> <code>Hierarchical SVG</code> · <code>Image Vectorization</code> · <code>Language Priors</code> · <code>Part-Level Editing</code></sub><br/><br/>
        引入视觉-语言语义先验引导图像矢量化，将栅格图像逆向重建为带有语义标签的“物体-部件”多层级 SVG 树结构，支持按语义分组点选与无伪影局部编辑。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2608.00548"><img src="assets/teasers/drawai.jpg" width="480" alt="drawai"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2608.00548"><b>DrawAI: Agentic Benchmark and Workflow for Making Raster Images Editable</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.08</code> <a href="https://arxiv.org/abs/2608.00548"><img src="https://img.shields.io/badge/arXiv-2608.00548-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/Renaissance-Mind/DrawAI"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/Renaissance-Mind/DrawAI/stargazers"><img src="https://img.shields.io/github/stars/Renaissance-Mind/DrawAI?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://drawai.renaissancemind.ai/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>核心标签：</b> <code>Raster-to-Editable</code> · <code>SVG / PPTX</code> · <code>Formulas &amp; Text Boxes</code> · <code>DrawAI-Bench</code></sub><br/><br/>
        提出面向“扁平位图转可编辑文档”的智能体基准与工作流 DrawAI，将不可编辑的科研配图、幻灯片与海报位图精准还原为文本框、公式与矢量图形独立可改的 SVG / PPTX 工程文件。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2607.27699"><img src="assets/teasers/refinesvg.jpg" width="480" alt="refinesvg"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2607.27699"><b>RefineSVG: Visual Feedback-Driven Reinforcement Learning for Image-to-SVG Generation</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.07</code> <a href="https://arxiv.org/abs/2607.27699"><img src="https://img.shields.io/badge/arXiv-2607.27699-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/liuxiaobo66/RefineSVG"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/liuxiaobo66/RefineSVG/stargazers"><img src="https://img.shields.io/github/stars/liuxiaobo66/RefineSVG?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a><br/>
        <sub><b>核心标签：</b> <code>Image-to-SVG</code> · <code>Diff-Map Feedback</code> · <code>52% Token Compression</code> · <code>Agentic RL</code></sub><br/><br/>
        构建基于视觉残差图（Diff-Map）的闭环图生 SVG 自修正框架 RefineSVG，设计专用语义词表将 SVG Token 序列压缩超 52%，并通过端到端强化学习对齐“渲染-比对-修正”交互策略。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2606.31732"><img src="assets/teasers/unicoder.jpg" width="480" alt="unicoder"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2606.31732"><b>UniCoder: Unified Visual-to-Code Generation via Symbolic Rewards and Reference-Guided Code Optimization</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.06</code> <a href="https://arxiv.org/abs/2606.31732"><img src="https://img.shields.io/badge/arXiv-2606.31732-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/JimmyZhengyz/unicoder"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/JimmyZhengyz/unicoder/stargazers"><img src="https://img.shields.io/github/stars/JimmyZhengyz/unicoder?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a><br/>
        <sub><b>核心标签：</b> <code>Unified Visual-to-Code</code> · <code>Symbolic Rewards</code> · <code>SVG / Plots / HTML</code> · <code>RL Optimization</code></sub><br/><br/>
        打通 SVG 矢量化、科学图表复现与网页截图转代码的统一视觉转代码训练框架 UniCoder，结合符号结构奖励与参考引导的代码策略优化提升跨领域重建精度。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2603.24575"><img src="assets/teasers/vfig.jpg" width="480" alt="vfig"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2603.24575"><b>VFIG: Vectorizing Complex Figures in SVG with Vision-Language Models</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.03</code> <a href="https://arxiv.org/abs/2603.24575"><img src="https://img.shields.io/badge/arXiv-2603.24575-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/RAIVNLab/VFig"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/RAIVNLab/VFig/stargazers"><img src="https://img.shields.io/github/stars/RAIVNLab/VFig?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://vfig-proj.github.io/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>核心标签：</b> <code>Complex Figures to SVG</code> · <code>VFIG-Data &amp; VFIG-Bench</code> · <code>Editable Primitives</code> · <code>Structural Fidelity</code></sub><br/><br/>
        推出复杂图形矢量化数据集 VFIG-Data 与评测基准 VFIG-Bench，训练视觉语言模型使用规范可编辑的基础几何图元与连接线（而非琐碎拟合曲线）高保真重建复杂科学图形。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2601.11109"><img src="assets/teasers/vig_agent.jpg" width="480" alt="vig_agent"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2601.11109"><b>VIGA: Vision-as-Inverse-Graphics Agent via Interleaved Multimodal Reasoning</b></a><br/>
        <img src="https://img.shields.io/badge/ECCV%202026-4F46E5?style=flat-square" alt="ECCV 2026"/> <code>2026.01</code> <a href="https://arxiv.org/abs/2601.11109"><img src="https://img.shields.io/badge/arXiv-2601.11109-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/Fugtemypt123/VIGA"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/Fugtemypt123/VIGA/stargazers"><img src="https://img.shields.io/github/stars/Fugtemypt123/VIGA?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://fugtemypt123.github.io/VIGA-website/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>核心标签：</b> <code>Inverse Graphics Agent</code> · <code>Interleaved Reasoning</code> · <code>2D / 3D Scene Code</code> · <code>Render Verification</code></sub><br/><br/>
        将视觉理解与重建建模为交错式逆向图形学推理（VIGA），智能体在编写可执行场景代码、触发引擎渲染与多模态视觉比对之间交替迭代，将栅格观测还原为可编辑程序。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2511.02778"><img src="assets/teasers/vcode.jpg" width="480" alt="vcode"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2511.02778"><b>VCode: A Multimodal Coding Benchmark with SVG as Symbolic Visual Representation (VCoder)</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202025-64748B?style=flat-square" alt="arXiv 2025"/> <code>2025.11</code> <a href="https://arxiv.org/abs/2511.02778"><img src="https://img.shields.io/badge/arXiv-2511.02778-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/CSU-JPG/VCode"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/CSU-JPG/VCode/stargazers"><img src="https://img.shields.io/github/stars/CSU-JPG/VCode?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://csu-jpg.github.io/VCode/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>核心标签：</b> <code>Symbolic Visual Representation</code> · <code>CodeVQA</code> · <code>VCoder Agent</code> · <code>Tool-Augmented Revision</code></sub><br/><br/>
        倡导将 SVG 代码作为紧凑可解释的符号化视觉表征，提出通过下游问答保真度衡量编码质量的 CodeVQA 协议及融合检测/OCR 工具辅助与多轮修订推理的智能体框架 VCoder。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2505.23740"><img src="assets/teasers/layerpeeler.jpg" width="480" alt="layerpeeler"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2505.23740"><b>LayerPeeler: Autoregressive Peeling for Layer-wise Image Vectorization</b></a><br/>
        <img src="https://img.shields.io/badge/SIGGRAPH%20Asia%202025-DB2777?style=flat-square" alt="SIGGRAPH Asia 2025"/> <code>2025.05</code> <a href="https://arxiv.org/abs/2505.23740"><img src="https://img.shields.io/badge/arXiv-2505.23740-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/kingnobro/LayerPeeler"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/kingnobro/LayerPeeler/stargazers"><img src="https://img.shields.io/github/stars/kingnobro/LayerPeeler?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://layerpeeler.github.io/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>核心标签：</b> <code>Layer-Wise Vectorization</code> · <code>Autoregressive Peeling</code> · <code>Occlusion Completion</code> · <code>Clean Topology</code></sub><br/><br/>
        提出自回归“逐层剥离（Peeling）”图像矢量化范式：依次识别最顶层未遮挡图元、矢量化移除并对底层遮挡区域做图像补全，逆向恢复符合设计师绘图逻辑的干净分层矢量路径。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2505.20793"><img src="assets/teasers/rlrf.jpg" width="480" alt="rlrf"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2505.20793"><b>RLRF: Rendering-Aware Reinforcement Learning for Vector Graphics Generation</b></a><br/>
        <img src="https://img.shields.io/badge/NeurIPS%202025-7C3AED?style=flat-square" alt="NeurIPS 2025"/> <code>2025.05</code> <a href="https://arxiv.org/abs/2505.20793"><img src="https://img.shields.io/badge/arXiv-2505.20793-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a><br/>
        <sub><b>核心标签：</b> <code>RL from Rendering Feedback</code> · <code>Autoregressive VLM</code> · <code>SVG Rollouts</code> · <code>Visual Reward</code></sub><br/><br/>
        针对离散 SVG Token 自回归生成无法直接反向传播渲染梯度的问题，提出基于渲染反馈的强化学习（RLRF），对采样生成的 SVG 代码实际渲染并计算多维视觉保真奖励，显著超越纯监督微调。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2312.11556"><img src="assets/teasers/starvector.jpg" width="480" alt="starvector"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2312.11556"><b>StarVector: Generating Scalable Vector Graphics Code from Images and Text</b></a><br/>
        <img src="https://img.shields.io/badge/CVPR%202025-2563EB?style=flat-square" alt="CVPR 2025"/> <code>2023.12</code> <a href="https://arxiv.org/abs/2312.11556"><img src="https://img.shields.io/badge/arXiv-2312.11556-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/joanrod/star-vector"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/joanrod/star-vector/stargazers"><img src="https://img.shields.io/github/stars/joanrod/star-vector?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://starvector.github.io/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a> <a href="https://huggingface.co/starvector"><img src="https://img.shields.io/badge/HuggingFace-Resource-FFD21E?style=flat-square&amp;logo=huggingface&amp;logoColor=000" alt="HuggingFace"/></a><br/>
        <sub><b>核心标签：</b> <code>Image &amp; Text to SVG</code> · <code>SVG-Stack (2M)</code> · <code>SVG-Bench</code> · <code>Native SVG Primitives</code></sub><br/><br/>
        多模态大模型直接输出原生 SVG 代码的代表性基石工作：构建两百万规模数据集 SVG-Stack 与综合评测集 SVG-Bench，使模型直接预测圆、多边形、文本等紧凑原生图元而非冗余拟合曲线。
      </td>
    </tr>
  </tbody>
</table>

<p align="right"><a href="#toc">↑ 返回顶部</a></p>

<a id="paradigm-5"></a>

### 📐 五、垂直领域结构化视觉代码合成（科研配图 · 统计图表 · 前端界面 · 海报 · 3D场景）（19 篇）

> 涵盖科学矢量插图（`TikZ` / `draw.io`）、数据可视化图表（`Matplotlib` / `Vega-Lite`）、前端界面与 GUI 世界模型（`HTML/CSS`）、学术海报与幻灯片（`PPTX`）以及三维可编程场景（`Blender Python`）的代表性里程碑工作。

<table>
  <thead>
    <tr>
      <th width="52%" align="center">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;主图预览&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</th>
      <th width="48%" align="left">论文信息、开源链接与核心简介</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2612.16979"><img src="assets/teasers/fig_architect.jpg" width="480" alt="fig_architect"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2612.16979"><b>FigArchitect: Multimodal Agent Policies for Native Editable Scientific Figure Generation</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.12</code> <a href="https://arxiv.org/abs/2612.16979"><img src="https://img.shields.io/badge/arXiv-2612.16979-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/SGYSY/FigArchitect"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/SGYSY/FigArchitect/stargazers"><img src="https://img.shields.io/github/stars/SGYSY/FigArchitect?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://sgysy.github.io/figarchitect/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>核心标签：</b> <code>Object-Level Editable Figures</code> · <code>Localized Inspect &amp; Repair</code> · <code>SVG / Shapes / Connectors</code> · <code>FigureBench</code></sub><br/><br/>
        将科研配图建模为原生可编辑对象集合（面板、图形、文本标签、子图与连接线）：渲染自检发现文字拥挤或连线缺失时，智能体仅需定向修改对应局部对象而无需整图重画，在同一 Qwen 基座上将 FigureBench 渲染评分从 7.419 提升至 8.468。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2612.11037"><img src="assets/teasers/paper_avocado.jpg" width="480" alt="paper_avocado"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2612.11037"><b>PaperAvocado: Text-to-SVG Generation for Academic Illustrations</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.12</code> <a href="https://arxiv.org/abs/2612.11037"><img src="https://img.shields.io/badge/arXiv-2612.11037-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a><br/>
        <sub><b>核心标签：</b> <code>Academic Text-to-SVG</code> · <code>Port-Attached Arrow Compiler</code> · <code>Text2SVG-11K &amp; Bench</code> · <code>Topology vs Geometry</code></sub><br/><br/>
        将论文方法文本转化为可编辑 SVG 学术架构图：模型负责预测模块布局与拓扑连接关系，再由编译器将箭头精确吸附至指定端口；评测上创新性地拆解了“箭头几何上有没有接上”与“逻辑上有没有接对”，在 Text2SVG-Bench 上取得 54.56 综合分（超越最强闭源零样本基线 42.58）。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2612.13330"><img src="assets/teasers/exec_verified_nl2vis.jpg" width="480" alt="exec_verified_nl2vis"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2612.13330"><b>Execution-Verified Multiagent Pipelines for Natural Language Visualization Code Generation</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.12</code> <a href="https://arxiv.org/abs/2612.13330"><img src="https://img.shields.io/badge/arXiv-2612.13330-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/arian47/execution-verified-multiagent-nl2vis"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/arian47/execution-verified-multiagent-nl2vis/stargazers"><img src="https://img.shields.io/github/stars/arian47/execution-verified-multiagent-nl2vis?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://openreview.net/forum?id=lypVVJ4SRj"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>核心标签：</b> <code>Execution-Verified NL2Vis</code> · <code>Multi-Agent Chart Code</code> · <code>VisEval</code> · <code>Render Rate vs Semantic Accuracy</code></sub><br/><br/>
        构建带强制运行校验与结构检查的多智能体自然语言转可视化代码（NL2Vis）管线，在 VisEval 实证揭示了“成功出图率（143 vs 140 / 150）”与“图表类型/数据/排序严格正确率（82 vs 81 / 150）”及端到端时延（51s vs 9.3s）之间的关键权衡，强调评测需将可执行率与语义正确率分开报告。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2611.10768"><img src="assets/teasers/blenderforge.jpg" width="480" alt="blenderforge"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2611.10768"><b>BlenderFORGE: Framework for Optimizing Reactive 3D-Graphics Editing Ability of MLLMs</b></a><br/>
        <img src="https://img.shields.io/badge/NeurIPS%202026-7C3AED?style=flat-square" alt="NeurIPS 2026"/> <code>2026.11</code> <a href="https://arxiv.org/abs/2611.10768"><img src="https://img.shields.io/badge/arXiv-2611.10768-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/SenseTime-FVG/BlenderFORGE"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/SenseTime-FVG/BlenderFORGE/stargazers"><img src="https://img.shields.io/github/stars/SenseTime-FVG/BlenderFORGE?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://sensetime-fvg.github.io/BlenderFORGE/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>核心标签：</b> <code>Blender Python</code> · <code>Reactive 3D Editing</code> · <code>Scene-State Verification</code> · <code>MLLM Optimization</code></sub><br/><br/>
        面向多模态大模型的响应式 3D 图形编程与编辑优化框架，结合 Blender Python 执行反馈、多视角渲染图与确定性场景状态校验，大幅提升复杂三维场景编辑可靠性。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2610.22341"><img src="assets/teasers/3dcodeverse.jpg" width="480" alt="3dcodeverse"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2610.22341"><b>3DCodeVerse: Exploring 3D Worlds as Code</b></a><br/>
        <img src="https://img.shields.io/badge/arXiv%202026-64748B?style=flat-square" alt="arXiv 2026"/> <code>2026.10</code> <a href="https://arxiv.org/abs/2610.22341"><img src="https://img.shields.io/badge/arXiv-2610.22341-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/gaoypeng/3dcodeverse"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/gaoypeng/3dcodeverse/stargazers"><img src="https://img.shields.io/github/stars/gaoypeng/3dcodeverse?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://3dcodeverse.com/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a> <a href="https://huggingface.co/datasets/ilabai/3dcodeverse"><img src="https://img.shields.io/badge/HuggingFace-Resource-FFD21E?style=flat-square&amp;logo=huggingface&amp;logoColor=000" alt="HuggingFace"/></a><br/>
        <sub><b>核心标签：</b> <code>Multi-Backend 3D Code</code> · <code>Blender / Three.js / CAD</code> · <code>Multi-Agent DAG</code> · <code>Verified Trajectories</code></sub><br/><br/>
        构建跨 Blender、Three.js 与 CAD 多后端的大规模可执行 3D 代码语料与多智能体有向无环图（DAG）执行框架，支持反馈驱动的三维物体与场景程序合成。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2604.05514"><img src="assets/teasers/omnidiagram.jpg" width="480" alt="omnidiagram"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2604.05514"><b>OmniDiagram: Advancing Unified Diagram Code Generation via Visual Interrogation Reward</b></a><br/>
        <img src="https://img.shields.io/badge/ACL%202026-DC2626?style=flat-square" alt="ACL 2026"/> <code>2026.04</code> <a href="https://arxiv.org/abs/2604.05514"><img src="https://img.shields.io/badge/arXiv-2604.05514-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/Haoyue-Yang/OmniDiagram"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/Haoyue-Yang/OmniDiagram/stargazers"><img src="https://img.shields.io/github/stars/Haoyue-Yang/OmniDiagram?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a><br/>
        <sub><b>核心标签：</b> <code>Multi-Language Diagrams</code> · <code>Mermaid / DOT / TikZ / SVG</code> · <code>Visual Interrogation Reward</code> · <code>RL</code></sub><br/><br/>
        统一跨多种图形语言（Mermaid、Graphviz、TikZ、SVG 等）的图表代码生成，并提出“视觉审讯奖励（Visual Interrogation Reward）”，通过对渲染结果发起针对性视觉问答校验驱动强化学习优化。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2604.01600"><img src="assets/teasers/mm_recoder.jpg" width="480" alt="mm_recoder"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2604.01600"><b>MM-ReCoder: Advancing Chart-to-Code Generation with Reinforcement Learning and Self-Correction</b></a><br/>
        <img src="https://img.shields.io/badge/CVPR%202026-2563EB?style=flat-square" alt="CVPR 2026"/> <code>2026.04</code> <a href="https://arxiv.org/abs/2604.01600"><img src="https://img.shields.io/badge/arXiv-2604.01600-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://zitiantang.github.io/MM-ReCoder"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>核心标签：</b> <code>Chart-to-Code</code> · <code>Python / Matplotlib</code> · <code>RL + Self-Correction</code> · <code>Execution Feedback</code></sub><br/><br/>
        结合代码执行反馈、视觉相似度奖励与多轮自我修正的强化学习框架 MM-ReCoder，显著提升复杂科研统计图表的代码复现精度与样式一致性。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2603.03072"><img src="assets/teasers/tikzilla.jpg" width="480" alt="tikzilla"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2603.03072"><b>TikZilla: Scaling Text-to-TikZ with High-Quality Data and Reinforcement Learning</b></a><br/>
        <img src="https://img.shields.io/badge/ICLR%202026-0D9488?style=flat-square" alt="ICLR 2026"/> <code>2026.03</code> <a href="https://arxiv.org/abs/2603.03072"><img src="https://img.shields.io/badge/arXiv-2603.03072-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/NL2G/TikZilla"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/NL2G/TikZilla/stargazers"><img src="https://img.shields.io/github/stars/NL2G/TikZilla?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://huggingface.co/collections/nllg/tikzilla"><img src="https://img.shields.io/badge/HuggingFace-Resource-FFD21E?style=flat-square&amp;logo=huggingface&amp;logoColor=000" alt="HuggingFace"/></a><br/>
        <sub><b>核心标签：</b> <code>LaTeX / TikZ</code> · <code>Compilation + Visual RL</code> · <code>Scientific Vector Graphics</code> · <code>Open Suite</code></sub><br/><br/>
        通过高质量清洗配对数据与融合 LaTeX 编译门控及渲染语义对齐奖励的强化学习，大幅扩展开源模型在 Text-to-TikZ 科学矢量绘图上的能力上限。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2602.09856"><img src="assets/teasers/code2world.jpg" width="480" alt="code2world"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2602.09856"><b>Code2World: A GUI World Model via Renderable Code Generation</b></a><br/>
        <img src="https://img.shields.io/badge/NeurIPS%202026-7C3AED?style=flat-square" alt="NeurIPS 2026"/> <code>2026.02</code> <a href="https://arxiv.org/abs/2602.09856"><img src="https://img.shields.io/badge/arXiv-2602.09856-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/AMAP-ML/Code2World"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/AMAP-ML/Code2World/stargazers"><img src="https://img.shields.io/github/stars/AMAP-ML/Code2World?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://amap-ml.github.io/Code2World/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a> <a href="https://huggingface.co/GD-ML/Code2World"><img src="https://img.shields.io/badge/HuggingFace-Resource-FFD21E?style=flat-square&amp;logo=huggingface&amp;logoColor=000" alt="HuggingFace"/></a><br/>
        <sub><b>核心标签：</b> <code>Renderable HTML</code> · <code>GUI World Model</code> · <code>Next-Screen Synthesis</code> · <code>AndroidCode</code></sub><br/><br/>
        提出以可渲染 HTML 代码生成代替像素扩散的 GUI 视觉世界模型 Code2World，根据当前界面与用户动作预测下一帧结构化前端代码并确定性渲染为清晰高保真界面图像。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2510.23642"><img src="assets/teasers/viscoder2.jpg" width="480" alt="viscoder2"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2510.23642"><b>VisCoder2: Building Multi-Language Visualization Coding Agents</b></a><br/>
        <img src="https://img.shields.io/badge/ICLR%202026-0D9488?style=flat-square" alt="ICLR 2026"/> <code>2025.10</code> <a href="https://arxiv.org/abs/2510.23642"><img src="https://img.shields.io/badge/arXiv-2510.23642-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/TIGER-AI-Lab/VisCoder2"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/TIGER-AI-Lab/VisCoder2/stargazers"><img src="https://img.shields.io/github/stars/TIGER-AI-Lab/VisCoder2?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://tiger-ai-lab.github.io/VisCoder2/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>核心标签：</b> <code>Python / JS / R / Vega</code> · <code>VisCode-Multi-679K</code> · <code>Visualization Agents</code> · <code>Iterative Repair</code></sub><br/><br/>
        构建覆盖多编程语言与 12 种主流绘图库的 67.9 万可执行语料 VisCode-Multi-679K 及评测集 VisPlotBench，训练具备执行自检与多轮视觉修复能力的数据可视化编程智能体。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2510.11498"><img src="assets/teasers/relook.jpg" width="480" alt="relook"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2510.11498"><b>ReLook: Vision-Grounded RL with a Multimodal LLM Critic for Agentic Web Coding</b></a><br/>
        <img src="https://img.shields.io/badge/ACL%202026-DC2626?style=flat-square" alt="ACL 2026"/> <code>2025.10</code> <a href="https://arxiv.org/abs/2510.11498"><img src="https://img.shields.io/badge/arXiv-2510.11498-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a><br/>
        <sub><b>核心标签：</b> <code>HTML/CSS/JS</code> · <code>Vision-Grounded RL</code> · <code>MLLM Critic</code> · <code>Forced Optimization</code></sub><br/><br/>
        利用多模态大模型视觉评审器提供的截图反馈奖励训练前端视觉编程智能体，并通过拒绝负向修改的 Forced Optimization 机制内化“生成-渲染-诊断-优化”能力。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2508.14879"><img src="assets/teasers/meshcoder.jpg" width="480" alt="meshcoder"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2508.14879"><b>MeshCoder: LLM-Powered Structured Mesh Code Generation from Point Clouds</b></a><br/>
        <img src="https://img.shields.io/badge/NeurIPS%202025-7C3AED?style=flat-square" alt="NeurIPS 2025"/> <code>2025.08</code> <a href="https://arxiv.org/abs/2508.14879"><img src="https://img.shields.io/badge/arXiv-2508.14879-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/InternRobotics/MeshCoder"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/InternRobotics/MeshCoder/stargazers"><img src="https://img.shields.io/github/stars/InternRobotics/MeshCoder?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://daibingquan.github.io/MeshCoder/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>核心标签：</b> <code>Blender Python</code> · <code>Point-Cloud-to-Code</code> · <code>Part-Structured 3D</code> · <code>Editable Parametric Mesh</code></sub><br/><br/>
        将三维点云直接逆向编译为结构清晰、按语义部件组织的 Blender Python 建模脚本，兼具三维物体结构理解与参数化几何编辑能力。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2507.22827"><img src="assets/teasers/screencoder.jpg" width="480" alt="screencoder"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2507.22827"><b>ScreenCoder: Advancing Visual-to-Code Generation for Front-End Automation via Modular Multimodal Agents</b></a><br/>
        <img src="https://img.shields.io/badge/EMNLP%202026-EA580C?style=flat-square" alt="EMNLP 2026"/> <code>2025.07</code> <a href="https://arxiv.org/abs/2507.22827"><img src="https://img.shields.io/badge/arXiv-2507.22827-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/leigest519/ScreenCoder"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/leigest519/ScreenCoder/stargazers"><img src="https://img.shields.io/github/stars/leigest519/ScreenCoder?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://huggingface.co/spaces/Jimmyzheng-10/ScreenCoder"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a> <a href="https://huggingface.co/datasets/leigest519/ScreenBench"><img src="https://img.shields.io/badge/HuggingFace-Resource-FFD21E?style=flat-square&amp;logo=huggingface&amp;logoColor=000" alt="HuggingFace"/></a><br/>
        <sub><b>核心标签：</b> <code>Screenshot-to-HTML</code> · <code>Modular Grounding + Planning</code> · <code>ScreenBench</code> · <code>SFT + RL</code></sub><br/><br/>
        采用模块化多智能体架构将 UI 截图转代码解耦为视觉元素定位、层级布局规划与前端代码生成三阶段，并以此构建合成数据管线驱动开源模型微调与强化学习。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2505.21497"><img src="assets/teasers/paper2poster.jpg" width="480" alt="paper2poster"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2505.21497"><b>Paper2Poster: Towards Multimodal Poster Automation from Scientific Papers</b></a><br/>
        <img src="https://img.shields.io/badge/NeurIPS%202025-7C3AED?style=flat-square" alt="NeurIPS 2025"/> <code>2025.05</code> <a href="https://arxiv.org/abs/2505.21497"><img src="https://img.shields.io/badge/arXiv-2505.21497-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/Paper2Poster/Paper2Poster"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/Paper2Poster/Paper2Poster/stargazers"><img src="https://img.shields.io/github/stars/Paper2Poster/Paper2Poster?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://paper2poster.github.io/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>核心标签：</b> <code>python-pptx / Programmatic Layout</code> · <code>Paper-to-Poster</code> · <code>Visual-In-The-Loop</code> · <code>PosterBench</code></sub><br/><br/>
        从整篇学术论文自动生成结构化可编辑科研海报：协同文档解析、树状版面空间规划、程序化 PPTX 代码渲染与 VLM 视觉闭环溢出修复，并配套发布评测集 PosterBench。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2405.15306"><img src="assets/teasers/detikzify.jpg" width="480" alt="detikzify"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2405.15306"><b>DeTikZify: Synthesizing Graphics Programs for Scientific Figures and Sketches with TikZ</b></a><br/>
        <img src="https://img.shields.io/badge/NeurIPS%202024-7C3AED?style=flat-square" alt="NeurIPS 2024"/> <code>2024.05</code> <a href="https://arxiv.org/abs/2405.15306"><img src="https://img.shields.io/badge/arXiv-2405.15306-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/potamides/DeTikZify"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/potamides/DeTikZify/stargazers"><img src="https://img.shields.io/github/stars/potamides/DeTikZify?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://huggingface.co/spaces/potamides/DeTikZify"><img src="https://img.shields.io/badge/HuggingFace-Resource-FFD21E?style=flat-square&amp;logo=huggingface&amp;logoColor=000" alt="HuggingFace"/></a><br/>
        <sub><b>核心标签：</b> <code>Sketch/Figure-to-TikZ</code> · <code>MCTS Refinement</code> · <code>DaTikZv2</code> · <code>Compiler + Visual Reward</code></sub><br/><br/>
        将手绘草图或现有科研位图逆向合成为可编译、可编辑的 LaTeX TikZ 绘图程序，创新性地结合蒙特卡洛树搜索（MCTS）与编译器报错及视觉相似度评分实现无重训练测试时自精炼。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2404.17672"><img src="assets/teasers/blenderalchemy.jpg" width="480" alt="blenderalchemy"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2404.17672"><b>BlenderAlchemy: Editing 3D Graphics with Vision-Language Models</b></a><br/>
        <img src="https://img.shields.io/badge/ECCV%202024-4F46E5?style=flat-square" alt="ECCV 2024"/> <code>2024.04</code> <a href="https://arxiv.org/abs/2404.17672"><img src="https://img.shields.io/badge/arXiv-2404.17672-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://ianhuang0630.github.io/BlenderAlchemyWeb/"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a><br/>
        <sub><b>核心标签：</b> <code>Blender Python</code> · <code>Iterative Program Search</code> · <code>VLM Visual Judge</code> · <code>3D Material/Geometry/Lighting</code></sub><br/><br/>
        在 Blender 程序化三维空间中采用“候选代码编辑生成→多候选渲染→VLM 视觉评审择优”的迭代搜索机制，实现文本驱动的精细材质、几何与布光编辑。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2403.01248"><img src="assets/teasers/scenecraft.jpg" width="480" alt="scenecraft"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2403.01248"><b>SceneCraft: An LLM Agent for Synthesizing 3D Scenes as Blender Code</b></a><br/>
        <img src="https://img.shields.io/badge/ICML%202024-0284C7?style=flat-square" alt="ICML 2024"/> <code>2024.03</code> <a href="https://arxiv.org/abs/2403.01248"><img src="https://img.shields.io/badge/arXiv-2403.01248-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a><br/>
        <sub><b>核心标签：</b> <code>Blender Python</code> · <code>Spatial Scene Graph</code> · <code>Dual-Loop Agent</code> · <code>VLM Critique</code></sub><br/><br/>
        通过构建空间关系场景图并将其编译为可执行 Blender Python 脚本，设计“内循环多视角渲染自检修正 + 外循环脚本技能库积累”双层智能体生成复杂三维场景。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2402.11453"><img src="assets/teasers/matplotagent.jpg" width="480" alt="matplotagent"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2402.11453"><b>MatPlotAgent: Method and Evaluation for LLM-Based Agentic Scientific Data Visualization</b></a><br/>
        <img src="https://img.shields.io/badge/ACL%20Findings%202024-DC2626?style=flat-square" alt="ACL Findings 2024"/> <code>2024.02</code> <a href="https://arxiv.org/abs/2402.11453"><img src="https://img.shields.io/badge/arXiv-2402.11453-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/thunlp/MatPlotAgent"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/thunlp/MatPlotAgent/stargazers"><img src="https://img.shields.io/github/stars/thunlp/MatPlotAgent?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a><br/>
        <sub><b>核心标签：</b> <code>Python / Matplotlib</code> · <code>Query Expansion + Visual Debug</code> · <code>MatPlotBench</code> · <code>Agentic Plotting</code></sub><br/><br/>
        提出由指令细化、代码生成调试与多模态视觉反馈组成的科学绘图智能体 MatPlotAgent 及权威评测集 MatPlotBench，开创了基于渲染反馈迭代优化绘图代码的经典范式。
      </td>
    </tr>
    <tr>
      <td width="52%" align="center" valign="middle"><a href="https://arxiv.org/abs/2310.00367"><img src="assets/teasers/automatikz.jpg" width="480" alt="automatikz"/></a></td>
      <td width="48%" align="left" valign="top">
        <a href="https://arxiv.org/abs/2310.00367"><b>AutomaTikZ: Text-Guided Synthesis of Scientific Vector Graphics with TikZ</b></a><br/>
        <img src="https://img.shields.io/badge/ICLR%202024-0D9488?style=flat-square" alt="ICLR 2024"/> <code>2023.10</code> <a href="https://arxiv.org/abs/2310.00367"><img src="https://img.shields.io/badge/arXiv-2310.00367-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a> <a href="https://github.com/potamides/AutomaTikZ"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a> <a href="https://github.com/potamides/AutomaTikZ/stargazers"><img src="https://img.shields.io/github/stars/potamides/AutomaTikZ?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a> <a href="https://huggingface.co/collections/nllg/automatikz-651d54c864f9595c01cdbf9d"><img src="https://img.shields.io/badge/HuggingFace-Resource-FFD21E?style=flat-square&amp;logo=huggingface&amp;logoColor=000" alt="HuggingFace"/></a><br/>
        <sub><b>核心标签：</b> <code>Text-to-TikZ</code> · <code>DaTikZ (120K)</code> · <code>CLiMA</code> · <code>Scientific Vector Graphics</code></sub><br/><br/>
        文生科学矢量图代码方向的早期代表作，构建了包含 12 万图文-代码对的大规模科学绘图语料 DaTikZ，并提出融合多模态对齐能力的 TikZ 生成模型 CLiMA。
      </td>
    </tr>
  </tbody>
</table>

<p align="right"><a href="#toc">↑ 返回顶部</a></p>

---

<a id="benchmarks"></a>

## 📊 评测基准与大规模数据集

| 基准 / 数据集名称 | 时间 | 模态与目标代码表示 | 规模 / 任务构成 | 核心特色与资源链接 |
|:---|:---:|:---|:---|:---|
| **CVI-Bench (Code-Native VI)** | `2026.12` | `独立 Python / NumPy 固定画布` | 覆盖 9 大类视觉任务共 420 题 | 用真值参考程序将“画布能不能画出来”与“模型能不能推断出该画什么”分开评测 · [arXiv](https://arxiv.org/abs/2612.14575) · [GitHub](https://github.com/River-Zhang/cvi-base-harness) |
| **Text2SVG-11K & Text2SVG-Bench** | `2026.12` | `学术方法文本 → 可编辑架构图 SVG` | 1.1 万科研框图与端口连线基准 | 将“箭头几何上有没有接上”与“逻辑关系上有没有接对”拆分为独立评测维度 · [arXiv](https://arxiv.org/abs/2612.11037) |
| **GenEval2 / CIG Suite** | `2026.12` | `JS / Canvas2D / SVG / WebGL` | 800 组合提示词 + 35K 教师程序 | 面向代码生图（CIG）的组合语义对齐评测与蒸馏数据集 · [论文](https://arxiv.org/abs/2612.02434) · [主页](https://codeimagegen.github.io/) |
| **SVGFaith** | `2026.11` | `Text-to-SVG 指标元评测` | 受控扰动与人工标注 SVG 对 | 双层元评测基准，检验现有 SVG 评测指标能否真实反映细粒度提示词忠实度 · [arXiv](https://arxiv.org/abs/2611.06048) |
| **AgentDrawBench** | `2026.10` | `Canvas2D / SVG / Shapes / Blender` | 7 大视觉类别共 200 道作画任务 | 从结构核验清单、10 维感知质量与整体偏好全面评测编程智能体零样本生图能力 · [arXiv](https://arxiv.org/abs/2610.19025) · [主页](https://hengguangzhou.github.io/0shotdrawer/) |
| **3DCodeVerse** | `2026.10` | `Blender / Three.js / CAD` | 跨后端可执行 3D 代码语料库 | 大规模多后端 3D 代码数据集与多智能体 DAG 评测套件 · [arXiv](https://arxiv.org/abs/2610.22341) · [HF 数据](https://huggingface.co/datasets/ilabai/3dcodeverse) |
| **MaLiang-IBench & VBench** | `2026.09` | `Canvas / SVG / Scene2d / Three.js` | 可编程图像与视频生成任务 | 系统评估执行成功率、程序-视觉对齐度（P2V）与多轮修订开销 · [arXiv](https://arxiv.org/abs/2609.34309) · [GitHub](https://github.com/gulucaptain/MaLiang-Harness) |
| **3DHarnessBench** | `2026.09` | `Image-to-Blender Python` | 4 级智能体工具链评测 | 探测前沿多模态模型在多视角外观（SigLIP2/DINOv3）与三维拓扑几何上的逆向编码能力 · [arXiv](https://arxiv.org/abs/2609.06535) |
| **SVG-Score** | `2026.09` | `Text-to-SVG 人类对齐评测` | 人工偏好标注 SVG 数据 | 诊断 SVG 特有语义对齐缺陷并训练与人类审美一致的自动评估器 · [arXiv](https://arxiv.org/abs/2609.03806) |
| **DrawAI-Bench** | `2026.08` | `位图 → 可编辑 SVG / PPTX` | 科研插图、幻灯片与海报 | 评测位图逆向还原后的轮廓精度（Edge F1）、文本框召回率与公式可编辑率 · [arXiv](https://arxiv.org/abs/2608.00548) · [GitHub](https://github.com/Renaissance-Mind/DrawAI) |
| **Vision2Code** | `2026.05` | `图表 / 流程图 / 文档 / 3D` | 多领域图生代码评测 | 统一评测图表、示意图、文档与三维渲染场景的可执行重建质量 · [arXiv](https://arxiv.org/abs/2605.11307) |
| **VFIG-Data & VFIG-Bench** | `2026.03` | `复杂科研图 → SVG` | 科研配图与原生 SVG 程序对 | 同时衡量渲染感知相似度（1/LPIPS）与基础可编辑图元占比（`Clean`） · [arXiv](https://arxiv.org/abs/2603.24575) · [GitHub](https://github.com/RAIVNLab/VFig) |
| **CoCo-10K** | `2026.03` | `Python 草图 → 精修图像` | 1 万组代码草图-成图配对 | 支撑“代码即思维链（Code-as-CoT）”草图构建与视觉精修训练 · [arXiv](https://arxiv.org/abs/2603.08652) · [GitHub](https://github.com/micky-li-hd/CoCo) |
| **SciGenBench** | `2026.01` | `Python 科学图像合成` | 可验证科学配图合成任务 | 考察生成科学图像的逻辑有效性、事实准确性及下游辅助理解增益 · [arXiv](https://arxiv.org/abs/2601.17027) · [GitHub](https://github.com/SciGenBench/SciGenBench) |
| **VCode (CodeVQA)** | `2025.11` | `图像 → 符号化 SVG` | 覆盖常识、学科与视觉感知 | 通过仅看渲染 SVG 回答下游视觉问答（CodeVQA）检验符号语义保留度 · [arXiv](https://arxiv.org/abs/2511.02778) · [GitHub](https://github.com/CSU-JPG/VCode) |
| **JanusCode-800K** | `2025.10` | `前端 / 图表 / SVG / 动画` | 80 万条多模态视觉程序指令数据 | 规模最大的开源“视觉-程序接口”多任务训练语料库之一 · [arXiv](https://arxiv.org/abs/2510.23538) · [HF](https://huggingface.co/collections/internlm/januscoder) |
| **VisCode-Multi-679K / VisPlotBench** | `2025.10` | `12 种可视化语言与绘图库` | 67.9 万程序与多轮修复轨迹 | 支持多语言数据可视化代码生成与执行纠错评测 · [arXiv](https://arxiv.org/abs/2510.23642) · [GitHub](https://github.com/TIGER-AI-Lab/VisCoder2) |
| **SAgoge & SArena** | `2025.10` | `静态与动态动画 SVG` | 图标、长序列插画、科学图与动画 | 支撑统一 SVG 理解、编辑与生成的大规模数据集及配对基准 · [arXiv](https://arxiv.org/abs/2510.11341) · [GitHub](https://github.com/hmwang2002/InternSVG) |
| **HeisenVec** | `2025.09` | `超长上下文 Text-to-SVG` | 220 万标准化 SVG（大量 >8K Token） | NeurIPS 2025 数据集赛道工作，专为长序列符号矢量生成建模打造 · [论文](https://proceedings.neurips.cc/paper_files/paper/2025/file/20b5750c81b8ef055bd99b4915fe29a3-Paper-Datasets_and_Benchmarks_Track.pdf) |
| **SGP-GenBench** | `2025.09` | `符号图形程序（SVG）` | 物体、场景与组合性评测子集 | 系统测试大模型编写图形程序时的属性绑定、空间方位与精确计数能力 · [arXiv](https://arxiv.org/abs/2509.05208) · [主页](https://spherelab.ai/SGP-Gen/) |
| **CC-HARD (LaTCoder)** | `2025.08` | `复杂网页截图 → HTML/CSS` | 高难度真实网页复杂版式 | 采用 TreeBLEU、区块匹配与 VisualScore 评测高复杂度界面重建 · [arXiv](https://arxiv.org/abs/2508.03560) |
| **SVG-1M** | `2025.08` | `Text-to-SVG` | 100 万组文本-SVG 配对数据 | 随 SVGen 发布的大规模可解释文生矢量训练语料 · [arXiv](https://arxiv.org/abs/2508.09168) · [GitHub](https://github.com/gitcat-404/SVGen) |
| **SVGenius** | `2025.06` | `SVG 理解 / 编辑 / 生成` | 按结构复杂度分层的真实 SVG | 跨复杂度梯度系统评测大模型对 SVG 的理解、修改与合成水平 · [arXiv](https://arxiv.org/abs/2506.03139) |
| **MMSVG-2M & MMSVG-Bench** | `2025.04` | `多模态 SVG 生成` | 200 万富标注矢量图形资产 | OmniSVG 配套旗舰多模态数据集与条件生成评测基准，覆盖图标、角色与复杂插画 · [arXiv](https://arxiv.org/abs/2504.06263) · [HF](https://huggingface.co/OmniSVG) |
| **BlenderGym** | `2025.04` | `Blender Python 3D 编辑` | 程序化三维图形编辑任务集 | CVPR 2025 评测基座模型在三维场景脚本修改与几何/光照调整上的能力 · [arXiv](https://arxiv.org/abs/2504.01786) |
| **SVGX-SFT-580K** | `2024.12` | `SVG 指令微调` | 58 万条矢量理解与生成指令对 | LLM4SVG 配套的高质量人工设计 SVG 与结构化指令数据集 · [arXiv](https://arxiv.org/abs/2412.11102) · [GitHub](https://github.com/ximinng/LLM4SVG) |
| **Image2Struct** | `2024.10` | `HTML / LaTeX / 乐谱` | NeurIPS 2024 结构提取基准 | 通过“图像→代码→重渲染比对”闭环评测视觉语言模型的结构提取能力 · [arXiv](https://arxiv.org/abs/2410.22456) |
| **ChartMimic & Plot2Code** | `2024.06` | `科研图表 → Python 绘图代码` | 图表-指令-代码三元组 | 多模态大模型图表代码复现领域最常用的两大权威评测基准 · [ChartMimic](https://arxiv.org/abs/2406.09961) · [Plot2Code](https://arxiv.org/abs/2405.07990) |
| **Design2Code & WebCode2M** | `2024.03` | `网页设计稿 → HTML/CSS` | 真实网页重建评测与 200 万语料 | 前端视觉转代码领域的基石评测集与大规模真实网页数据集 · [Design2Code](https://arxiv.org/abs/2403.03163) · [WebCode2M](https://arxiv.org/abs/2404.06369) |
| **SVG-Stack & SVG-Bench** | `2023.12` | `图生 SVG / 文生 SVG` | 200 万训练样本 + 10 子集评测基准 | StarVector 发布的矢量代码大模型奠基数据集与多任务评测套件 · [arXiv](https://arxiv.org/abs/2312.11556) · [HF](https://huggingface.co/datasets/starvector/svg-stack) |

<p align="right"><a href="#toc">↑ 返回顶部</a></p>

---

<a id="tools"></a>

## 🛠️ 确定性渲染引擎、执行环境与工具链

| 工具 / 渲染引擎 | 所属类别 | 输入程序表示 → 输出产物 | 在 Code-to-Image 研究中的核心作用 | 链接 |
|:---|:---|:---|:---|:---|
| **Playwright / Headless Chromium** | 浏览器沙箱渲染器 | `HTML / CSS / JS / Canvas / SVG / WebGL` → `PNG / DOM` | 通用确定性网页与画布渲染引擎，广泛用于 Pictor-27B、GenClaw、CodingDINO 与前端强化学习闭环截图采样 | [GitHub](https://github.com/microsoft/playwright) |
| **CairoSVG & Resvg** | 高性能矢量光栅化 | `SVG XML` → `PNG / PDF` | 高吞吐无头 SVG 渲染库，支撑 RLRF、Reason-SVG、OmniSVG 等训练期大规模 Rollout 视觉奖励计算 | [CairoSVG](https://github.com/Kozea/CairoSVG) · [Resvg](https://github.com/linebender/resvg) |
| **DiffVG** | 可微矢量渲染器 | `2D Bézier / SVG 图元` ↔ `像素梯度` | 打通矢量控制点参数与栅格图像损失梯度的核心桥梁，支撑 VectorFusion、SVGDreamer、NeuralSVG 等优化方法 | [GitHub](https://github.com/BachiLi/diffvg) |
| **VTracer** | 传统栅格矢量化 | `位图图像` → `紧凑彩色 SVG` | 基于颜色聚类与样条拟合的高速位图转矢量工具，常作为基准方法或混合管线中的局部素材矢量化组件 | [GitHub](https://github.com/visioncortex/vtracer) |
| **SVGO & picosvg** | SVG 规范化与压缩 | `冗长原始 SVG` → `精简规范化 SVG` | 大模型训练前清洗冗余属性、统一变换矩阵、大幅降低 SVG Token 序列长度的必备预处理工具 | [SVGO](https://github.com/svg/svgo) · [picosvg](https://github.com/googlefonts/picosvg) |
| **p5.js & HTML5 Canvas 2D** | 创意编程画布 | `JavaScript 过程式绘图代码` → `栅格图像` | 支持循环、渐变、贝塞尔曲线与程序纹理的高表现力绘图接口（AgentDrawBench、Pictor、Spatula 等） | [p5.js](https://github.com/processing/p5.js) |
| **Three.js** | 浏览器端 3D 与物理代理 | `JavaScript 三维场景与着色器` → `WebGL 渲染图` | 轻量级浏览器原生三维几何、镜面反射与透视模拟引擎（GenClaw、CodingDINO、MaLiang-Harness 等） | [GitHub](https://github.com/mrdoob/three.js) |
| **Blender Python (`bpy` + Cycles)** | 物理级三维建模渲染 | `Python 网格 / 材质 / 灯光脚本` → `光线追踪渲染` | 最主流的可编程三维建模与物理级渲染后端，支撑 CodingDINO、SceneCraft、BlenderAlchemy、MeshCoder 等 | [文档](https://docs.blender.org/api/current/) |
| **CadQuery & OpenSCAD** | 参数化工业 CAD | `Python / 构造实体几何脚本` → `STEP / Mesh` | 面向精密机械零件与装配体的可编程实体建模语言，支持精确几何尺寸校验 | [CadQuery](https://github.com/CadQuery/cadquery) · [OpenSCAD](https://github.com/openscad/openscad) |
| **PGF / TikZ & Penrose** | 科学矢量图形语言 | `LaTeX TikZ / 声明式数学 DSL` → `矢量 PDF / SVG` | 出版级学术公式与科学几何示意图编译引擎（AutomaTikZ、DeTikZify、TikZilla、Feynman 等） | [PGF/TikZ](https://github.com/pgf-tikz/pgf) · [Penrose](https://github.com/penrose/penrose) |
| **Matplotlib / Vega-Lite / D3.js** | 数据可视化与草图引擎 | `Python / JSON 规范 / 数据绑定 DOM` → `图表 / 草图` | 既用于科学图表代码生成（MatPlotAgent、VisCoder2），也常作为布局草图沙箱（如 CoCo） | [Matplotlib](https://github.com/matplotlib/matplotlib) · [Vega-Lite](https://github.com/vega/vega-lite) · [D3.js](https://github.com/d3/d3) |
| **draw.io (`mxGraph`) & Mermaid** | 结构化流程图引擎 | `XML / 文本图描述` → `可交互编辑框图` | 天然兼容人类图形界面拖拽编辑的架构图/流程图后端（AutoFigure、Crafter、SAGE、OmniDiagram 等） | [draw.io](https://github.com/jgraph/drawio) · [Mermaid](https://github.com/mermaid-js/mermaid) |
| **iso-topology** | 2.5D 等轴测架构图 SVG 引擎 | `D2 / YAML / JSON + 项目工程文件` → `架构图 SVG` | 支持单轴独立坐标修改与节点连线自动路由；留存项目文件即可实现“人工微调布局 ↔ Coding Agent 局部改标签不乱位置”的无缝协同交接 | [GitHub](https://github.com/NexusFox88/iso-topology) · [交接指南](https://iso-topology.mintlify.site/agent/skill-handoff) |
| **`python-pptx` & Slidev** | 可编辑海报与幻灯片引擎 | `Python / HTML-Markdown` → `原生 PPTX / PDF` | 将智能体版面规划确定性编译为组件级可编辑的学术海报与演示文稿（Paper2Poster、PPTAgent 等） | [python-pptx](https://github.com/scanny/python-pptx) · [Slidev](https://github.com/slidevjs/slidev) |

<p align="right"><a href="#toc">↑ 返回顶部</a></p>

---

<a id="surveys"></a>

## 📖 相关综述与推荐仓库

### 综述论文
- **[Advances in Agentic Computer Graphics](https://arxiv.org/abs/2611.01860)** *(arXiv 2026.11)* — 系统回顾在 2D SVG、3D 建模与 4D 动态场景中编写并迭代精炼可执行图形代码的智能体研究。
- **[Agentic Visual Generation: From Generative Models to Agentic Control](https://arxiv.org/abs/2609.06758)** *(arXiv 2026.09)* — 按控制器决策深度（L0–L4）梳理智能体视觉生成演进脉络。
- **[Agentic Artifact Creation: Systems, Evaluation, Principles, and Opportunities](https://arxiv.org/abs/2608.28122)** *(arXiv 2026.08)* — 综述具备执行校验与反馈闭环的持久化数字产物智能体创作。
- **[Beyond NL2Code: A Structured Survey of Multimodal Code Intelligence](https://arxiv.org/abs/2606.15932)** *(TMLR 2026)* — 涵盖前端重建、科学可视化与结构化图形的多模态代码智能全景综述。
- **[Leveraging Large Language Models for Scalable Vector Graphics Processing: A Review](https://arxiv.org/abs/2503.04983)** *(arXiv 2025.03)* — 面向大模型 SVG 理解、编辑与生成的专题综述。

### 相关 Awesome 仓库
- **[YinmingHuang/Awesome-agentic-visual-generation-model](https://github.com/YinmingHuang/Awesome-agentic-visual-generation-model)** — 基于 L0–L4 控制层级组织的智能体视觉生成文献库。
- **[boyuh/Awesome-Code2Generation](https://github.com/boyuh/Awesome-Code2Generation)** — 覆盖 Code2Image、Code2Video 与 Code2Audio 的跨模态代码生成索引。
- **[DuHeng0128/Code-to-Everything](https://github.com/DuHeng0128/Code-to-Everything)** — 编程智能体向视觉推理、图形、机器人与科学发现拓展的文献合集。
- **[kissshhot/Awesome-Visual-Coding](https://github.com/kissshhot/Awesome-Visual-Coding)** — 聚焦 UI 截图转代码与渲染反馈编程的双语审计目录。
- **[StyleX-Research/Awesome-SVG-AIGC](https://github.com/StyleX-Research/Awesome-SVG-AIGC)** & **[Melmaphother/Awesome-SVG-Generation](https://github.com/Melmaphother/Awesome-SVG-Generation)** — AI 矢量图形生成专题列表。
- **[BunnySoCrazy/Awesome-3D-Generation](https://github.com/BunnySoCrazy/Awesome-3D-Generation)** — 带预览图的三维生成论文精选。

---

<a id="citation"></a>

## 🤝 参与贡献与引用

非常欢迎通过 Issue 或 Pull Request 补充最新论文、开源项目、基准数据集或优化主图预览！贡献规范请参见 **[CONTRIBUTING.md](CONTRIBUTING.md)**。仓库收录的全部论文 BibTeX 条目已整理于 **[references.bib](references.bib)**。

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

<sub>如果 <b>Awesome Code-to-Image</b> 对您的研究或项目有所帮助，欢迎点亮右上角 ⭐ Star 支持！</sub>

</div>
