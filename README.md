<p align="center">
  <a href="https://niaonao.github.io/pelecanus/"><img src="./assets/pelican.svg" width="76" alt="Pelecanus"></a>
</p>
<h1 align="center">Pelecanus</h1>
<p align="center">
  让不同的 AI 模型用 Three.js 做一只骑自行车的鹈鹕。在线试骑，并排对照，查看源码。
</p>
<p align="center">
  <a href="https://niaonao.github.io/pelecanus/"><strong>打开交互画廊</strong></a> ·
  <a href="./WORKS.md">作品与源码</a> ·
  <a href="#提示词">提示词</a> ·
  <a href="#参与项目">参与项目</a> ·
  <a href="./README.en.md">English</a>
</p>

<!-- CATALOG:FEATURED -->
| [鹈鹕骑行 3D · 36](https://niaonao.github.io/pelecanus/#gallery) | [鹈鹕邮差 · 6](https://niaonao.github.io/pelecanus/world/pelican-postman/) |
| :---: | :---: |
| [<img src="./img/works/Claude-Opus-5.5.webp" alt="鹈鹕骑行 3D" width="480">](https://niaonao.github.io/pelecanus/html/Claude-Opus-5.5-ClaudeCode.html) | [<img src="./world/pelican-postman/img/GPT-6.3-Astra-Ultra-Codex-ride.jpg" alt="鹈鹕邮差" width="480">](https://niaonao.github.io/pelecanus/world/pelican-postman/html/GPT-6.3-Astra-Ultra-Codex.html) |
| [Claude Opus 5.5](https://niaonao.github.io/pelecanus/html/Claude-Opus-5.5-ClaudeCode.html) · [源码](./html/Claude-Opus-5.5-ClaudeCode.html) · [GIF](./img/opus5.5.gif) | [GPT-6.3 Astra](https://niaonao.github.io/pelecanus/world/pelican-postman/html/GPT-6.3-Astra-Ultra-Codex.html) · [源码](./world/pelican-postman/html/GPT-6.3-Astra-Ultra-Codex.html) · [GIF](./world/pelican-postman/img/GPT-6.3-Astra-Ultra-Codex.gif) |

<p align="center"><a href="https://niaonao.github.io/pelecanus/?compare=gpt-6-astra,glm-5-3#worlds"><strong>打开示例对照 →</strong></a> · <a href="./WORKS.md">共 42 件作品</a> · <a href="./LICENSE">Apache 2.0</a></p>
<!-- /CATALOG:FEATURED -->

## 从哪儿开始

- **看动作**　选两件骑行作品加入对照，点击「运行两个场景」。盯住一只蹼足看一整圈，它有没有离开踏板？再看车轮转速能不能跟上路面。
- **玩故事**　《鹈鹕邮差》里，海港建在迁徙的巨鲸背上。邮差晚到了几秒，收件人住的整条街都游走了。在上方 GPT-6.3 Astra 版本中，用方向键接管，按 `E` 交回自动驾驶，按 `R` 重来。
- **读代码**　点作品卡片的「源码」查看完整 HTML，或在[作品索引](./WORKS.md)查找模型、工具、推理档位和耗时。每件作品保留一次生成结果，设置和续跑次数可能不同，耗时口径见索引。

## 最近收录

<!-- CATALOG:LATEST -->
- **2026-12-28** · 鹈鹕邮差 · Pelican Post · [GPT-6.3 Astra · Persistent · Codex](https://niaonao.github.io/pelecanus/world/pelican-postman/html/GPT-6.3-Community-22.html)
- **2026-12-26** · 鹈鹕邮差 · [Claude Sonnet 5.6 · Max · Claude Code](https://niaonao.github.io/pelecanus/world/pelican-postman/html/Claude-Sonnet-5.6-Max-ClaudeCode.html)
- **2026-12-25** · 鹈鹕骑行 3D · [Claude Sonnet 5.6 · Max · Claude Code](https://niaonao.github.io/pelecanus/html/Claude-Sonnet-5.6-Max.html)
<!-- /CATALOG:LATEST -->

## 本地运行

画廊是静态网页，无需构建。下载仓库后可以直接打开 [index.html](./index.html)，也可以用 Python 启动本地服务。

```bash
git clone --depth 1 https://github.com/niaonao/pelecanus.git
cd pelecanus
python -m http.server 8000 --bind 127.0.0.1
```

访问 [127.0.0.1:8000](http://127.0.0.1:8000/)。实时场景需要浏览器支持 WebGL，部分作品会从 CDN 加载 Three.js。默认显示静态封面，可点击「试玩」或开启「自动预览」。

## 提示词

### 鹈鹕骑行 3D 提示词

<details>
<summary>中文提示词</summary>

```text
使用 Three.js 创建一个精致、可交互的 3D 网页场景：一只鹈鹕正在骑自行车。

鹈鹕、自行车、环境、动画、灯光、摄像机和交互均通过程序实现。鹈鹕需要真实地骑自行车，并具有协调的腿部、脚踏、车轮和身体运动。

不要使用 SVG、2D Canvas、外部 3D 模型或预渲染动画。

最终输出一个可以直接在现代浏览器中运行的完整 HTML 文件。
```

</details>

<details>
<summary>英文提示词</summary>

```text
Create a sophisticated, interactive 3D web scene using Three.js: a pelican riding a bicycle.

The pelican, bicycle, environment, animation, lighting, camera, and interactions are all implemented procedurally. The pelican needs to realistically ride a bicycle with coordinated leg, pedal, wheel, and body movements.

Do not use SVG, 2D Canvas, external 3D models, or pre-rendered animations.

The final output is a complete HTML file that can run directly in modern browsers.
```

</details>

### 鹈鹕世界 · 鹈鹕邮差

[中文提示词](./world/pelican-postman/prompt.zh.md) · [英文提示词](./world/pelican-postman/prompt.en.md)

## 参与项目

**提交实测作品**　使用对应题目的原提示词生成作品，在 [GitHub Discussions 投稿](https://github.com/niaonao/pelecanus/discussions/new?category=模型实测投稿)时上传可运行的 HTML，注明题目、提示词语言和模型版本。欢迎附上工具、推理档位、耗时和续跑记录。[浏览已有投稿](https://github.com/niaonao/pelecanus/discussions/categories/模型实测投稿)

**分享有趣的瞬间**　[提交截图、GIF 或短录屏](https://github.com/niaonao/pelecanus/discussions/new?category=测评趣图投稿)，用一句话描述发现，尽量附上原作品和复现步骤。入选[首页趣图](https://niaonao.github.io/pelecanus/#moments)会链接到[社区原帖](https://github.com/niaonao/pelecanus/discussions/categories/测评趣图投稿)。

### 维护作品目录

骑行作品和封面分别放在 [html/](./html/) 和 [img/works/](./img/works/)，邮差作品放在 [world/pelican-postman/](./world/pelican-postman/)。参照相邻条目更新 [works.json](./works.json)，再用 Python 3.10+ 生成并校验目录。

```bash
python scripts/build-catalog.py
python scripts/build-catalog.py --check
```

脚本会更新两份 README、两处画廊的 `CATALOG` 区块和整个 [WORKS.md](./WORKS.md)。直接修改生成区块的内容会在下次生成时被覆盖。

## 参考与演示

- **鹈鹕骑行 3D** · [CSDN 博客](https://blog.csdn.net/niaonao/article/details/165008168) · [掘金文章](https://juejin.cn/post/7684937171811221513) · [Bilibili 视频](https://www.bilibili.com/video/BV11GYv6oEJG/)
- **鹈鹕世界 · 鹈鹕邮差** · [Bilibili 视频](https://www.bilibili.com/video/BV1U6UFzREmS/)
- 灵感来源见 [Artificial Analysis 的鹈鹕骑自行车 SVG 挑战](https://artificialanalysis.ai/microevals/generate-an-svg-of-a-pelican-riding-a-bicycle-1777416860523)。

<details>
<summary>AA 智能榜单快照（2026-12-23）</summary>

以下是 Artificial Analysis 在 2026-12-23 的智能指数和单任务成本对照快照。点击第一张图可查看[最新交互榜单](https://artificialanalysis.ai/models#intelligence)。

[![Artificial Analysis Intelligence Index（2026-12-23）](img/Artificial%20Analysis%20Intelligence%20Index%20%2823%20Dec%20%2726%29.png)](https://artificialanalysis.ai/models#intelligence)

![Artificial Analysis 智能指数与单任务成本（2026-12-23）](img/Intelligence%20Index%20vs-%20Cost%20per%20Task%20%2823%20Dec%20%2726%29.png)

</details>

## License

[Apache License 2.0](./LICENSE)
