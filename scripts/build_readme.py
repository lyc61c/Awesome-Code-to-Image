#!/usr/bin/env python3
"""Build synchronized README.md (English), README_CN.md (Chinese), and references.bib from data/papers.json."""

import json
import os
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAPERS_PATH = ROOT / "data" / "papers.json"

VENUE_COLORS = {
    "CVPR": "2563EB",
    "ICCV": "1D4ED8",
    "ECCV": "4F46E5",
    "NeurIPS": "7C3AED",
    "ICML": "0284C7",
    "ICLR": "0D9488",
    "SIGGRAPH": "DB2777",
    "ACL": "DC2626",
    "EMNLP": "EA580C",
    "ACM MM": "D97706",
    "TMLR": "059669",
    "TPAMI": "0F766E",
    "Tech Report": "0284C7",
    "Tech Release": "0EA5E9",
    "Open-Source": "10B981",
    "arXiv": "64748B",
}

CATEGORIES = [
    (
        "hybrid_canvas",
        "🖌️ I. Code-as-Canvas & Hybrid Agentic Image Generation",
        "🖌️ 一、代码即画布与混合智能体图像生成（Code-as-Canvas & Hybrid Agentic）",
        "Coding agents author executable visual sketches, layouts, typography, or 3D proxies (`SVG`, `HTML/CSS`, `Matplotlib`, `Three.js`) or orchestrate standalone assets alongside neural image generators—combining symbolic controllability and editable layers with photorealistic rendering.",
        "智能体将可执行代码（`SVG`、`HTML/CSS`、`Matplotlib`、`Three.js`）作为可控中间画布或数字画笔，锁定物体数量、空间排布、精确文字与三维物理规律，再协同图像生成/编辑模型补充光影材质与高真实感细节，或交付图层解耦的可编辑设计工程。",
    ),
    (
        "programmatic_drawing",
        "⚡ II. Pure Programmatic Synthesis & Coding Agents as Drawers",
        "⚡ 二、纯程序化图像合成与代码绘画智能体（Programmatic Drawing）",
        "Language models and coding agents directly synthesize self-contained drawing programs (`JavaScript / Canvas 2D`, `WebGL`, `SVG`, `p5.js`, `Python`, `Stroke DSLs`) executed by deterministic renderers, scaling visual generation through coding capability, SFT distillation, and reinforcement learning.",
        "大语言模型与编程智能体直接编写自包含绘图程序（`Canvas 2D`、`WebGL`、`SVG`、`p5.js`、`Python`、笔触语言），经确定性渲染引擎直接输出图像，并通过蒸馏微调、代码+图像联合奖励强化学习（GRPO / IPR）与持久化执行环境持续扩展生图边界。",
    ),
    (
        "svg_generation",
        "🎨 III. Vector Graphics & SVG Code Generation",
        "🎨 三、矢量图形与 SVG 代码生成（Vector Graphics & SVG Synthesis）",
        "Autoregressive LLMs/VLMs, compact coordinate tokenizers, structured 'Drawing-with-Thought' reasoning-RL models, and neural/diffusion vector frameworks that generate resolution-independent, human-editable SVG programs.",
        "聚焦分辨率无关、结构可编辑的矢量图形生成，涵盖离散参数化 SVG 分词、多模态统一自回归建模、“边思考边绘图（Drawing-with-Thought）”强化学习、渲染自反馈闭环以及扩散分数蒸馏矢量化方法。",
    ),
    (
        "vision_to_code",
        "🔄 IV. Vision-to-Code & Inverse Graphics Reconstruction",
        "🔄 四、视觉转代码与逆向图形学重建（Vision-to-Code & Inverse Graphics）",
        "Reconstructing raster images and videos into executable, locally editable programs (`SVG`, `HTML`, `Three.js`, `Blender`) via optical token compression, DINO/depth consistency reinforcement learning, and render-diff-revise loops.",
        "将扁平像素观测逆向重构为可执行、可局部编辑的源程序（`SVG`、`HTML`、`Three.js`、`Blender`），核心技术包括高分辨率光学视觉压缩、DINO/深度视觉一致性强化学习（Agentic RL）以及渲染残差图闭环自修正。",
    ),
    (
        "structured_domains",
        "📐 V. Domain-Specialized Structured Visual Synthesis",
        "📐 五、垂直领域结构化视觉代码合成（科研配图 · 统计图表 · 前端界面 · 海报 · 3D场景）",
        "Representative landmark works synthesizing domain-specific visual artifacts via `TikZ / draw.io`, `Matplotlib / Vega-Lite`, `HTML / React`, `python-pptx`, and `Blender Python` scene scripts.",
        "涵盖科学矢量插图（`TikZ` / `draw.io`）、数据可视化图表（`Matplotlib` / `Vega-Lite`）、前端界面与 GUI 世界模型（`HTML/CSS`）、学术海报与幻灯片（`PPTX`）以及三维可编程场景（`Blender Python`）的代表性里程碑工作。",
    ),
]


