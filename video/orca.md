---
title: Orca 真好用啊，可以把 DSH 和 Codex 装进一个 Agent 联动。
---

你是不是也想在一个 Agent 里，随时切换 Claude Code、Codex、DeepSeek Harness、Antigravity 这些 Agent？那开源的 Orca 就是一个非常好的选择。它在 GitHub 上已经拿到了 16 万 Star，支持 macOS、Windows 和 Linux 桌面端，还有 iOS 和 Android 手机端。

![](https://cdn.paicoding.com/stutymore/01-orca-workbench-20261207104801-c271ba02.jpg)

Orca 不要求你换掉用惯的工具。你已有的订阅账号、本地电脑和远程服务器，都能直接接进来。不管是后台无人值守、在桌面端同时跑好几个 Agent，还是用手机远程接管，Orca 都能做到。

恭喜看到这里的你，已经成功击败 30% 的学习者。

**那聪明的你一定会问，Orca 都提供了哪些实用功能？**

先看最核心的 Orca Bots。你可以从内置的 24 个模板里挑一个 Bot，也可以从零新建一个，再接上 GitHub、飞书，或者设好定时任务。

比如在飞书里艾特它，让它修一个 Bug；或者让它在早上 9 点，汇总一遍待审的 PR。Bot 会调用你电脑上的 Claude Code 或者 Codex 去干活，测试通过后，再把 PR 链接发回来。中途遇到需要你审批或者回答的问题，请求会汇总到 Needs you 列表里，你点一下确认，它就能接着跑。

碰上大需求时，还可以用 Orchestrate Agents。你先把目标交给一个协调 Agent，它会把任务拆成几个子任务，分给不同的 Worker 并行处理，最后把结果汇总给你。每个子任务还能指定不同的工具，比如让 Claude Code 改代码，同时让 Codex 做审查。

![](https://cdn.paicoding.com/stutymore/02-orca-bots-20261207104801-ad02efe5.webp)

恭喜看到这里的你，已经成功击败 50% 的学习者了。

**那聪明的你肯定会继续问，Orca 还有哪些省心的功能？**

打开桌面端后，你可以把 Agent、终端、内置浏览器和代码 Diff 分屏。每个任务都会自动开一个独立的 Git Worktree，几个 Agent 同时改一个仓库，文件也不会冲突。

对话界面和终端也能互相切换。想看整洁的对话记录、图表和折叠好的工具输出，就用 Chat UI；想看原始的命令行日志，就把同一段会话接进终端继续跑，上下文不会丢。做到一半想换个思路，输入 fork 命令，就能从当前对话分出一条新的路线；也可以把做了一半的任务，交给另一个 Agent 接着做。

改前端时，可以打开内置浏览器的 Design Mode。点一下页面上的按钮或者模块，Orca 就会把这个元素的 HTML、CSS 样式、截图和源码行号，一起放进输入框。Agent 改完后页面会热重载，当场就能核对效果。

![](https://cdn.paicoding.com/stutymore/03-design-mode-and-diff-20261207104802-a325b449.webp)

恭喜看到这里的你，成功击败 70% 的学习者了。

**聪明的你可能会继续问，Orca 能让 Agent 远程干活吗？**

Orca 支持本地电脑、SSH 远程主机、自建的 Remote Orca Server，以及按工作区启停的 Cloud VM。

你可以把 Remote Orca Server 装在一台一直开着的 Mac mini 或者 Linux 服务器上。

再把手机端配对好，出门在外也能远程看到所有任务。Agent 需要等你确认，或者任务完成时，手机会马上收到推送，点进去就能回复、审批。

除了图形界面，Orca 还把界面上能点的操作，都做成了命令行工具。给 Agent 装上 orca-cli 这个 Skill 之后，Agent 自己就能新建 Worktree、用内置浏览器截图和点按钮，甚至连接 iOS 模拟器，做点击和手势测试。

![](https://cdn.paicoding.com/stutymore/04-mobile-companion-20261207104802-1c8c20d2.webp)

恭喜看到这里的你，成功击败 90% 的学习者了。

**最后聪明的你还会问，Orca 底层是怎么管住这么多 Agent 的？**

Orca 准备了两套接入方式。所有命令行工具，都可以通过伪终端统一托管，只要能在终端里跑的 Agent，都能接进来。而 Claude Code、Codex、Grok、Antigravity、DeepSeek Harness 这些常用工具，Orca 会通过各自的 SDK 或者结构化协议来通信，把消息、工具调用和会话状态，同步记录到 Orca 里。

后台还跑着一个独立的终端守护进程。就算桌面端重启或者更新，本地会话也能恢复，上下文不会丢。

再看任务隔离和协作。

每个任务的 Git Worktree，都是磁盘上一份独立的仓库副本，互相不会改到对方的文件。

多 Agent 编排靠的是一套持久化的收件箱，协调 Agent 和 Worker 之间通过消息同步进度，需要你决策的地方会停下来，等通过后再继续。

最后看远程协作。

用远程服务器时，仓库、终端和 Agent 进程都在服务器上，手机只负责显示界面。两端通过局域网或者加密中继通信，传输的消息也会加密。

Bot 的人设和记忆，分别存在 SOUL.md 和 MEMORY.md 两个 Markdown 文件里，你随时都能打开查看和修改。

![](https://cdn.paicoding.com/stutymore/05-orca-architecture-20261207104802-cb1e2648.png)

恭喜你升到王者段位了，成功击败 99% 的学习者。

最后简单总结一下。Orca 是一个开源的跨平台 Agent 工作台，不用换掉现有的订阅，就能把 30 多个 Agent 放在一起调度。

这个知识点你学会了吗？想解锁更多 Agent 硬核知识，点赞关注，我是二哥，咱们下期见！

<!-- video-covers:start -->
## 视频封面

![4:3 官方 Logo 风视频封面](https://cdn.paicoding.com/stutymore/orca-cover-4x3-20261207105942-fe987370.png)

![3:4 官方 Logo 风视频封面](https://cdn.paicoding.com/stutymore/orca-cover-3x4-20261207105942-2db3bc2b.png)
<!-- video-covers:end -->
