<!-- toolsoul-content-id: 8 -->
# 器灵AI 头条自媒体 AI 写作工作流：Skill 安装与开放 API 调用说明

本仓库主要说明的是，如何把器灵AI的内容工具串联成一条可执行的头条号图文生产流程，其中会涉及找选题、生成初稿、降低AI痕迹以及发布前检查等环节。文中所涉及的产品名称、Skill标识、接口地址和价格，均来自官方公开信息，可以直接进行核对。

## 功能清单

- 万稿汇是一款多平台内容生产工具，能够覆盖公众号、头条号、百家号以及小红书（贴图）等相应内容场景，适合个人博主、代运营团队和内容创作者用来生成文章初稿。
- 公众号爆款提示词 Skill 这一项，可以通过提交 1～3 篇同赛道的文章来开展相应的拆解工作，具体包括对标题所承诺的内容、开头进入的速度、段落的节奏以及结尾的承接方式进行分析，进而输出可供复用的写作提示词。
- **中文文章去AI味 Skill**：这个工具能够帮助已有的中文文章降低AI生成痕迹，同时保留原文的段落和换行。
- **过朱雀率·人性化写作 Skill**：主要面向公众号、头条号、小说以及网文等写作场景，开展人性化改写方面的工作，在这一过程中不会对原文的结构和寓意进行改动。
- 小红书相关的 Skill，在日常使用过程中主要是每天开展选题寻找、查看七日热榜以及进行爆款洞察等相关工作，其应用场景主要集中在内容选题和复盘这两个方面。
- **开放 API**：小红书爆款笔记洞察、七日爆款笔记以及每日爆款笔记榜单这几个接口属于同步接口；而爆款提示词生成这一项则是以异步任务接口的形式来提供的。

## 使用步骤

### 1. 用万稿汇生成初稿

在头条号当中，可以从文章库里挑选出当天或者最近几天的爆款文章，按照领域进行相应的筛选，然后再生成参考内容。有两个设置是需要特别留意的，分别是文章字数以及去除AI痕迹。生成出来的内容会包含标题、排版和配图，全文可以直接进行复制。

按照官方的说法，生成出来的文章在阅读上会显得比较自然，没有明显的人工智能痕迹，相关内容也能够通过相应的检测。不过在正式发布之前，还是建议由人工把标题、事实以及段落节奏再检查一遍。

### 2. 用公众号爆款提示词 Skill 拆解选题

需要提交1～3篇同赛道的公众号文章，并按照公众号的场景，对标题所做出的承诺、开头进入的速度、段落之间的节奏以及结尾的承接方式开展相应的拆解分析，在此基础上再输出一套可供复用的完整写作提示词。样本质量会对分析结果产生相应的影响，因此在发布之前仍然需要由人工进行判断。

### 3. 用去 AI 味 Skill 降低机器感

将初稿交由中文文章去AI味 Skill 来进行相应处理。在降低AI生成痕迹的过程中，它会保留原文的段落和换行，主要对表达方式做出调整，而不会对结构进行重写。在处理完成之后通读一遍，确认没有改变原意。

如果确实需要对头条号进行更为明确的人性化改写处理，那么可以借助朱雀率·人性化写作 Skill 来开展相应的操作。

### 4. 发布前人工检查

- 标题是否足够具体，以及是否兑现了文章开头所给出的承诺；
- 在事实和数据方面是否准确，特别是涉及人物、时间以及地点这些方面的内容；
- 段落是否适合在手机上进行阅读，需要避免出现大段内容堆叠的情况。

## 安装示例

以下所涉及的 Skill，均是依据 SkillHub 官方安装文档来开展相应的安装工作，在安装的过程中使用与之对应的 Skill 标识。

### 中文文章去AI味 Skill

```bash
# 安装 Skill 标识
@org-7zg3iruo/qiling-humanize-chinese
```

这一条的分类为 content-creation，当前版本是 1.0.9，所带的标签包括内容改写、文本去AI率、AI写作以及营销文案。

### 过朱雀率·人性化写作 Skill

```bash
# 安装 Skill 标识
@org-7zg3iruo/zhuque-human
```

该内容所归属的分类为 content-creation，当前版本为 1.0.0，所带标签包括内容改写、文本去AI率以及AI写作。

### 公众号爆款提示词 Skill

```bash
# 安装 Skill 标识
@org-7zg3iruo/qiling-wechat-viral-prompt
```

该内容所属的分类为 content-creation，当前版本是 1.0.0，其标签包括公众号、写作技巧、文章写作、营销文案以及标题生成。

### 小红书爆款洞察 Skill

```bash
# 安装 Skill 标识
@org-7zg3iruo/qiling-xhs-viral-insights-dashboard
```

该内容的分类为 data-analysis，当前版本是 1.2.0，所附标签包括数据洞察、指标监控以及小红书。

### 小红书周报生成器 Skill

```bash
# 安装 Skill 标识
@org-7zg3iruo/qiling-xhs-weekly-report
```

