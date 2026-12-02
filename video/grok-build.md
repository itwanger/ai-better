---
title: 你敢信？Cursor 已经成为历史，Grok Build 来了。
---

12 月 1 日，Cursor 正式改名为 Grok Build。桌面端现在叫 Grok Build Desktop，终端版叫 Grok Build TUI。我只能说，AI 时代，一切都来得快，去得也快。

![](https://cdn.paicoding.com/stutymore/grok-build-01-launch-20261202115006-6e4c5c89.png)

有一说一，Cursor 存在的价值确实不大了。现在几乎没有人再用 IDE 写代码，Cursor 的历史使命也算完成了。看看你身边的人，写代码要么用 Claude Code，要么用 Codex，甚至都没人再去审查代码了，IDE 确实成了过去式。

哦，最近两周我已经切换到 Antigravity+Gemini 4 Neon 写代码了。Codex 和 Claude Code 都很少用。

恭喜看到这里的你，已经成功击败 30% 的学习者。

**那聪明的你一定会问，Grok Build Desktop 凭什么比 Cursor 快 3 到 10 倍？**

这次重写的重点是 Agents Window，也就是 Grok Build 里给 Agent 派活的主界面。这个窗口最容易卡顿，官方这次直接改了它的底层架构。

先是让 Agents Window 不再跑在 VS Code 的内核上。VS Code 这类编辑器，本来是给人写代码设计的。官方干脆从零搭了一套新架构，专门用来同时管理几十个、甚至上百个 Agent。

![](https://cdn.paicoding.com/stutymore/grok-build-02-desktop-20261202115006-df9e902a.png)

再是把繁重的计算和状态处理，挪到了独立的 Worker 线程，也就是放到后台去。这样主界面线程就空了出来，只负责响应你的操作。

按官方的数据，整体速度快了 3 到 10 倍，界面响应快了 3 倍，内存占用也降了下来。Grok Build 的网页版也用上了这套新底座，在浏览器里用云端 Agent，体验和桌面端一样。

更有意思的是，这次重写本身，就是用自家的 Grok Build，带着多个 Agent 一起完成的。团队里有工程师、产品经理和设计师。原本计划几个月，结果几周就上线了。

除了重写底层，桌面端最近几周还加了不少新功能。Projects 可以让多人共享同一份上下文。Apps 能一键托管项目，并生成分享链接。官方还基于这套新底座，开放了 Agents SDK。另外，Agent 现在支持本地和云端的 Computer Use，可以直接操作桌面应用，再截图检查。

恭喜看到这里的你，已经成功击败 50% 的学习者了。

**那聪明的你肯定会继续问，Grok Build TUI 换了什么底座？**

![](https://cdn.paicoding.com/stutymore/grok-build-03-harness-20261202115006-4c115820.png)

这次发布的 Grok Build 2.0.5，把原来分开维护的 Grok CLI 和 Cursor CLI，合成了一个终端工具。界面还是 Grok Build TUI，但底层的引擎换成了 Cursor Agent Harness，负责调用工具、管理上下文和执行任务。

换了新底座之后，终端里能选的模型也多了。输入 `/model`，除了自家的 Grok 4.7，还能用 Claude、Gemini、GPT，以及 Kimi、DeepSeek、Qwen 这些开源模型。不想每次都手动选，也可以切到 Auto 模式，让它根据任务自动挑模型，兼顾效果和成本。

恭喜看到这里的你，成功击败 70% 的学习者了。

**聪明的你可能会继续问，换上新底座后，终端多 Agent 有哪些新玩法？**

![](https://cdn.paicoding.com/stutymore/grok-build-04-workflow-20261202115009-0c1dc0ba.gif)

先说 Code Mode，也就是用代码来编排工作流。你可以在项目的 `.grok/workflows` 目录下写 JavaScript 代码，也可以让 Agent 现场生成脚本。遇到大型重构或者跨模块的任务，它会先把任务拆成多个步骤，再交给上百个 Sub-agent 并行处理，跑完后自己验证，最后汇总成一份报告给你。

再说 Sub-agent 之间的协作。同一个会话里的 Sub-agent，现在可以互相发消息。某个 Sub-agent 卡住了，可以和其他 Sub-agent 沟通，一起把问题解决掉。Sub-agent 最多能嵌套 5 层。在终端的会话记录里，你可以展开查看它们的对话。想插手的话，先选中一个正在运行的 Sub-agent，再按回车和空格，就能给它发新指令。

还可以跨会话、跨设备干活。有了动态记忆，Agent 能从历史会话里积累经验，下次打开时，接着上次的进度继续干。

在终端输入 `/remote`，开启远程控制。然后用手机上的 Grok Build 应用，就能查看进度、发指令，还能审批工具调用。命令执行、改文件和跑测试，仍然在本地电脑上完成，照样遵守本地的权限和 Sandbox 规则。

想关掉终端的话，先在空的输入框里敲 `&`，或者执行 `grok cloud send`。这样当前会话和还没提交的 Git 改动，会一起交给云端 Agent。终端关了，任务也会继续跑。

恭喜看到这里的你，成功击败 90% 的学习者了。

**最后聪明的你还会问，怎么从其他终端工具迁移过来？**

![](https://cdn.paicoding.com/stutymore/grok-build-05-migrate-20261202115009-8b046db2.png)

新用户安装终端版，只要执行官网给的 curl 命令就行。安装脚本会同时配好 `grok` 和 `agent` 两个命令，原来调用 `agent` 的自动化脚本，不用改也能照常运行。

老用户升级也很简单。用旧版 Grok CLI 的，执行 `grok update --channel unified`。升级之后，原来的设置、MCP 服务、Skill、Hook 和历史会话都会保留。

如果你平时用 Claude Code 或者 Codex，切过来也很方便。在 Grok Build TUI 里输入 `/import-claude`，就能把 Claude Code 的权限设置、环境变量、MCP 服务和 Hook 一次导进来。输入 `/resume-claude` 或者 `/resume-codex`，还能把之前没做完的会话接过来，继续往下做。

恭喜你升到王者段位了，成功击败 99% 的学习者。

最后简单总结一下。SpaceX 把 Cursor 并进了 Grok，桌面端改名为 Grok Build Desktop，终端版升级为 Grok Build TUI。桌面端的 Agents Window 不再依赖 VS Code 内核，计算也挪到了独立的 Worker 线程，速度快，内存占用也更低。

这个知识点你学会了吗？想解锁更多 Agent 硬核知识，点赞关注，我是二哥，咱们下期见！

<!-- video-covers:start -->
## 视频封面

![3:4 视频封面](https://cdn.paicoding.com/stutymore/grok-build-cover-3x4-20261202121646-b49236fb.png)

![16:9 视频封面](https://cdn.paicoding.com/stutymore/grok-build-cover-16x9-20261202121646-4e197bf1.png)

![4:3 视频封面](https://cdn.paicoding.com/stutymore/grok-build-cover-4x3-20261202121646-39fd071f.png)
<!-- video-covers:end -->
