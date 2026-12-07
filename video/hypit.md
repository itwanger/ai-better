---
title: Hypit 真猛啊，一条命令就能让 Agent 复刻爆款视频。
---

GitHub 上火了一个开源项目，叫 Hypit，已经拿到 `3.26` 万 Star。它给 Claude Code、Codex 这些 Agent 提供了一套做视频的标记语言。丢进去一条爆款视频，就能复刻成代码，一条命令产出上百个变体。

![](https://cdn.paicoding.com/stutymore/hypit-01-video-variants-20261207114117-60822888.png)

**那聪明的你一定会问，它为什么能批量改版？**

靠的是 `SVML` 标记语言。它把画面、旁白和字幕全部绑定在台词上，不按秒数卡点。底层用 `WhisperX` 识别每个词的发音时刻，改一句台词或者换一种语言，时间轴会自动重排，没改动的素材还会留着复用。

![](https://cdn.paicoding.com/stutymore/hypit-02-word-alignment-20261207114118-43d8baf8.png)

**那聪明的你肯定会继续问，本地怎么装起来跑一遍？**

执行 `npx skills add hypit-ai/hypit -g`，就能装上 `/hypit` 技能。官方放出了三组案例，分别是 `20` 秒球星排行、`18` 秒播客和 `26` 秒街头采访，靠 `64` 个无头 Chromium 进程并发渲染，每条成本 `1.07` 到 `1.15` 美元。用前端代码渲染画面，还能不花模型费用在本地出片。

![](https://cdn.paicoding.com/stutymore/hypit-03-case-costs-20261207114119-954d3131.png)

最后简单总结一下，Hypit 把爆款视频写成了可复用的 `SVML` 代码，改词自动重排时间轴，装上技能就能让 Agent 批量出片。

这个知识点你学会了吗？想解锁更多 Agent 硬核知识，点赞关注，我是二哥，咱们下期见！
