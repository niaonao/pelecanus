<p align="center">
  <a href="https://niaonao.github.io/pelecanus/"><img src="./assets/pelican.svg" width="76" alt="Pelecanus"></a>
</p>
<h1 align="center">Pelecanus</h1>
<p align="center">
  One prompt, a pelican on a bicycle, and a gallery of AI-generated Three.js scenes. Play, compare, and inspect the code.
</p>
<p align="center">
  <a href="https://niaonao.github.io/pelecanus/"><strong>Open the gallery</strong></a> ·
  <a href="./WORKS.md">Works &amp; source</a> ·
  <a href="#prompts">Prompts</a> ·
  <a href="#contribute">Contribute</a> ·
  <a href="./README.md">简体中文</a>
</p>

<!-- CATALOG:FEATURED -->
| [3D cycling · 36](https://niaonao.github.io/pelecanus/#gallery) | [The Pelican Postman · 6](https://niaonao.github.io/pelecanus/world/pelican-postman/) |
| :---: | :---: |
| [<img src="./img/works/Claude-Opus-5.5.webp" alt="3D cycling" width="480">](https://niaonao.github.io/pelecanus/html/Claude-Opus-5.5-ClaudeCode.html) | [<img src="./world/pelican-postman/img/GPT-6.3-Astra-Ultra-Codex-ride.jpg" alt="The Pelican Postman" width="480">](https://niaonao.github.io/pelecanus/world/pelican-postman/html/GPT-6.3-Astra-Ultra-Codex.html) |
| [Claude Opus 5.5](https://niaonao.github.io/pelecanus/html/Claude-Opus-5.5-ClaudeCode.html) · [Source](./html/Claude-Opus-5.5-ClaudeCode.html) · [GIF](./img/opus5.5.gif) | [GPT-6.3 Astra](https://niaonao.github.io/pelecanus/world/pelican-postman/html/GPT-6.3-Astra-Ultra-Codex.html) · [Source](./world/pelican-postman/html/GPT-6.3-Astra-Ultra-Codex.html) · [GIF](./world/pelican-postman/img/GPT-6.3-Astra-Ultra-Codex.gif) |

<p align="center"><a href="https://niaonao.github.io/pelecanus/?compare=gpt-6-astra,glm-5-3#worlds"><strong>Compare two rides →</strong></a> · <a href="./WORKS.md">42 scenes</a> · <a href="./LICENSE">Apache 2.0</a></p>
<!-- /CATALOG:FEATURED -->

## Where to start

- **Watch the feet.** Pick two rides with **+ Compare**, then click **Run both scenes**. Does each webbed foot stay on its pedal through a full rotation? Do the wheels match the speed of the road?
- **Take the handlebars.** In *The Pelican Postman*, the harbor is built on migrating whales. The postman is seconds late and the entire street has swum away. In the featured GPT-6.3 Astra scene, use the arrow keys to ride, `E` for autopilot and `R` to restart.
- **Read the code.** Click **Source** on any card for the complete HTML. The [index](./WORKS.md) records the model, tool, reasoning effort and execution time where known. Each scene is one result. Settings and the number of follow-up runs vary.

## Recently added

<!-- CATALOG:LATEST -->
- **2026-12-28** · The Pelican Postman · [GPT-6.3 Astra · Persistent · Codex](https://niaonao.github.io/pelecanus/world/pelican-postman/html/GPT-6.3-Community-22.html)
- **2026-12-26** · The Pelican Postman · [Claude Sonnet 5.6 · Max · Claude Code](https://niaonao.github.io/pelecanus/world/pelican-postman/html/Claude-Sonnet-5.6-Max-ClaudeCode.html)
- **2026-12-25** · 3D cycling · [Claude Sonnet 5.6 · Max · Claude Code](https://niaonao.github.io/pelecanus/html/Claude-Sonnet-5.6-Max.html)
<!-- /CATALOG:LATEST -->

## Run locally

Open [index.html](./index.html) in a downloaded copy or serve the repository with Python. There is no build step.

```bash
git clone --depth 1 https://github.com/niaonao/pelecanus.git
cd pelecanus
python -m http.server 8000 --bind 127.0.0.1
```

Visit [127.0.0.1:8000](http://127.0.0.1:8000/). Live scenes require WebGL. Some fetch Three.js from a CDN. Click **Play here** on a still or enable **Auto previews**.

## Prompts

### 3D cycling

```text
Create a sophisticated, interactive 3D web scene using Three.js: a pelican riding a bicycle.

The pelican, bicycle, environment, animation, lighting, camera, and interactions are all implemented procedurally. The pelican needs to realistically ride a bicycle with coordinated leg, pedal, wheel, and body movements.

Do not use SVG, 2D Canvas, external 3D models, or pre-rendered animations.

The final output is a complete HTML file that can run directly in modern browsers.
```

[Chinese version](./README.md#鹈鹕骑行-3d-提示词)

### The Pelican Postman

[English](./world/pelican-postman/prompt.en.md) · [中文](./world/pelican-postman/prompt.zh.md)

## Contribute

**[Submit a scene](https://github.com/niaonao/pelecanus/discussions/new?category=模型实测投稿)** generated from an original prompt. Attach runnable HTML and include the challenge, prompt language and model version. Add the tool, reasoning effort, execution time and follow-up runs if available. [Browse submissions](https://github.com/niaonao/pelecanus/discussions/categories/模型实测投稿).

**[Share a fun find](https://github.com/niaonao/pelecanus/discussions/new?category=测评趣图投稿)** with a screenshot, GIF or clip. Include the scene link and steps to reproduce it. Selected posts appear in the [gallery](https://niaonao.github.io/pelecanus/#moments) with a link to the original discussion.

### Update the catalog

Save cycling scenes in [html/](./html/) and covers in [img/works/](./img/works/). Postman files live under [world/pelican-postman/](./world/pelican-postman/). Add an entry to [works.json](./works.json) and run these commands with Python 3.10+.

```bash
python scripts/build-catalog.py
python scripts/build-catalog.py --check
```

The script updates the `CATALOG` blocks in both READMEs and both galleries, and rewrites [WORKS.md](./WORKS.md).

## Credits and license

Inspired by [Artificial Analysis’s pelican SVG challenge](https://artificialanalysis.ai/microevals/generate-an-svg-of-a-pelican-riding-a-bicycle-1777416860523). See [articles and demos](./README.md#参考与演示).

[Apache License 2.0](./LICENSE)
