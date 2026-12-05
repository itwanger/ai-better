---
title: 真能本地跑，千问把 Qwen4-35B-A3B 开源了。
---

你是不是也想在本地部署这样一个大模型？能写代码、能作图、能做视频，还支持百万上下文，还不想花几万块买专业显卡？12 月 4 日，千问正式开源了 Qwen4-35B-A3B。名字里的 35B 是它的参数规模，A3B 的意思是每生成一个 Token，只需要动用 3B 参数，所以运行时的计算量很小。它原生支持文本、图片和视频输入，采用 Apache-2.0 协议，已经在 Hugging Face 和魔搭社区同步上线。

![](https://cdn.paicoding.com/stutymore/qwen4-35b-a3b-01-release-specs-20261205111819-55ed020d.png)

先看它的实战表现。Hugging Face 团队把 Qwen4-35B-A3B 接进了 Pi Agent。团队先让它给一款模型推理速度的工具做介绍动画，模型自己挑中了前端设计和网页动画的 Skill，做出了一段介绍视频。接着，团队丢给它一份文档链接，让它照着官网的风格做 PPT。模型没有直接开干，而是先反问目标受众是谁、内容要多详细，确认面向开发者之后，才交付了一套信息量很足的 PPT。最后一个测试干脆不挂任何 Skill，模型照样从零完成了一段在云层和山间穿行的 3D 飞行画面。

**那聪明的你一定会问，本地怎么把 Qwen4-35B-A3B 跑起来？**

最省事的是 Ollama，先升级到最新版，再执行 `ollama run qwen4:35b-a3b`，就能把模型下载并运行起来。默认下载的是 4-bit 量化版本，也就是把每个参数压缩到 4 位来存，体积在 36G 左右。如果你习惯图形界面，或者电脑内存不太宽裕，可以装开源的 Unsloth Desktop，在软件里搜索 `unsloth/Qwen4-35B-A3B-GGUF`，下载对应的量化版本。它会自动判断你的硬件，帮你配好运行参数。

启动时记得打开内存映射和按需加载，让占空间的大词表留在固态硬盘里，用到时再读取；再打开 llama.cpp 自带的 MTP 多 Token 预测，让模型一次往后多预测几个 Token。实测下来预测深度设为 2 时速度最快。

模型跑起来之后，还有几个参数要留意。Qwen4-35B-A3B 默认开启了 high 档的深度思考，一共支持 xhigh、high、low、off 四档。开启思考和关闭思考时，推荐的参数设置不一样。如果关闭了思考，或者用的是 1-bit、2-bit 这类压缩得很厉害的量化版本，要把 `presence_penalty` 调到 1.5，防止模型反复输出同样的内容。另外，默认配置里的视频分辨率偏低，如果要处理一小时以上的长视频，需要把 `longest_edge` 调大。Mac 用户如果想用苹果的生态，也可以跑 MLX 的 4-bit 版本，体积大约 34G，搭配 oMLX 一样能把词表放到硬盘里。

![](https://cdn.paicoding.com/stutymore/qwen4-35b-a3b-02-local-deployment-20261205111819-c784492c.png)

**那聪明的你肯定会继续问，真能撑起 1M 上下文？**

先看参数构成。35B 是负责主要计算的部分，采用 MoE 混合专家架构。你可以理解成里面有 256 个分工不同的专家，每来一个 Token，模型只挑出其中 8 个来处理，再加上 1 个每次都会参与的共享专家，实际参与计算的只有大约 3B 参数。剩下的 22B 是两个附加模块，20B 是 N-gram 词表，2B 是 MTP 预测头。

这张 N-gram 词表只在模型的第 2 层用到。表里存了 1000 万条常见搭配，每条由两个或三个相邻的 Token 组成，模型每处理一个 Token，只要查表取出 16 行，其中 8 行对应最近两个 Token，另外 8 行对应最近三个 Token，整个过程都不需要显卡做大规模的矩阵运算。在 4-bit 量化版本里，这张词表大约占三成体积。推理时把它留在固态硬盘上按需读取，相当于用硬盘空间换来了更大的模型容量。

能撑起 1M 上下文，靠的是 3 比 1 的混合注意力结构。模型一共 40 层，每 4 层里，前 3 层用 Gated DeltaNet 线性注意力，一边读一边把前文压缩成一份固定大小的记忆，上下文再长，这份记忆也不会变大。第 4 层用 Qwen Sparse Attention 稀疏注意力，先把每 4 个 Token 编成一组，每次只挑出最相关的 512 组，也就是最多 2048 个 Token 做精细计算。这样既保住了长文本的细节，又大幅降低了 KV Cache 的显存占用。KV Cache 是模型为了记住前文存下的缓存，上下文越长，它占的显存越多。层与层之间还多加了 4 条并行的通道来传递信息，每一层都能按需从里面读写，让只动用 3B 参数的模型也能保持推理质量。模型最上层还内置了一个 MTP 预测头，4-bit 下只多占 0.59G，不用另外下载一个小模型来辅助预测，推理时一步就能多预测几个 Token。

![](https://cdn.paicoding.com/stutymore/qwen4-35b-a3b-03-memory-architecture-20261205111820-39293a0f.png)

**聪明的你可能会继续问，普通电脑真跑得动吗？**

按 Unsloth 公布的硬件要求，普通的消费级设备确实能跑。如果你有一张 24G 显存的显卡，比如 RTX 4090，或者一台 24G 统一内存的 Mac，用 4-bit 动态量化版 UD-IQ4_XS 就能跑，总内存占用在 21G 左右。内存只有 18G 的电脑，可以换成 3-bit 量化，再把词表放到固态硬盘，占用能压到 17G 左右。如果显卡只有 16G，比如 RTX 5080，可以选 2-bit 或者 3-bit 量化，再借助缓存机制，让系统内存分担一部分。

再看各设备实测的生成速度。打开 MTP 预测头之后，RTX 5090 写代码的速度从每秒 174.9 个 Token 提升到了 224 个；Mac M5 Max 从每秒 91.2 个 Token 提升到了 118.5 个以上。换到单张 H200 上，用 vLLM 官方镜像并开启 MTP，单个请求每秒能输出约 330 个 Token，64 个请求并发时能稳定在每秒 2660 个 Token。

![](https://cdn.paicoding.com/stutymore/qwen4-35b-a3b-04-hardware-speed-20261205111820-2b09e43d.png)

**最后聪明的你还会问，Qwen4-35B-A3B 的跑分怎么样？**

官方一共公布了 12 项基准测试，全面超过了上一代的 Qwen3.8-27B。用大约三分之一的体量，追平了上一代 125B 的 Qwen3.8-Flash-Next，并在多项任务上反超。

在软件工程 Agent 测试 DeepSWE v1.1 上，它拿到了 61.8 分，比 Qwen3.8-27B 高出近 20 分，也超过了 Qwen3.8-Flash-Next 的 58.7 分。

![](https://cdn.paicoding.com/stutymore/qwen4-35b-a3b-05-official-benchmarks-20261205111820-2b5a3cd7.gif)

这个知识点你学会了吗？想解锁更多 Agent 硬核知识，点赞关注，我是二哥，咱们下期见！

<!-- video-covers:start -->
## 视频封面

### 官方 Logo 风

![4:3 视频封面](https://cdn.paicoding.com/stutymore/qwen4-35b-a3b-cover-4x3-20261205114605-1512621f.png)

![3:4 视频封面](https://cdn.paicoding.com/stutymore/qwen4-35b-a3b-cover-3x4-20261205114605-b92e3c71.png)

### 像素风

![3:4 像素风视频封面](https://cdn.paicoding.com/stutymore/qwen4-35b-a3b-cover-pixel-3x4-20261205115910-315f2fec.png)

![16:9 像素风视频封面](https://cdn.paicoding.com/stutymore/qwen4-35b-a3b-cover-pixel-16x9-20261205115910-6e79ea77.png)

![4:3 像素风视频封面](https://cdn.paicoding.com/stutymore/qwen4-35b-a3b-cover-pixel-4x3-20261205115910-80bbb62d.png)
<!-- video-covers:end -->