import html

def venue_badge_html(venue: str) -> str:
    color = "64748B"
    for prefix, c in VENUE_COLORS.items():
        if prefix.lower() in venue.lower():
            color = c
            break
    enc = urllib.parse.quote(venue.replace("-", "--"))
    return f'<img src="https://img.shields.io/badge/{enc}-{color}?style=flat-square" alt="{html.escape(venue)}"/>'


def primary_link(p: dict) -> str:
    if p.get("arxiv"):
        return f"https://arxiv.org/abs/{p['arxiv']}"
    if p.get("project"):
        return p["project"]
    if p.get("github"):
        return f"https://github.com/{p['github']}"
    return "#"


def build_badges_html(p: dict) -> str:
    parts = [venue_badge_html(p["venue"]), f"<code>{html.escape(p['date'])}</code>"]
    if p.get("arxiv"):
        aid = p["arxiv"]
        parts.append(
            f'<a href="https://arxiv.org/abs/{aid}"><img src="https://img.shields.io/badge/arXiv-{aid}-b31b1b?style=flat-square&amp;logo=arxiv&amp;logoColor=white" alt="arXiv"/></a>'
        )
    if p.get("github"):
        gh = p["github"]
        parts.append(
            f'<a href="https://github.com/{gh}"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="Code"/></a>'
        )
        parts.append(
            f'<a href="https://github.com/{gh}/stargazers"><img src="https://img.shields.io/github/stars/{gh}?style=flat-square&amp;color=F59E0B&amp;label=%E2%98%85" alt="Stars"/></a>'
        )
    if p.get("project"):
        proj = html.escape(p["project"], quote=True)
        parts.append(
            f'<a href="{proj}"><img src="https://img.shields.io/badge/Project-Page-0284C7?style=flat-square&amp;logo=googlechrome&amp;logoColor=white" alt="Project"/></a>'
        )
    if p.get("hf"):
        hf_url = html.escape(p["hf"], quote=True)
        parts.append(
            f'<a href="{hf_url}"><img src="https://img.shields.io/badge/HuggingFace-Resource-FFD21E?style=flat-square&amp;logo=huggingface&amp;logoColor=000" alt="HuggingFace"/></a>'
        )
    return " ".join(parts)


def render_paper_table(papers: list[dict], lang: str) -> str:
    col_left = "Preview" if lang == "en" else "主图预览"
    col_right = "Paper, Resources &amp; Brief Introduction" if lang == "en" else "论文信息、开源链接与核心简介"
    kw_label = "Keywords:" if lang == "en" else "核心标签："
    nbsp_pad = "&nbsp;" * 34
    rows = [
        '<table>',
        '  <thead>',
        '    <tr>',
        f'      <th width="52%" align="center">{nbsp_pad}{col_left}{nbsp_pad}</th>',
        f'      <th width="48%" align="left">{col_right}</th>',
        '    </tr>',
        '  </thead>',
        '  <tbody>',
    ]
    for p in papers:
        url = html.escape(primary_link(p), quote=True)
        teaser = f"assets/teasers/{p['slug']}.jpg"
        title_esc = html.escape(p["title"])
        badges = build_badges_html(p)
        tags_html = " · ".join(f"<code>{html.escape(t)}</code>" for t in p["tags"])
        raw_summary = p["summary_en"] if lang == "en" else p["summary_zh"]
        # Convert inline backtick code spans in summary to <code>...</code>
        import re as _re
        summary_html = _re.sub(r"`([^`]+)`", lambda m: f"<code>{html.escape(m.group(1))}</code>", html.escape(raw_summary))
        rows.extend([
            '    <tr>',
            f'      <td width="52%" align="center" valign="middle"><a href="{url}"><img src="{teaser}" width="480" alt="{html.escape(p["slug"])}"/></a></td>',
            '      <td width="48%" align="left" valign="top">',
            f'        <a href="{url}"><b>{title_esc}</b></a><br/>',
            f'        {badges}<br/>',
            f'        <sub><b>{kw_label}</b> {tags_html}</sub><br/><br/>',
            f'        {summary_html}',
            '      </td>',
            '    </tr>',
        ])
    rows.extend([
        '  </tbody>',
        '</table>',
    ])
    return "\n".join(rows)


