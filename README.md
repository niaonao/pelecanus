# Pelecanus

## 关于项目

Pelecanus 是一个 AI 创意项目和交互式 3D 画廊。不同的大模型从同一个提示词出发，用 Three.js 创作“一只正在骑自行车的鹈鹕”。打开作品，可以比较各个场景的视觉风格、运动节奏和交互方式。

目前画廊以「鹈鹕骑行 3D」为主，持续收录新作品。新系列「鹈鹕世界」从《鹈鹕邮差》起步，让观众在故事中随时接过车把。

[完整作品与源码索引](./WORKS.md) · [提示词](#提示词) · [参考与演示](#参考与演示)

## 鹈鹕骑行 3D

[浏览骑行画廊](https://niaonao.github.io/pelecanus/#gallery) · [并排对照](https://niaonao.github.io/pelecanus/#worlds)

### 精选作品

<!-- CATALOG:FEATURED -->
**Claude Opus 5.5 · Pelican on a Bicycle**

鹈鹕沿着秋日公路骑行。[打开交互作品](https://niaonao.github.io/pelecanus/html/Claude-Opus-5.5-ClaudeCode.html)

[![Claude Opus 5.5 的 3D 场景实录](./img/opus5.5.gif)](https://niaonao.github.io/pelecanus/html/Claude-Opus-5.5-ClaudeCode.html)
<!-- /CATALOG:FEATURED -->

## 鹈鹕世界

### 鹈鹕邮差

一只鹈鹕，骑着自行车，去给海上的一条街送信。[浏览邮差画廊](https://niaonao.github.io/pelecanus/world/pelican-postman/)

[![GPT-6.3 Astra Ultra 的《鹈鹕邮差》实录，邮差骑过街道，在吊桥前停下](./world/pelican-postman/img/GPT-6.3-Astra-Ultra-Codex.gif)](https://niaonao.github.io/pelecanus/world/pelican-postman/html/GPT-6.3-Astra-Ultra-Codex.html)

## 最近上新

<!-- CATALOG:LATEST -->
- **2026-12-26** · 鹈鹕世界 · 鹈鹕邮差 · [Claude Sonnet 5.6 · Max · Claude Code](https://niaonao.github.io/pelecanus/world/pelican-postman/html/Claude-Sonnet-5.6-Max-ClaudeCode.html)
- **2026-12-25** · 鹈鹕骑行 3D · [Claude Sonnet 5.6 · Max · Claude Code](https://niaonao.github.io/pelecanus/html/Claude-Sonnet-5.6-Max.html)
- **2026-12-24** · 鹈鹕骑行 3D · [Gemini 4 Helium · Extra High · Antigravity](https://niaonao.github.io/pelecanus/html/Gemini-4-Helium-Extra-High-Antigravity.html)、[GPT-6.3-Astra · Ultra · Codex](https://niaonao.github.io/pelecanus/html/GPT-6.3-Astra-Ultra-Codex-Community.html)
- **2026-12-24** · 鹈鹕世界 · 鹈鹕邮差 · [Gemini 4 Carbon · High · Antigravity](https://niaonao.github.io/pelecanus/world/pelican-postman/html/Gemini-4-Carbon-High-Antigravity.html)、[Gemini 4 Neon · Extra High · Antigravity](https://niaonao.github.io/pelecanus/world/pelican-postman/html/Gemini-4-Neon-Extra-High-Antigravity.html)、[DeepSeek V4.1 Flash 1214 · High · Workbuddy](https://niaonao.github.io/pelecanus/world/pelican-postman/html/DeepSeek-V4.1-Flash-1214-High-Workbuddy.html)
<!-- /CATALOG:LATEST -->

[查看全部作品与源码](./WORKS.md)

## 模型实测投稿

[浏览模型实测投稿](https://github.com/niaonao/pelecanus/discussions/categories/%E6%A8%A1%E5%9E%8B%E5%AE%9E%E6%B5%8B%E6%8A%95%E7%A8%BF) · [提交实测作品](https://github.com/niaonao/pelecanus/discussions/new?category=%E6%A8%A1%E5%9E%8B%E5%AE%9E%E6%B5%8B%E6%8A%95%E7%A8%BF)

使用对应题目的提示词生成作品。登录 GitHub 后，上传可运行的 HTML，注明题目、提示词语言、模型版本。运行工具、思考档位、耗时和续跑情况有记录就填写。欢迎附上改变故事走向的操作和截图。

## 测评趣图

[看精选趣图](https://niaonao.github.io/pelecanus/#moments) · [浏览社区分享](https://github.com/niaonao/pelecanus/discussions/categories/%E6%B5%8B%E8%AF%84%E8%B6%A3%E5%9B%BE%E6%8A%95%E7%A8%BF) · [提交测评趣图](https://github.com/niaonao/pelecanus/discussions/new?category=%E6%B5%8B%E8%AF%84%E8%B6%A3%E5%9B%BE%E6%8A%95%E7%A8%BF)

登录 GitHub 后，上传截图、GIF 或短录屏，并用一句话描述。有原作品链接也欢迎附上。需要特定视角或操作时，请附上复现步骤。发帖后可以在「浏览社区分享」里看到，维护者会挑选部分帖子收录到首页。收录时添加封面、标题、模型、标签、原作品链接和 Discussions 原帖链接，读者可以回到原帖回复。

## 本地体验

下载或克隆仓库，用现代浏览器打开 [index.html](./index.html)。部分作品通过 CDN 加载 Three.js，需要联网。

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
