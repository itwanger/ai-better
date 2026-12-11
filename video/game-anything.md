---
title: 香港大学开源 Game-Anything，一句话让 AI 把知识做成游戏。
---

12 月 6 日，香港大学开源了 Game-Anything，上线不到一周就在 GitHub 拿到了 5700 多个 Star。它的主旨很鲜明，用 AI，把任何想学的东西变成一款互动游戏，做到“寓教于乐，玩中学，学中玩”。

![](https://cdn.paicoding.com/stutymore/game-anything-01-official-demos-20261211082951-50f3d8c8.gif)

Game-Anything 的知识跨度很大，目前覆盖了 10 大领域。包括 AI 与计算机科学、物理与工程、化学与材料科学，还有交通与城市规划、地球科学与环境、生命科学与医学等。知识不再死记硬背，全都写进游戏规则里，真正做到所见即所得。

恭喜看到这里的你，已经成功击败 30% 的学习者。

**那聪明的你一定会问，现在已经有哪些游戏可以玩了？**

首发上线了 16 款游戏，比如学电路的《点亮小镇》，你要给小店接线，撑过晚上的用电高峰，还不能烧断保险丝。学药物代谢的《陈阿姨的药》，你要安排每次吃药的剂量和时间，让血液里的药物浓度稳定在治疗范围内。

想学乐理的可以玩《街头乐队》，给旋律配上正确的和弦。想学汉字结构可以玩《拼出个字》，用形旁和声旁拼出店家要的字。还有学桥梁受力的《信我，桥能过》，以及算准点火时机、在空间站送货的《太空快递》。

![](https://cdn.paicoding.com/stutymore/game-anything-02-launch-catalog-20261211082951-4c501429.png)

恭喜看到这里的你，已经成功击败 50% 的学习者了。

**那聪明的你肯定会继续问，AI 与计算机科学怎么学？**

计算机领域首发的游戏是《大O仓库》，专门讲排序算法。它是一款卡牌游戏，你要指挥仓库机器人给一车车货箱排序，每称一次重量就要耗一格电。每来一车货，先看清货箱是怎么排列的，再用比较次数最少的排序算法，赶在电量耗尽之前把整车货排序好。

碰到几乎排好序的，插入排序最省电。碰到完全倒序的，随机选基准的快排最合适。

货车变大的话，还要考虑空间和查找效率。归并排序需要额外的空地来放货箱，没空地用归并排序是不行的。用二分查找很快就能找到位置，结算时，还会列出理论上最少要比较几次，让你直观感受到 n log n 的时间复杂度。

![](https://cdn.paicoding.com/stutymore/game-anything-03-sorter-gameplay-20261211082951-ad100163.png)

恭喜看到这里的你，成功击败 70% 的学习者了。

**聪明的你可能会继续问，有没有打开就能玩的？**

有，官方上线了一个在线平台 AGX，网址是 agx.cool。刚才提到的 16 款游戏，都放进了 GameHub 大厅，打开浏览器就能玩。

除了游戏大厅，AGX 还有一个 Agent 竞技场。GameHub 是你自己玩游戏学知识，到了竞技场，上场比赛的是你的 Agent。你可以实时看到 Agent 怎么试错、协作，再根据对局结果调整策略、修改算法。像 Expectimax 搜索、博弈论、模仿学习和强化学习这些，都能在竞技场里亲手验证。

![](https://cdn.paicoding.com/stutymore/game-anything-04-gamehub-and-arena-20261211082951-d6257989.png)

**那聪明的你还会继续问，自己怎么把 Game-Anything 用起来？**

直接把 GitHub 仓库发给你的 Agent，比如 Codex、Claude Code、WorkBuddy、Antigravity、DeepSeek Harness 等，说一句“帮我安装”就好了。

在终端执行 ga env，就能通过 Python 的 Gym 接口，让程序按同一套规则反复对局训练。官方用仓库里的示例游戏《市场》做过测试，用最基础的 Q-learning 算法训练，只练 3 局时，在 64 个没见过的测试关卡里胜率是 0%。练到 1536 局后，胜率升到了 89%。

![](https://cdn.paicoding.com/stutymore/game-anything-05-learning-and-training-20261211082951-25b37f32.png)

恭喜看到这里的你，成功击败 90% 的学习者了。

**最后聪明的你还会问，怎么保证 AI 做出来的是一款好游戏？**

Game-Anything 的底层是一套装在 Agent 里的游戏制作框架，包括模拟工作室分工的 Skill、ga 命令行、Agent 接口，以及 GameHub。

如果方案只是带着玩家照着课本走一遍流程，会被评审机制一票否决。通过设计评审后，每款游戏要先定好美术风格，先画出视觉图，再照着它画背景、角色和道具。目前 Codex、Claude Code、Antigravity 和 DeepSeek Harness 都能担任自动评审。

游戏做完后，执行 ga verify 会跑一遍自动验收，规则消融核验会先核对知识点有没有权威出处，再把决定输赢的专业规则删掉，重新跑一遍做对比。

人玩游戏和训练 Agent 之所以能用同一套规则，靠的是一个确定性的模拟引擎，前端和后端共用同一份规则代码。浏览器只负责把画面显示出来，游戏规则可以脱离界面，在后台单独运行。只要输入同一个随机种子和同样的操作，每次算出来的状态和奖励都完全一样。这样一来，人玩过的关卡就能直接拿来做强化学习。

![](https://cdn.paicoding.com/stutymore/game-anything-06-game-verification-20261211082951-02434151.png)

恭喜你升到王者段位了，成功击败 99% 的学习者。

最后简单总结一下。香港大学开源的 Game-Anything，既能让 AI 把知识做成游戏给人玩，也能用同一套规则来训练 Agent。你可以去 AGX 在线试玩 16 款首发游戏，也可以把它装进自己的 Agent，按学、做、玩、反思、改进的方式，做出自己的专属游戏。无文字盲测和规则消融核验，会帮你把关好游戏的质量。

这个知识点你学会了吗？想解锁更多 Agent 硬核知识，点赞关注，我是二哥，咱们下期见！

<!-- video-covers:start -->

## 视频封面

![](https://cdn.paicoding.com/stutymore/game-anything-cover-4x3-20261211093438-0a7fdc27.png)

![](https://cdn.paicoding.com/stutymore/game-anything-cover-3x4-20261211093438-dec09bf5.png)

![](https://cdn.paicoding.com/stutymore/game-anything-cover-16x9-20261211093438-b1da42ba.png)

![](https://cdn.paicoding.com/stutymore/game-anything-cover-logo-4x3-2x-20261211093438-0c575e2d.png)

![](https://cdn.paicoding.com/stutymore/game-anything-cover-logo-3x4-2x-20261211093438-48d42124.png)

<!-- video-covers:end -->
