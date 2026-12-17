<!-- toolsoul-content-id: 10 -->
# 器灵AI 图文写作工作流：Skill 安装、榜单 API 与去 AI 味

这是一份面向图文创作者的器灵AI使用说明，在内容上把选题、成稿、去AI味以及发布前复核这几个环节串联成一套可以照着开展的流程。其中介绍了万稿汇以及多个内容创作Skill的安装和使用方式，同时也对公众号榜单和爆款提示词开放API的调用方式进行了说明。以上所有步骤均基于器灵AI公开的产品与接口，在发布之前，还请自行再开展一次人工判断。

## 功能清单

- 万稿汇作为一款多平台内容生产工具，能够覆盖公众号、头条号、百家号以及小红书（贴图）等相关内容场景，从而帮助个人博主、代运营团队和内容创作者开展选题、成稿以及排版方面的工作。其输出主要用于提升写作效率，而实际的表达效果往往会因原文、模型以及使用方式的不同而存在差异，因此在发布之前建议进行人工复核。
- 公众号原创爆款榜 Skill，能够按照内容分类以及日期来开展相应的查询工作，从而获取公众号原创爆款文章的榜单信息。
- 公众号阅读增长榜 Skill 能够按照日期来获取公众号阅读增长榜单，从而帮助你在近期的文章中发现那些阅读表现较为突出的内容。
- 公众号10W+文章 Skill：会依据内容分类和日期，获取公众号里阅读量达到10W+的文章推荐，单次的时间跨度不超过60天。
- 公众号爆款提示词 Skill：在提交 1–3 篇同一赛道公众号文章之后，可以按照公众号这一场景，对标题所做出的承诺、开头的进入速度、段落之间的节奏以及结尾的承接方式开展相应的拆解工作，从而输出一份可供复用的完整写作提示词。
- 中文文章去AI味 Skill：针对已经写好的中文文章，开展相应的工作，把其中AI生成痕迹降低一些，原文的段落和换行都保持不动。
- 这一项去AI味公众号头条号爆款文章创作Skill，主要是面向公众号以及头条号爆款文章的创作场景所打造的一款去AI味改写工具。
- 开放 API 方面，主要包括公众号原创爆款榜单、公众号阅读增长榜单、公众号 10W+ 文章推荐，以及爆款提示词的生成等相关功能。

## 安装与使用

在安装以下这些 Skill 的过程中，都需要按照 SkillHub 官方安装文档的相关要求来开展，并且在安装时使用与之相对应的 Skill 标识。

### 公众号榜单类 Skill

- 关于安装 `@org-7zg3iruo/qiling-wechat-original-viral-rank` 这一事项，其对应的内容为公众号原创爆款榜、原创文章榜单以及爆款选题，所属产品为器灵AI，当前版本是 1.0.8。
- 针对 `@org-7zg3iruo/qiling-wechat-reading-growth-rank` 这个包进行安装操作，该包提供公众号阅读增长榜、公众号爆文查询以及选题分析等功能，属于器灵AI，当前对应的版本为 1.0.8。
- 关于安装 `@org-7zg3iruo/qiling-wechat-10w-plus-articles` 这一事项，其主要涉及公众号10W+文章、十万加爆文库以及选题对标等相关内容，并归属于器灵AI这一产品，当前所对应的版本为 1.0.8。

在完成相应的安装工作之后，便可以较为直接地接入 Agent，进而按照分类和日期来对榜单进行查询。

### 爆款提示词 Skill

- 针对 `@org-7zg3iruo/qiling-wechat-viral-prompt` 的安装，这一工具主要提供公众号爆款提示词、文章结构拆解以及标题生成工作流，归属于器灵AI，当前对应的版本为 1.0.0。
- 在具体使用方式上，提交1–3篇同赛道的公众号文章，便可以获取到经过拆解之后的写作提示词。样本质量会对分析结果产生相应的影响，因此在发布之前仍然需要由人工进行判断。

### 去 AI 味 Skill

- 安装 `@org-7zg3iruo/qiling-humanize-chinese`：中文文章去AI味｜降AI痕迹｜公众号文案改写 · 器灵AI，目前对应的版本是 1.0.9。它较为适合那种已经完成了成稿、并且希望改写之后还能够保留原有结构的情况。
- 安装 `@org-7zg3iruo/qiling-humanize` 这一工具，其作用在于开展去 AI 味以及公众号、头条号爆款文章创作相关的工作，当前版本为 1.0.2。它较为适合用来对公众号、头条号的爆款文章进行去 AI 味方面的改写处理。

