---
title: OpenAI 发布 Skydive，可以用嘴指挥电脑干活，比 Computer Use 快了 17 倍。
---

12 月 14 日，OpenAI 正式推出 Skydive，可以用嘴来指挥电脑进行干活，对比旧版的 Computer Use，它的响应速度快了 17 倍，这是目前 AI 操作电脑最快的方式。

打开它之后，只需要对着麦克风交代需求，话还没说完，它就开始干活了，一边看屏幕，一边帮你在软件里点击、输入和操作菜单。在 OpenAI 的发布会直播里，产品工程负责人 Ari Weinstein 演示了用它打开 Chrome 玩 2048，全速接管的时候，快到眼睛都追不上。

![](https://cdn.paicoding.com/stutymore/openai-skydive-01-20261215121141-8f5df408.gif)

Skydive 不光能点鼠标，还能在屏幕上画圈、写标注。OpenAI 在发布页放了一段 Photoshop 修图的加速录屏，它一边操作，一边在屏幕上回复文字，背景的颜色也能按要求随时改。

在 Adobe Illustrator 里，它能按要求画一个时钟，画完还会给出构图上的修改建议。专业软件的上手门槛，一下子就降低了一大截。官方还提到，整理复杂的表格、微调设计稿、安排日程，也都是它擅长的活。

![](https://cdn.paicoding.com/stutymore/openai-skydive-02-20261215121151-7dff7a75.gif)

OpenAI 用 OSWorld 2.1 做了一轮对比测试，这是一个专门考察桌面多步操作的基准。人类完成一道题的时间，中位数是 1.6 小时。同样用 GPT-6.1 Terra 模型，旧版 Computer Use 平均要 11 分钟，Skydive 在准确率差不多的情况下，平均只要 2 分钟左右。

以前用 Computer Use 会觉得慢，是因为它需要先截一张图发回云端，想明白了再点下一步，然后再截一张图看结果。这次，OpenAI 用 GPT-6.3 Astra 重写了底层的推理栈和客户端。Skydive 不再一张一张地截图，而是把整个桌面变成实时的视频流，连续送进模型。你说的话也会转成音频 Token 流，同步传进去。这样模型就能一边操作，一边看着画面的变化，第一次能感知到变化。

![](https://cdn.paicoding.com/stutymore/openai-skydive-03-20261215121154-5b6f8168.gif)

想在 Mac 上用起来，需要把 Codex 更新到最新版，再点左下角个人资料旁边的新图标，就能启动 Skydive。如果没看到这个图标，退出应用重新打开就好。第一次启动时，按提示打开屏幕录制和控制电脑的权限。设置好以后，点 Dock 栏里的图标，或者按 Control 加空格，随时都能把它叫出来。

![](https://cdn.paicoding.com/stutymore/openai-skydive-20261215133901.png)

在设置的 Integrations 里找到 Skydive，可以写自定义指令，切换模型速度，调整鼠标的移动速度。还能打开保持焦点，方便你边看边打字，也可以随时重置它的记忆。

OpenAI 的开发者账号在发布帖里提到了几个常见场景，比如排查复杂的云控制台，测试刚在本地跑起来的应用，还有上手平时不熟悉的新工具。以前去后台翻配置，在本地界面上验证交互，都得自己一遍遍地点。现在这些活可以交给 Skydive，你在旁边看着，随时用语音插话纠正它。

![](https://cdn.paicoding.com/stutymore/openai-skydive-04-20261215121157-b8207880.gif)

除了操作软件，Skydive 还有一个让人意想不到的玩法。在发布会直播里，工程师打开 Mac 自带的 Photo Booth，对着摄像头玩了一局剪刀石头布。Skydive 看着实时画面，识别双方的手势，在屏幕上显示出名字和比分，一旦分出胜负，就自动按下快门拍照。想让 Skydive 看到你在现实里做什么，让它打开 Photo Booth 就行，这样它的视野就延伸到了屏幕之外。

OpenAI 在发布页还放了一段短片，请来 The Good Bad Things 的联合创始人 Steve Way 和 Danny Kurtzman，聊了聊他们的使用感受。过去想把脑子里的想法做出来，得先搞清楚开哪个软件、点哪个菜单、按哪个快捷键。有了 Skydive，不用记按钮，也不用背快捷键，人只管拿主意，繁琐的点击交给模型。那些因为身体原因或者软件门槛被挡在门外的人，现在开口说话就能指挥整台电脑。

![](https://cdn.paicoding.com/stutymore/openai-skydive-05-20261215121122-694c3b48.png)

把屏幕和鼠标都交给 AI，大家最担心的肯定是安全和控制权。Skydive 把人的操作放在最高优先级，只要你动一下鼠标，或者切到别的应用里敲键盘，控制权就会立刻回到你手上。等你停下来，它还能接着干。想马上结束整个会话，可以点屏幕上的停止按钮，也可以再按一次启动快捷键，或者在 1 秒内连按两下 Esc。

OpenAI 重写了一套实时的安全检查系统，模型操作之前，都会先过一遍检查，发现异常就提前拦下来。遇到发消息、永久删除文件这类高风险的操作，它会先停几秒，等你确认。隐私方面，Skydive 不会保存你的屏幕截图、桌面视频或者麦克风录音。

Skydive 目前只首发上线了 macOS 版的  Codex，Windows 版还在开发中。目前，已经逐步向 ChatGPT Pro 用户开放。

Skydive 和 Codex 共用每周的额度。按官方的估算，如果一整周的额度全拿来跑 Skydive，Pro 200 大约 10 个小时。有一点要特别注意，只要它在后台开着语音监听，就算你一句话不说，也照样会扣额度。所以干完活，记得点一下波形按钮把监听关掉。

![](https://cdn.paicoding.com/stutymore/openai-skydive-06-20261215121137-ff0da36c.png)

这个知识点你学会了吗？想解锁更多 Agent 硬核知识，点赞关注，我是二哥，咱们下期见！

<!-- video-covers:start -->

## 视频封面

![](https://cdn.paicoding.com/stutymore/openai-skydive-cover-3x4-20261215135945-aa63b95a.png)

![](https://cdn.paicoding.com/stutymore/openai-skydive-cover-16x9-20261215135947-30d2cb51.png)

![](https://cdn.paicoding.com/stutymore/openai-skydive-cover-4x3-20261215135948-dfd94f88.png)

<!-- video-covers:end -->
