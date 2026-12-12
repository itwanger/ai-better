---
title: GPT-6.3 Astra炸裂发布，口碑逆袭，用量直接翻 3 倍。
---

12 月 11 日，OpenAI 发布了新一代旗舰模型 GPT-6.3 Astra，这个模型真的很炸裂，口碑直接逆袭。这次 OpenAI 不仅把订阅用户的可用额度翻了 3 倍，API 的推理速度还提升了 25%，Sam Altman 甚至自嘲说，“请原谅我们的上一个模型 GPT-6.2 Astra”。

![](https://cdn.paicoding.com/stutymore/gpt-6-3-astra-01-openai-demos-20261212121557-1e29ce64.gif)

先看官方放出的两组 Case。第一组是单机位拍摄的网球对打视频，模型一边看球员跑动，一边听击球声、落地声和球鞋摩擦声，反推出网球在空中的三维轨迹，并画出了过网高度的视角和俯视的落点图。第二组是端到端开发演示，模型从零搭起一个货运追踪网站，接着做出一段海底动画，再把海底场景改造成打开浏览器就能玩的小游戏。

恭喜看到这里的你，已经成功击败 30% 的学习者。

**那聪明的你一定会问，GPT-6.3 Astra 为什么能口碑逆袭？**

一方面是修好了上一代让人头疼的协作问题，另一方面是跑分更高，花的钱反而更少。11 月发布的 GPT-6.2 Astra 是真的拉完了，我从 500 刀的订阅直接降到了 100 刀，有两周啥都没干，订阅额度白白浪费，指令遵循的能力差到完全没法用的程度。6.3 重点修了这些问题，官方还在提示词指南里加了新规范，让模型学会自己做判断，遇到阻碍就换个思路。从我自己的体验来看，6.3 Astra 的回应更干脆了，尤其是视频的能力，回到了 6.0 Astra 的水准。

再来看跑分。Terminal-Bench 4.1 主要考终端编程和工具调用，GPT-6.3 Astra 拿到了 67.3 分，花费也更少。同一个榜单上，Claude Fable 5.2 拿到了 65.8 分，Gemini 4 Neon 拿到了 61.2分。也就是说，GPT-6.3 Astra 的成绩最好，花的钱还不到 Fable 5.2 的十分之一。

![](https://cdn.paicoding.com/stutymore/gpt-6-3-astra-02-terminal-bench-20261212121600-d121322a.png)

恭喜看到这里的你，已经成功击败 50% 的学习者了。

**那聪明的你肯定会继续问，能连着干 24 小时的持久模式怎么用？**

持久模式的英文名叫 Persistent，它会先给模型定一个截止时间，最长 24 小时，再给模型配上一个托管的时钟工具，让它自己掌握进度。以前只能在几个固定的推理档位里选，模型往往想完一轮就交卷了。开启持久模式以后，模型会在截止时间前反复看时钟，自己检查前面的假设，跑完测试发现方案走不通，就换个思路重来。它适合给游戏关卡调难度，也适合做大型的代码迁移和重构。

开启的方法很简单。在 Codex 的设置里，找到【常规】，再找到【持续模式】，开启它，然后就能在思考强度选择的时候看到一个【持续】的选项。不过持久模式会多消耗很多 Token，排队和等待外部工具的时间，也会算进这 24 小时里。

![](https://cdn.paicoding.com/stutymore/gpt-6-3-astra-03-clock-20261212121602-12ad0295.gif)

恭喜看到这里的你，成功击败 70% 的学习者了。

**聪明的你可能会继续问，现在哪些用户能用上 GPT-6.3 Astra？**

目前 ChatGPT Work、Codex 和 API 都已经开放了，Plus、Pro、Business、Enterprise 和 Edu 的订阅用户都可以用。开发者除了可以通过 OpenAI API 调用，还能在 GitHub Copilot 和 Google Cloud 这些平台上接入。

![](https://cdn.paicoding.com/stutymore/gpt-6-3-astra-04-access-20261212121603-eb5fcf70.png)

**聪明的你接着还会问，它听音频、看视频的能力为什么这么强？**

因为它把过去拼凑起来的老办法，换成了一套原生的方案。先说音频。以前处理录音，要先转成文字再交给模型。现在 GPT-6.3 Astra 会把声音编码成 Token，放进上下文里一起读，一分钟的音频大约占 600 个 Token。

再说视频。以前是从视频里抽出一些画面交给模型，现在 GPT-6.3 Astra 自带一个读视频的工具，叫 video_read。它会像 Agent 一样，自己决定看哪几秒，每秒看几帧。官方举了个例子，视频里的旁白提到了价格变动，模型会先听声音，找到 12 分 30 秒这个位置，再截取前后两秒的画面，每秒看 2 帧，最后把相似的画面合在一起压缩。如果视频涉及隐私，不方便上传，还可以把读取模式切到客户端。这样原视频留在自己的服务器上，模型要哪一段，就只传哪一段。

这样做能省下不少钱。LVBench 评测考的是理解一小时的长视频，GPT-6.3 Astra 在上面拿到了 90.6% 的准确率。

说人话就是 GPT-6.3 Astra 原生支持音视频的理解了。

![](https://cdn.paicoding.com/stutymore/gpt-6-3-astra-05-video-read-20261212121605-3f3908a1.gif)

恭喜看到这里的你，成功击败 90% 的学习者了。

**最后聪明的你还会问，用量真翻了 3 倍？**

ChatGPT Plus、Pro 和 Business 用户能用的额度，变成了上一代的 3 倍。说实话，上一代的额度是真没法用，比 Gemini 4 Neon 和 Opus 5.5 少的不是一星半点，100 刀的 Neon 用不完，一百刀的 Astra 只能用两天。

就连 500 刀的额度都不够用，我之前用 6.2 Astra 来做视频，指令遵循能力差，额度消耗快，最后就放弃了。

这次据我体验，确实是实打实的 3 倍额度，耐用多了。

![](https://cdn.paicoding.com/stutymore/gpt-6-3-astra-06-pricing-20261212121607-d6384454.png)

恭喜你升到王者段位了，成功击败 99% 的学习者。

最后简单总结一下。GPT-6.3 Astra 不仅指令遵循能力强，订阅额度还翻了 3 倍，这次总算把口碑拉了回来。但有一说一，文本能力还是拉，回不到 4o 的巅峰了。

这个知识点你学会了吗？想解锁更多 Agent 硬核知识，点赞关注，我是二哥，咱们下期见！

<!-- video-covers:start -->

## 视频封面

![](https://cdn.paicoding.com/stutymore/gpt-6-3-astra-cover-4x3-20261212125539-a1801b06.png)

![](https://cdn.paicoding.com/stutymore/gpt-6-3-astra-cover-3x4-20261212125539-32181333.png)

![](https://cdn.paicoding.com/stutymore/gpt-6-3-astra-cover-16x9-20261212125539-874fdeb1.png)

![](https://cdn.paicoding.com/stutymore/gpt-6-3-astra-cover-logo-4x3-2x-20261212125401-a73a6bcf.png)

![](https://cdn.paicoding.com/stutymore/gpt-6-3-astra-cover-logo-3x4-2x-20261212125401-eb1a93eb.png)

<!-- video-covers:end -->
