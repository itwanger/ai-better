---
title: 装上这个Skill，Gemini写出的前端焕然一新
---

同样是用 Gemini 4 Neon 写前端，装不装这个 Skill，写出来的效果差别还挺大。这个 Skill 名叫 Modern Web Guidance，由 Chrome 和 Edge、Firefox、MDN 团队一起维护。它在 11 月 10 号发布了 1.0 正式版，到现在已经在 GitHub 上拿到了 2.8 万 Star。

![](https://cdn.paicoding.com/stutymore/modern-web-guidance-gemini-skill-01-benchmark-20261201095717-d41fb416.png)

先看官方放出的成绩。11 月 20 日，官方用 229 个真实的前端任务和 1950 多条浏览器检查项做了一轮测试。Antigravity CLI 搭配 Gemini 4 Argon，原本的通过率只有 56%，装上这个 Skill 之后涨到了 97%。

恭喜看到这里的你，已经成功击败 30% 的学习者。

**那聪明的你一定会问，装和不装这个 Skill，Gemini 写出来的前端差别有多大？**

实测时，我在装和不装 Skill 的情况下，分别给 Gemini 4 Neon 发了同一段提示词，让它写一个“团队任务工作台”，不能依赖任何第三方框架。

先看没装 Skill 的版本。顶部的进度条是用 div 拼出来的，再用 JavaScript 监听滚动事件来算百分比。模态弹窗是用 div 叠了一层遮罩，开关状态和按键监听都是从头手写的。手风琴靠脚本算高度来展开。

再看装了 Skill 的版本。同样的需求，Gemini 4 Neon 几乎都换成了现代浏览器的原生方案。滚动进度条和卡片淡入交给 CSS 的 animation-timeline 来做，不用再让主线程一直监听滚动事件。主题用 color-scheme 和 light-dark 就能搞定，滚动条和系统控件也会跟着变色。浮动菜单用的是原生的 popover，再配上自动翻转定位，菜单靠近屏幕底部时会翻到上方；点击空白处或者按 Esc 键，浏览器会自动把它收起来。

在细节上，两个版本的差距更大。模态弹窗改用了原生的 dialog 标签，再配合 starting-style 和 allow-discrete，做出了平滑的缩放和毛玻璃入场、退场动画。就连删除确认弹窗，也会默认把焦点放在更安全的“取消”按钮上，防止用户误点。手风琴用同名的 details 标签实现自动互斥。下拉框用的是原生 select 的 base-select 样式，既有颜色圆点，又保留了完整的键盘导航。表单校验改用了 CSS 的 user-invalid 伪类，页面刚打开时不会一片红，等用户填完、离开输入框之后，才会高亮报错。整个页面还有 9 处适配了“减少动态效果”的系统设置，而没装 Skill 的版本只有 1 处。

![](https://cdn.paicoding.com/stutymore/modern-web-guidance-gemini-skill-02-workbench-20261201095717-11a9a3c1.gif)

恭喜看到这里的你，已经成功击败 50% 的学习者了。

**那聪明的你肯定会继续问，这么好用的 Skill 怎么给 Gemini 装上？**

打开 Antigravity APP，把 Modern Web Guidance 的 GitHub 仓库链接发到对话框里，再让它帮忙安装，Antigravity 会自己完成插件配置和 Skill 注册。

装好之后，你会看到仓库里有两个 Skill。主 Skill 叫 modern-web-guidance，负责现代网页开发规范，常驻上下文只占大约 205 个 Token。另一个叫 chrome-extensions，只占大约 175 个 Token，专门负责 Chrome 扩展开发和上架商店的规范。

![](https://cdn.paicoding.com/stutymore/modern-web-guidance-gemini-skill-03-install-20261201095717-f0748c92.png)

恭喜看到这里的你，成功击败 70% 的学习者了。

**聪明的你可能会继续问，这个 Skill 里面具体都装了些什么？**

它把浏览器这几年陆续推出的新能力，整理成了 277 项现代 Web 特性和 209 个真实开发场景的指南。内容分成六个板块：用户体验板块有视图过渡、入场退场动画。CSS 布局板块有容器查询、subgrid、oklch 色彩空间。性能优化板块有页面预加载、交互响应诊断和长任务拆分。表单与组件板块有锚点定位、popover、弹窗、自动伸缩的输入框和原生校验。无障碍板块有键盘操作，以及屏幕阅读器的状态同步。另外，它还收录了浏览器内置的 AI 接口和 WebMCP 指南，WebMCP 可以把网页上的表单和脚本开放给 Agent 调用。

1.0 版本还新增了一个专门翻新老项目的工具，叫 legacy-scan。它内置了 52 条扫描规则，用来检查语法和依赖，覆盖了大约 20% 有明确旧写法的指南。它能把老代码里过时的写法和多余的兼容补丁找出来，并给出哪些该保留、哪些该删掉的判断标准。

![](https://cdn.paicoding.com/stutymore/modern-web-guidance-gemini-skill-04-catalog-20261201095719-759df336.png)

恭喜看到这里的你，成功击败 90% 的学习者了。

**最后聪明的你还会问，为什么装上它就能把 Gemini 的前端审美拉高一截？**

根本原因在于大模型的训练数据。过去十几年积累的前端教程和开源代码，大多数还是旧写法。所以哪怕模型知道浏览器出了新特性，在没有指南的时候，它还是习惯用一堆多余的 JavaScript 和样式补丁来实现效果。

为了让大模型改掉旧习惯，Google 在这个 Skill 背后做了三套机制。第一套是离线检索，非常节省上下文。Gemini 写前端时，不会把 209 份文档全塞进上下文，而是先调用 search 查目录，只返回 10 条精简摘要，大约 530 个 Token。选好之后，再调用 retrieve 拉取指南。如果指南超过 9.5 KB，会自动保存成临时文件，防止终端输出被截断。为了做到不需要 API Key、没有依赖、在本地就能秒查，团队把原本 23.4M 的本地模型运行时，换成了一张量化的静态词表，这张词表是从 gemini-embedding-001 蒸馏出来的。查询时查表计算向量只要大约 30 微秒，再和 BM25 关键词检索的结果合在一起排序。

第二套是用真实浏览器做评测。官方用完整的网页工程出题，提示词里故意不写具体的 API 名字，再用 Playwright 在浏览器里检查计算样式、DOM 运行状态和无障碍属性。模型不看指南也能写对的内容，团队就从文档里删掉，给文档瘦身。

第三套是浏览器兼容性的把关。每份指南都接入了 Baseline 兼容性数据。已经广泛支持的特性可以放心用；比较新的特性，会自动附上不到 50 行的轻量回退代码。

![](https://cdn.paicoding.com/stutymore/modern-web-guidance-gemini-skill-05-retrieval-20261201095719-f8633bb3.png)

恭喜你升到王者段位了，成功击败 99% 的学习者。

最后简单总结一下。Modern Web Guidance 是一个开源的前端 Skill，写网页时，它会按需拉取经过 Playwright 实测的原生方案。既能让 Gemini 写出的前端在动效、排版和无障碍细节上焕然一新，也能用 legacy-scan 给老项目做一次现代化检查。

这个知识点你学会了吗？想学更多 Agent 硬核知识，记得点赞关注，我是二哥，咱们下期见！

<!-- video-covers:start -->
## 视频封面

![3:4 视频封面](https://cdn.paicoding.com/stutymore/modern-web-guidance-gemini-skill-cover-3x4-20261201095334-d8ea23b2.png)

![16:9 视频封面](https://cdn.paicoding.com/stutymore/modern-web-guidance-gemini-skill-cover-16x9-20261201095334-bcddccd4.png)

![4:3 视频封面](https://cdn.paicoding.com/stutymore/modern-web-guidance-gemini-skill-cover-4x3-20261201095334-128321a3.png)
<!-- video-covers:end -->
