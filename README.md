# Pelecanus

## 关于项目

Pelecanus 是一个 AI 创意实验和交互式 3D 画廊。不同的大模型从同一个提示词出发，用 Three.js 创作“一只正在骑自行车的鹈鹕”。打开作品，可以比较各个场景的视觉风格、运动节奏和交互方式。

[浏览在线画廊](https://niaonao.github.io/pelecanus/#gallery) · [并排对照](https://niaonao.github.io/pelecanus/#worlds) · [完整作品与源码索引](./WORKS.md)

## 精选作品

<!-- CATALOG:FEATURED -->
**Claude Opus 5.5 · Pelican on a Bicycle**

鹈鹕沿着秋日公路骑行。[打开交互作品](https://niaonao.github.io/pelecanus/html/Claude-Opus-5.5.html)

[![Claude Opus 5.5 的 3D 场景实录](./img/opus5.5.gif)](https://niaonao.github.io/pelecanus/html/Claude-Opus-5.5.html)
<!-- /CATALOG:FEATURED -->

## 最近上新

<!-- CATALOG:LATEST -->
- **2026-12-10** · [MiniMax M4 · Qoder](https://niaonao.github.io/pelecanus/html/MiniMax-M4-Qoder.html)、[Qwen4-35B-A3B · GSQ-RCO-IQ3_S](https://niaonao.github.io/pelecanus/html/Qwen4-35B-A3B-GSQ-RCO-IQ3-S.html)
- **2026-12-07** · [MiniMax M3 · Codex](https://niaonao.github.io/pelecanus/html/MiniMax-M3-Codex.html)、[MiniMax M4 · Max · Codex](https://niaonao.github.io/pelecanus/html/MiniMax-M4-Max-Codex.html)
- **2026-11-30** · [Gemini 4 Carbon · High · Antigravity](https://niaonao.github.io/pelecanus/html/Gemini-4-Carbon-High-Antigravity.html)、[Gemini 4 Hydrogen · Extra High · Antigravity](https://niaonao.github.io/pelecanus/html/Gemini-4-Hydrogen-Extra-High-Antigravity.html)、[Gemini 4 Neon · Extra High · Antigravity](https://niaonao.github.io/pelecanus/html/Gemini-4-Neon-Extra-High-Antigravity.html)
<!-- /CATALOG:LATEST -->

[在作品索引中查看全部收录日期](./WORKS.md)

## 模型实测投稿

[浏览模型实测投稿](https://github.com/niaonao/pelecanus/discussions/categories/%E6%A8%A1%E5%9E%8B%E5%AE%9E%E6%B5%8B%E6%8A%95%E7%A8%BF) · [提交实测作品](https://github.com/niaonao/pelecanus/discussions/new?category=%E6%A8%A1%E5%9E%8B%E5%AE%9E%E6%B5%8B%E6%8A%95%E7%A8%BF)

使用项目原提示词生成作品。登录 GitHub 后，上传可运行的 HTML 并注明模型版本。运行工具和思考等级等设置有记录就填写，缺失可留空。

## 测评趣图

[看精选趣图](https://niaonao.github.io/pelecanus/#moments) · [浏览社区分享](https://github.com/niaonao/pelecanus/discussions/categories/%E6%B5%8B%E8%AF%84%E8%B6%A3%E5%9B%BE%E6%8A%95%E7%A8%BF) · [提交测评趣图](https://github.com/niaonao/pelecanus/discussions/new?category=%E6%B5%8B%E8%AF%84%E8%B6%A3%E5%9B%BE%E6%8A%95%E7%A8%BF)

登录 GitHub 后，上传截图、GIF 或短录屏，并用一句话描述。有原作品链接也欢迎附上。需要特定视角或操作时，请附上复现步骤。发帖后可以在「浏览社区分享」里看到，维护者会挑选部分帖子收录到首页。收录时添加封面、标题、模型、标签、原作品链接和 Discussions 原帖链接，读者可以回到原帖回复。

## 实验提示词

<details>
<summary>查看原始提示词</summary>

```text
使用 Three.js 创建一个精致、可交互的 3D 网页场景：一只鹈鹕正在骑自行车。

鹈鹕、自行车、环境、动画、灯光、摄像机和交互均通过程序实现。鹈鹕需要真实地骑自行车，并具有协调的腿部、脚踏、车轮和身体运动。

不要使用 SVG、2D Canvas、外部 3D 模型或预渲染动画。

最终输出一个可以直接在现代浏览器中运行的完整 HTML 文件。
```

灵感来源见 [Artificial Analysis 的鹈鹕骑自行车 SVG 挑战](https://artificialanalysis.ai/microevals/generate-an-svg-of-a-pelican-riding-a-bicycle-1777416860523)。

</details>

<details>
<summary>查看英文版提示词</summary>

```text
Create a sophisticated, interactive 3D web scene using Three.js: a pelican riding a bicycle.

The pelican, bicycle, environment, animation, lighting, camera, and interactions are all implemented procedurally. The pelican needs to realistically ride a bicycle with coordinated leg, pedal, wheel, and body movements.

Do not use SVG, 2D Canvas, external 3D models, or pre-rendered animations.

The final output is a complete HTML file that can run directly in modern browsers.
```

</details>

## 本地体验

下载或克隆仓库后，用现代浏览器直接打开根目录的 `index.html`。也可以打开 `html/` 中任一作品。交互场景需要 WebGL，部分作品通过 CDN 加载 Three.js，需要联网。

## 参考与演示

- 项目说明：[CSDN 博客](https://blog.csdn.net/niaonao/article/details/165008168) · [掘金文章](https://juejin.cn/post/7684937171811221513)
- 视频演示：[Bilibili](https://www.bilibili.com/video/BV11GYv6oEJG/)

<details>
<summary>AA 智能榜单快照（2026-12-06）</summary>

下图是 Artificial Analysis Intelligence Index 在 2026-12-06 的快照，供比较模型时参考。点击图片可查看[最新交互榜单](https://artificialanalysis.ai/models#intelligence)。

[![Artificial Analysis Intelligence Index（2026-12-06）](img/Artificial%20Analysis%20Intelligence%20Index%20%286%20Dec%20%2726%29.png)](https://artificialanalysis.ai/models#intelligence)

![Artificial Analysis 智能指数与单任务成本（2026-12-06）](img/Intelligence%20Index%20vs-%20Cost%20per%20Task%20%286%20Dec%20%2726%29.png)

</details>

## License

[Apache License 2.0](./LICENSE)