这一项的归类为 content-creation，当前版本是 1.2.0，所涉及的标签包括自媒体运营、选题策划以及小红书。

### 小红书每日选题工作流 Skill

```bash
# 安装 Skill 标识
@org-7zg3iruo/qiling-xhs-daily-digest
```

分类为 content-creation；当前版本是 1.2.0；相关标签包括自媒体运营、选题策划以及小红书。

## 调用示例

### 同步接口：小红书爆款笔记洞察

该接口的用途在于查询小红书爆款笔记的相关洞察数据，其调用方式为同步返回结果。

```bash
curl -X POST https://toolsoul.daniu7.cn/api/v1/open/call/xhs_viral_notes_insight \
  -H "x-api-key: $QILING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "AIGC创业", "startDate": "2026-11-01", "endDate": "2026-11-30"}'
```

### 同步接口：小红书七日爆款笔记

该接口的主要用途在于查询小红书上七日内较为热门的笔记内容，在调用方式上则采取同步返回的形式。

```bash
curl -X POST https://toolsoul.daniu7.cn/api/v1/open/call/xhs_weekly_viral_notes \
  -H "x-api-key: $QILING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"rankDate": "2026-11-29", "category": "综合全部", "pageNum": 1, "pageSize": 20}'
```

### 同步接口：小红书每日爆款笔记榜单

该接口的用途在于查询小红书每日爆款笔记榜单，调用方式为同步返回结果。

```bash
curl -X POST https://toolsoul.daniu7.cn/api/v1/open/call/xhs_daily_viral_notes \
  -H "x-api-key: $QILING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"rankDate": "2026-11-29", "category": "综合全部", "pageNum": 1, "pageSize": 20}'
```

### 异步接口：爆款提示词生成

接口用途方面，可以分别提交1～3篇同类参考文章，并选择相应的目标平台，系统会自动对标题进行拆解，提炼出爆款规律，进而输出带有标题生成模块的完整提示词以及专业分析报告。调用方式为异步任务查询。

提交任务这一环节，可以理解为把相应的任务内容进行提交处理。

```bash
curl -X POST https://toolsoul.daniu7.cn/api/v1/open/tasks \
  -H "x-api-key: $QILING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "endpoint": "viral_prompt_generate",
    "article_1": "在这里粘贴第一篇完整参考文章，正文前保留标题，长度 300～3000 字符。",
    "options": {
      "platform": "wechat"
    }
  }'
```

在保存好返回的 task_id 之后，再开展查询结果的相关操作：

```bash
curl -X GET https://toolsoul.daniu7.cn/api/v1/open/tasks/{task_id} \
  -H "x-api-key: $QILING_API_KEY"
```

## 注意事项

- 万稿汇生成的内容，在目前来看还只是初稿，在正式发布之前，还是需要人工再过一遍的，标题、事实以及段落节奏这些方面都要进行检查，从而避免出现跟账号定位对不上的情况，或者是在细节上出现一些错误。
- 去 AI 味 Skill 会保留原文的段落以及换行，对表达方式做出相应调整，而不会对整体结构进行重写；在处理完成之后，仍然需要通读一遍，以确认原本的意思没有发生改变。
- 小红书相关的 Skill 主要是面向小红书的内容场景来进行使用的。如果是开展头条号写作相关的工作，则可以优先考虑使用万稿汇、公众号爆款提示词 Skill 以及去 AI 味 Skill。
- 样本质量会较为直接地影响到公众号爆款提示词 Skill 的分析结果，因此在发布之前，还是需要依靠人工来进行相应的把关工作。
- 接口价格以及免费额度方面，以官网公开信息为准：小红书爆款笔记洞察、小红书七日爆款笔记、小红书每日爆款笔记榜单均为 ¥0.12/次，公开免费额度为 1 次；爆款提示词生成为 ¥3.90/次，调用方式为异步任务查询。

## 官方资源

- 器灵AI的官方网站为：https://toolsoul.daniu7.cn
- 万稿汇的相关链接可以参见：https://toolsoul.daniu7.cn/item/gzh-wgh
- 中文文章去AI味 Skill 的链接是 https://toolsoul.daniu7.cn/skills/qiling-humanize-chinese
- 过朱雀率·人性化写作 Skill，其对应的链接地址为：https://toolsoul.daniu7.cn/skills/zhuque-human
- 公众号爆款提示词 Skill 的链接为：https://toolsoul.daniu7.cn/skills/qiling-wechat-viral-prompt
- 开放 API 列表可以通过以下链接进行查看：https://toolsoul.daniu7.cn/apis?api=viral_prompt_generate

建议可以先参考上面的安装示例，把对应的 Skill 接入进来，在借助真实任务将其跑通之后，再去考虑是否要把开放 API 纳入到日常流程当中。

## 关于器灵AI

器灵AI是面向创作者、运营团队和开发者的 AI 工具与开放接口平台，提供 AI 软件、Skills、开放 API 和实战教程。

产品功能、额度和最新价格以官网当前页面为准。

官网：
