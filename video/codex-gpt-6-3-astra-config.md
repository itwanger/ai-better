---
title: Codex（6.3 Astra）必改的6个配置。
---

刚把 Codex 升级到 GPT-6.3 Astra 模型，先别着急着让它干活，我把必改的 6 个配置一次性给你讲清楚。这样你的 Codex 才能真正发挥出 GPT-6.3 Astra 的威力。

![](https://cdn.paicoding.com/stutymore/codex-gpt-6-3-astra-config-01-20261214155254-00aebc11.png)

持久模式让 Codex 持续干活，提升上下文窗口大小让 Codex 减少上下文压缩，精简 AGENTS.md 减少无效指令的干扰。

用好原生音视频理解让 Codex 自己看、自己听、自己验收，推理档位优先选 Medium 可以让你省 Token 省额度，后续消息改成 Steer，可以让你随时插话，及时纠偏。废话不多说，点赞关注，咱们走起。

第一个，持久模式。

这个模式默认是关着的。打开 Codex 的设置，在常规里找到【持续模式】，也就是 Persistent，把开关打开。新建线程的时候，点一下模型选择器旁边的无限符号，这个线程就进入持久模式了。

![](https://cdn.paicoding.com/stutymore/codex-gpt-6-3-astra-config-02-20261214155258-1e4eb5d6.gif)

开了以后，Astra 会围绕着同一个目标反复试错，推翻自己的假设，再跑测试校验，一干就是好几个小时。官方拿 max 档做过对比，在 KernelGen 1P 测试中，给持久模式每道题最多 24 个小时，得分从 60.8% 涨到了 76.5%。我开了好几个持久任务，连续跑了超过 12 个小时，求职派已经上线，词元派也快做完了。

![](https://cdn.paicoding.com/stutymore/codex-gpt-6-3-astra-tips-05-20261213091912-33fdf5ea.png)

它最适合能自己检查进度的任务，比如功能做完、测试全部通过。官方也提醒过，持久模式会多花不少 Token。改一个文件的小活就别开了，等额度快重置的时候，再开着它狠狠蹬。

第二个，上下文窗口。

Codex 给 Astra 默认开的上下文窗口是 27.2 万 Token，可实际上它最多能开到 87.2 万。当上下文达到一定的阈值，Codex 就会自动压缩前面的对话，压得越频繁，你早先交代的一些细节就越容易丢。

桌面版改起来也不难。打开设置，在搜索框里输入 config.toml，点 Open config.toml。在文件最上面加上一行 `model_context_window = 872000`，如果已经有这一项了，直接改数字就行。保存之后重新打开 Codex。当然了，87.2 万只是上限，你真往里面塞了几十万 Token，额度掉得也会更快。日常的小项目用默认值就够了。

![](https://cdn.paicoding.com/stutymore/codex-gpt-6-3-astra-config-04-20261214155259-4479f1fa.gif)

第三个，精简 AGENTS.md。

以前模型不够聪明，我们习惯在 `AGENTS.md` 里一条一条打补丁。OpenAI 给 Astra 写的提示词指南里，第一条建议就是从现有的提示词出发，把格式、代码风格和前端设计这类宽泛的要求，一条一条删掉试一下。

![](https://cdn.paicoding.com/stutymore/codex-gpt-6-3-astra-tips-11-20261213091916-d1406d72.png)

Codex 每次开始干活前，都会先读一遍 `AGENTS.md`，里面过时的、重复的、互相打架的规则越多，对模型的干扰就越大。该留下的，是项目本身的约定、设计要求，还有应用依赖的输出格式。你也可以让 Codex 先读一遍官方指南，再对照你的 `AGENTS.md` 列出可以删的规则，你审一遍再动手。谨慎一点，就拿同一批任务对比一下删前删后的效果。

第四个，原生音视频理解。

这是 Astra 第一次能原生感知画面里的动作和声音。以前模型看视频要先抽几张截图，听音频要先转成文字。Astra 把声音当成 Token 吃进去，还会自己决定对某几秒用更高的帧率重看一遍。在 Codex 里，把视频或者录音文件拖进输入框，接着提问就行。

![](https://cdn.paicoding.com/stutymore/codex-gpt-6-3-astra-config-06-20261214155300-79cf060c.gif)

我用它做 Remotion 视频和小游戏，会在提示词末尾加一段话。你也可以直接把这段话写进项目的 `AGENTS.md` 里，以后就不用每次都说了。每次渲染完，先带着声音从头到尾看一遍，检查动作顺不顺、音效和画面对不对得上，把问题按时间戳列出来，修完再渲染一遍。这样 Codex 就能自己看、自己听、自己验收，不用每次都等你去挑毛病。

第五个，推理档位优先选 Medium。

很多人一换新模型，就想把档位拉到 max。OpenAI 的发布页给过一组数据，对于 medium 档，Astra 和其他几款旗舰模型相比，在几个关键评测上拿到了最高分，单个任务的成本也最低。

![](https://cdn.paicoding.com/stutymore/codex-gpt-6-3-astra-config-07-20261214155301-ec17c2b0.gif)

所以日常写代码、改 Bug，medium 就够用，省 Token 也省额度。遇到特别棘手的 Bug，或者涉及多个模块的架构调整，再往上调。要它连续干几个小时的大活，就把前面讲的持久模式打开。注意啊，持久模式一旦打开，推理档位就固定了，这时候你就没法再手动选 Medium 了。

第六个，后续消息改成 Steer。

打开设置，在常规里找到后续消息这一项，这里有两个选项。Queue 会等当前这一轮跑完，再把你的消息当成下一轮发出去。Steer 会把消息插进正在跑的这一轮，Astra 边干边调整方向，不用等这一轮结束。

![](https://cdn.paicoding.com/stutymore/codex-gpt-6-3-astra-config-08-20261214155302-6820d884.gif)

GPT-6.3 Astra 优化了 Steer 模式，可以放心大胆的用了，上一代确实存在容易丢失目标的问题，但这一代我试了试，几乎没有任何影响。

![](https://cdn.paicoding.com/stutymore/codex-gpt-6-3-astra-tips-20261214090726.png)

最后简单总结一下。持久模式让 Codex 持续干活，上下文窗口调大减少压缩，`AGENTS.md` 删掉宽泛的规则。再让它自己看、自己听、自己验收，档位优先 medium，后续消息改成 Steer，跑偏了随时拉回来。

这个知识点你学会了吗？想解锁更多 Agent 硬核知识，点赞关注，我是二哥，咱们下期见！

<!-- video-covers:start -->

## 视频封面

![](https://cdn.paicoding.com/stutymore/codex-gpt-6-3-astra-config-cover-3x4-20261214173838-d90e97c1.png)

![](https://cdn.paicoding.com/stutymore/codex-gpt-6-3-astra-config-cover-16x9-20261214173838-9cc7d078.png)

![](https://cdn.paicoding.com/stutymore/codex-gpt-6-3-astra-config-cover-4x3-20261214173838-e0b6907b.png)

<!-- video-covers:end -->
