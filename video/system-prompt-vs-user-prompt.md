---
title: 什么是系统提示词，和用户提示词有什么区别？
---

你在 Claude Code 里输入一句“按照像素风 Skill 生成视频”，模型收到的远不止这几个字。前面还有一大段你看不到的内容，就是系统提示词。

![](https://cdn.paicoding.com/stutymore/system-prompt-vs-user-prompt-01-claude-code-request-20261209114946-26a46e9c.png)

Claude Code 内置的系统提示词包括 Agent 的身份和回复格式、工程规范、工具的使用方法，以及安全规则，大约会占用 4200 个 Token。

恭喜看到这里的你，已经成功击败 30% 的学习者。

**那聪明的你一定会问，系统提示词和用户提示词有什么区别？**

在模型眼里，它们最后都会拼成同一条 Token 序列。送进模型之前，Harness 会按一套模板，给每条消息套上特殊的 Token，再首尾相接，拼成一整段文本。

以 Qwen4 为例，系统提示词会被包在 `<|im_start|>system` 和 `<|im_end|>` 之间，用户提示词则换成 `<|im_start|>user` 开头。模板还会在最前面插入一段系统提示词，写上推理强度，比如 “Reasoning effort is set to high.”。如果你传了工具，工具定义也会追加到这一段里。

DeepSeek-V4.1-Flash-1017 的思路差不多。整段文本以起始 Token 开头，开启思考模式后，系统提示词前面会加上 `<｜System｜>` 标记和一行推理强度设置，工具定义同样写进系统提示词。用户提示词前面加 `<｜User｜>`，模型的回复前面加 `<｜Assistant｜>`。

OpenAI 的 Responses API 会用 `developer` 和 `user` 两种角色来区分消息，Qwen4 拿到 `developer` 消息，会按系统提示词来处理；Anthropic 则把系统提示词单独放在请求体最外层的 `system` 字段里。所以单看结构，两者的区别主要在位置和角色标记上。

![](https://cdn.paicoding.com/stutymore/system-prompt-vs-user-prompt-02-chat-templates-20261209114946-c0f27fce.png)

恭喜看到这里的你，已经成功击败 50% 的学习者了。

**那聪明的你肯定会继续问，都是一串 Token，凭什么系统提示词的优先级比用户提示词高？**

靠的是训练。2024 年 4 月，OpenAI 发了一篇论文，叫 The Instruction Hierarchy，也就是指令层级。论文指出，大模型经常把开发者写的系统提示词，和陌生用户、第三方内容看成同一个优先级，这正是提示词注入能够得手的主要原因之一。

OpenAI 的做法是把优先级训练进模型里。系统消息高于用户消息，用户消息高于工具返回的第三方内容。低优先级的指令和高优先级一致，模型就照着做；一旦发生冲突，就忽略它，实在绕不过去就拒绝。训练之后，防止系统提示词被套出来的能力提升了 `63%`。

这套规矩后来写进了 OpenAI 的 Model Spec。我核对了 2026 年 10 月 29 日的最新版，权限从高到低依次是 Root、System、Developer、User 和 Guideline，模型自己的回复和工具返回的内容，默认没有任何权限。不过要注意，这个优先级是训练出来的倾向，模型层面并没有强制隔离，精心伪装过的外部文本，照样有机会把模型带偏。

![](https://cdn.paicoding.com/stutymore/system-prompt-vs-user-prompt-03-instruction-authority-20261209114946-ea2babc8.png)

恭喜看到这里的你，成功击败 70% 的学习者了。

**聪明的你可能会继续问，CLAUDE.md 算用户提示词还是系统提示词？**

Claude Code 的官方文档写得很清楚，CLAUDE.md 的内容会作为一条用户消息，放在系统提示词后面送进模型，并不属于系统提示词。所以它享受的是用户提示词这一级的待遇。文档的原话是，Claude 会读取 CLAUDE.md 并尽量遵守，但不保证严格执行。

想要系统提示词级别的约束，Claude Code 提供了两个启动参数。`--append-system-prompt` 会把你的内容追加到默认系统提示词的末尾；`--system-prompt` 会把整个系统提示词替换掉。另外，切换 Output Style 也会改动系统提示词，自定义的样式默认会去掉内置的软件工程指令，除非把 `keep-coding-instructions` 设为 `true`。

如果某条规则必须在固定时机执行，比如每次提交前跑一遍测试，那就别写成提示词，改用 Hooks。Hooks 会在固定的生命周期节点执行 Shell 命令，不管模型怎么决定，它都会执行。

![](https://cdn.paicoding.com/stutymore/system-prompt-vs-user-prompt-04-claude-memory-20261209114946-54924d09.png)

恭喜看到这里的你，成功击败 90% 的学习者了。

**最后聪明的你还会问，哪些内容该写进系统提示词？**

OpenAI 在官方文档里给过一个类比。developer 消息就像编程语言里的函数定义，负责系统规则和业务逻辑；user 消息就像调用函数时传入的参数，提供这一次要处理的输入。

比如你要做一个 Java 面试官的 Agent，“每次只问一道题，答错了先给提示再给答案”这类规则，每一轮都不会变，适合写进系统提示词。“考察我 Redis 的持久化机制”是这一轮的任务，放进用户提示词就行。

这样拆分还能省钱。提示词缓存是按前缀匹配的，系统提示词排在最前面，只要它一个字不变，后面每一轮请求都能命中缓存。所以当前时间、用户名这类会变的内容，不要塞进系统提示词，否则从改动的位置开始，后面的缓存都会失效。OpenAI 的文档还写明，从 GPT-6.2 开始，顶层的 `instructions` 参数按未命中缓存的价格计费，要复用的规则得放进第一条 developer 消息，才能享受提示词缓存。

![](https://cdn.paicoding.com/stutymore/system-prompt-vs-user-prompt-05-interviewer-roles-20261209114946-5cd750e4.png)

恭喜你升到王者段位了，成功击败 99% 的学习者。

最后简单总结一下。系统提示词和用户提示词最后都会拼成同一条 Token 序列，区别在于位置、角色标记，以及模型训练时学到的优先级。CLAUDE.md 属于用户提示词，需要强制执行时，就用 `--append-system-prompt` 或 Hooks；自己写 Agent 时，稳定的规则放系统提示词，一次的任务放用户提示词。

这个知识点你学会了吗？想解锁更多 Agent 硬核知识，点赞关注，我是二哥，咱们下期见！

<!-- video-covers:start -->
## 视频封面

![像素风封面（3:4 竖版）](https://cdn.paicoding.com/stutymore/system-prompt-vs-user-prompt-cover-3x4-20261209115033-4c6b7ddf.png)

![像素风封面（16:9 宽屏）](https://cdn.paicoding.com/stutymore/system-prompt-vs-user-prompt-cover-16x9-20261209115033-751eaf96.png)

![像素风封面（4:3 横版）](https://cdn.paicoding.com/stutymore/system-prompt-vs-user-prompt-cover-4x3-20261209115033-b747ad83.png)

![什么是 System Prompt，和用户提示词有什么区别？（4:3 横版高清封面）](https://cdn.paicoding.com/stutymore/system-prompt-vs-user-prompt-orca-4x3-2x-20261209115336-e5ef8dc1.png)

![什么是 System Prompt，和用户提示词有什么区别？（3:4 竖版高清封面）](https://cdn.paicoding.com/stutymore/system-prompt-vs-user-prompt-orca-3x4-2x-20261209115336-e3b2c448.png)
<!-- video-covers:end -->