两个 Skill 的实际效果，往往会因为原文、模型以及使用方式的不同而存在一定差别。建议在真实任务中先进行一轮测试，观察段落的保留情况以及阅读节奏是否顺畅，然后再决定是否将其纳入日常工作流之中。

## 调用示例

### 公众号原创爆款榜单

接口标识为 `wechat_original_hits_rank`，该标识会随接口调用同步返回。

```http
POST https://toolsoul.daniu7.cn/api/v1/open/call/wechat_original_hits_rank
x-api-key: $QILING_API_KEY
```

```json
{
  "type": "知识百科",
  "startDate": "2026-11-29",
  "endDate": "2026-11-30",
  "pageNum": 1,
  "pageSize": 20
}
```

### 公众号阅读增长榜单

该接口的标识为 `wechat_reading_growth_rank`，会进行同步返回。

```http
POST https://toolsoul.daniu7.cn/api/v1/open/call/wechat_reading_growth_rank
x-api-key: $QILING_API_KEY
```

```json
{
  "rankDate": "2026-11-29",
  "pageNum": 1,
  "pageSize": 20
}
```

### 公众号10W+文章推荐

接口标识为 `wechat_10w_articles`，该接口在调用时会进行同步返回。

```http
POST https://toolsoul.daniu7.cn/api/v1/open/call/wechat_10w_articles
x-api-key: $QILING_API_KEY
```

```json
{
  "type": "知识百科",
  "startDate": "2026-11-29",
  "endDate": "2026-11-30",
  "pageNum": 1,
  "pageSize": 20
}
```

### 爆款提示词生成

接口标识 `viral_prompt_generate` 主要用于对异步任务进行相应的查询操作。

```http
POST https://toolsoul.daniu7.cn/api/v1/open/tasks
x-api-key: $QILING_API_KEY
```

```json
{
  "endpoint": "viral_prompt_generate",
  "article_1": "在这里粘贴第一篇完整参考文章，正文前保留标题，长度 300～3000 字符。",
  "options": {
    "platform": "wechat"
  }
}
```

在完成提交之后，需要把返回的 `task_id` 保存下来，随后再通过下面这个地址来查询相应的结果：

```http
GET /api/v1/open/tasks/{task_id}
```

该接口能够提交1～3篇同类型的参考文章，系统会进行自动拆解，对标题进行分析，提炼出相应的爆款规律，并输出一份包含标题生成模块的完整提示词以及专业分析报告。由于样本质量会对分析结果产生较为直接的影响，因此在选择参考文章时，最好选取同赛道、结构相对完整的内容。

## 注意事项

- 榜单数据在这里主要是用来对话题热度进行相应判断的，至于标题方面，并不建议直接去照搬。
- 对于万稿汇所生成的文章，还是需要进行一次人工复核，特别是配图是否清晰、段落节奏在手机上阅读起来是否顺畅，这两点是需要确认好的。
- 去 AI 味 Skill 在实际使用过程中，并不能够保证一定可以通过平台的检测，而检测结果同样也不应当被当作唯一的发布依据来看待。
- 爆款提示词生成接口采用的是异步调用方式，在提交相关请求之后，需要先把 `task_id` 保存下来，然后再进行相应的查询操作。
- 关于公众号10W+文章推荐接口，在进行单次查询的过程中，其日期跨度是不能超过60天的。

## 官方资源

- 器灵AI的官网地址为：
- 万稿汇：https://toolsoul.daniu7.cn/item/gzh-wgh
- 公众号原创爆款榜 Skill 的访问地址为：https://toolsoul.daniu7.cn/skills/qiling-wechat-original-viral-rank
- 公众号阅读增长榜这个 Skill 的链接地址为：https://toolsoul.daniu7.cn/skills/qiling-wechat-reading-growth-rank
- 公众号10W+文章 Skill 的链接是：https://toolsoul.daniu7.cn/skills/qiling-wechat-10w-plus-articles
- 公众号爆款提示词 Skill 的链接为：https://toolsoul.daniu7.cn/skills/qiling-wechat-viral-prompt

开放 API 文档可以在官网的 API 页面进行查看，在调用的时候需要使用 `x-api-key` 请求头。

## 下一步

从上面这些 Skill 当中，挑选一个与当前选题最为接近的榜单接口，先利用公开免费额度实际执行一次查询操作，把返回结构确认清楚，再将其接入到日常工作流当中。

## 关于器灵AI

器灵AI是面向创作者、运营团队和开发者的 AI 工具与开放接口平台，提供 AI 软件、Skills、开放 API 和实战教程。

产品功能、额度和最新价格以官网当前页面为准。

官网：https://daniu7.cn