BENCHMARKS_EN = """| Benchmark / Dataset | Year | Modality & Code Target | Scale / Tasks | Highlights & Links |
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
| **SVG-Stack & SVG-Bench** | `2023.12` | `Image/Text → SVG` | 2M training SVGs + 10-dataset benchmark | Foundational vector-code corpus and evaluation suite from StarVector · [arXiv](https://arxiv.org/abs/2312.11556) · [HF](https://huggingface.co/datasets/starvector/svg-stack) |"""

BENCHMARKS_ZH = """| 基准 / 数据集名称 | 时间 | 模态与目标代码表示 | 规模 / 任务构成 | 核心特色与资源链接 |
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
| **SVG-Stack & SVG-Bench** | `2023.12` | `图生 SVG / 文生 SVG` | 200 万训练样本 + 10 子集评测基准 | StarVector 发布的矢量代码大模型奠基数据集与多任务评测套件 · [arXiv](https://arxiv.org/abs/2312.11556) · [HF](https://huggingface.co/datasets/starvector/svg-stack) |"""

TOOLS_EN = """| Tool / Engine | Category | Input Representation → Output | Why It Matters in Code-to-Image | Link |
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
| **`python-pptx` & Slidev** | Editable Deck / Poster Engines | `Python / HTML-Markdown` → `Native PPTX / PDF` | Deterministic layout compilers producing print-ready, element-editable posters and slides (Paper2Poster, PPTAgent, AutoPresent) | [python-pptx](https://github.com/scanny/python-pptx) · [Slidev](https://github.com/slidevjs/slidev) |"""

TOOLS_ZH = """| 工具 / 渲染引擎 | 所属类别 | 输入程序表示 → 输出产物 | 在 Code-to-Image 研究中的核心作用 | 链接 |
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
| **`python-pptx` & Slidev** | 可编辑海报与幻灯片引擎 | `Python / HTML-Markdown` → `原生 PPTX / PDF` | 将智能体版面规划确定性编译为组件级可编辑的学术海报与演示文稿（Paper2Poster、PPTAgent 等） | [python-pptx](https://github.com/scanny/python-pptx) · [Slidev](https://github.com/slidevjs/slidev) |"""


def build_english(papers: list[dict]) -> str:
    by_cat = {cid: [p for p in papers if p["category"] == cid] for cid, *_ in CATEGORIES}
    sections_md = []
    for idx, (cid, h_en, _, desc_en, _) in enumerate(CATEGORIES, 1):
        items = by_cat[cid]
        sections_md.append(
            f'<a id="paradigm-{idx}"></a>\n\n### {h_en} ({len(items)})\n\n> {desc_en}\n\n{render_paper_table(items, "en")}\n\n<p align="right"><a href="#toc">↑ Back to Top</a></p>\n\n'
        )

    return f"""<div align="center">

<img src="assets/banners/hero-banner.svg" width="100%" alt="Awesome Code-to-Image Banner"/>

<br/>

# Awesome Code-to-Image [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

**A Curated List of Code-Driven Image Generation, Editable Vector Graphics, Vision-to-Code Reconstruction, and Programmatic Visual Synthesis**

<p align="center">
  <a href="README.md"><img src="https://img.shields.io/badge/Lang-English-0F172A?style=flat-square" alt="English"/></a>
  <a href="README_CN.md"><img src="https://img.shields.io/badge/%E8%AF%AD%E8%A8%80-%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-EA580C?style=flat-square" alt="简体中文"/></a>
  <a href="#papers"><img src="https://img.shields.io/badge/Featured_Works-{len(papers)}-0EA5E9?style=flat-square&logo=arxiv&logoColor=white" alt="Papers"/></a>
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

{"".join(sections_md)}---

<a id="benchmarks"></a>

## 📊 Benchmarks & Datasets

{BENCHMARKS_EN}

<p align="right"><a href="#toc">↑ Back to Top</a></p>

---

<a id="tools"></a>

## 🛠️ Rendering Engines, Harnesses & Tools

{TOOLS_EN}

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
@misc{{awesome_code_to_image_2026,
  title        = {{Awesome Code-to-Image: A Curated List of Code-Driven Image Generation, Editable Vector Graphics, and Programmatic Visual Synthesis}},
  year         = {{2026}},
  howpublished = {{\\url{{https://github.com/lyc61c/Awesome-Code-to-Image}}}}
}}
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
"""


def build_chinese(papers: list[dict]) -> str:
    by_cat = {cid: [p for p in papers if p["category"] == cid] for cid, *_ in CATEGORIES}
    sections_md = []
    for idx, (cid, _, h_zh, _, desc_zh) in enumerate(CATEGORIES, 1):
        items = by_cat[cid]
        sections_md.append(
            f'<a id="paradigm-{idx}"></a>\n\n### {h_zh}（{len(items)} 篇）\n\n> {desc_zh}\n\n{render_paper_table(items, "zh")}\n\n<p align="right"><a href="#toc">↑ 返回顶部</a></p>\n\n'
        )

    return f"""<div align="center">

<img src="assets/banners/hero-banner.svg" width="100%" alt="Awesome Code-to-Image Banner"/>

<br/>

# Awesome Code-to-Image [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

**利用代码生成图像、可编辑矢量图形、视觉逆向编码与程序化视觉合成的前沿研究精选**

<p align="center">
  <a href="README.md"><img src="https://img.shields.io/badge/Lang-English-0F172A?style=flat-square" alt="English"/></a>
  <a href="README_CN.md"><img src="https://img.shields.io/badge/%E8%AF%AD%E8%A8%80-%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-EA580C?style=flat-square" alt="简体中文"/></a>
  <a href="#papers"><img src="https://img.shields.io/badge/%E7%B2%BE%E9%80%89%E5%B7%A5%E4%BD%9C-{len(papers)}-0EA5E9?style=flat-square&logo=arxiv&logoColor=white" alt="Papers"/></a>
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
> 不同于将图像生成完全寄托于黑盒扩散/像素自回归采样，**Code-to-Image（代码驱动视觉生成）** 让大语言模型、多模态模型与 Coding Agent 通过编写可执行程序（`SVG`、`HTML/CSS`、`Canvas 2D`、`WebGL`、`Three.js`、`Blender Python`、`TikZ`、`Matplotlib`）来**规划、构建、逆向重建与精细编辑视觉世界**。本仓库精选 **{len(papers)} 项代表性工作**，每项工作均配有**高清论文主图预览**、**论文/代码/主页/模型徽章**与**精炼中文导读**（同时提供 [English](README.md) 与 [简体中文](README_CN.md) 双语版本）。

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

{"".join(sections_md)}---

<a id="benchmarks"></a>

## 📊 评测基准与大规模数据集

{BENCHMARKS_ZH}

<p align="right"><a href="#toc">↑ 返回顶部</a></p>

---

<a id="tools"></a>

## 🛠️ 确定性渲染引擎、执行环境与工具链

{TOOLS_ZH}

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
@misc{{awesome_code_to_image_2026,
  title        = {{Awesome Code-to-Image: A Curated List of Code-Driven Image Generation, Editable Vector Graphics, and Programmatic Visual Synthesis}},
  year         = {{2026}},
  howpublished = {{\\url{{https://github.com/lyc61c/Awesome-Code-to-Image}}}}
}}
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
"""


def build_bibtex(papers: list[dict]) -> str:
    entries = []
    for p in papers:
        year = p["date"].split(".")[0]
        url = primary_link(p)
        note_field = f"  eprint       = {{{p['arxiv']}}},\n  archivePrefix = {{arXiv}},\n" if p.get("arxiv") else ""
        entries.append(
            f"@misc{{{p['slug']}_{year},\n"
            f"  title        = {{{p['title']}}},\n"
            f"  year         = {{{year}}},\n"
            f"  howpublished = {{{p['venue']}}},\n"
            f"{note_field}"
            f"  url          = {{{url}}}\n"
            f"}}"
        )
    return "\n\n".join(entries) + "\n"


def main() -> None:
    papers = json.loads(PAPERS_PATH.read_text(encoding="utf-8"))
    # Verify every teaser exists
    missing_teasers = []
    for p in papers:
        tpath = ROOT / "assets" / "teasers" / f"{p['slug']}.jpg"
        if not tpath.exists():
            missing_teasers.append(p["slug"])
    if missing_teasers:
        raise FileNotFoundError(f"Missing teaser images for slugs: {missing_teasers}")

    (ROOT / "README.md").write_text(build_english(papers), encoding="utf-8")
    (ROOT / "README_CN.md").write_text(build_chinese(papers), encoding="utf-8")
    (ROOT / "references.bib").write_text(build_bibtex(papers), encoding="utf-8")
    print(f"Generated README.md, README_CN.md, and references.bib for {len(papers)} papers successfully.")


if __name__ == "__main__":
    main()
