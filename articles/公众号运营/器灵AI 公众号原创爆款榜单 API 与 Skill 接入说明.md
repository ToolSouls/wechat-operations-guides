<!-- toolsoul-content-id: 15 -->
# 器灵AI 公众号原创爆款榜单 API 与 Skill 接入说明

当公众号的阅读量一直处于上不去的状态时，可以先了解一下这个赛道整体的流量水平究竟如何，再去检查最近的选题有没有踩中热点。器灵AI开放API中的「公众号原创爆款榜单」，能够按照内容分类和日期范围来返回公众号原创爆款文章榜单，用来判断赛道流量和选题方向都是比较合适的。

接口采用的是同步返回的方式，官网公开的价格为 ¥0.10/次，同时公开的免费额度为 1 次。平台也提供了相应的 Skill，能够直接接入到 Agent 工作流当中，这样一来就不需要自己去拼接接口，也不需要自己去整理返回格式。

## 功能清单

- 公众号原创爆款榜单这一块，可以按照内容分类以及日期来查询公众号原创爆款文章榜单，对应的接口标识为 `wechat_original_hits_rank`，并同步返回相应结果。
- 关于公众号10W+文章推荐这一项，如果希望获取相应的推荐内容，可以使用接口标识 `wechat_10w_articles` 来进行调用，该接口为同步返回，每次费用为¥0.10，同时提供公开的免费额度1次。
- 公众号阅读增长榜单方面，可以按照日期来获取相应的公众号阅读增长榜单，其接口标识为 `wechat_reading_growth_rank`，采用同步返回的方式，每次费用为 ¥0.12，同时提供公开免费额度 1 次。
- 爆款提示词生成这一项，在提交1～3篇同类参考文章并选好目标平台之后，系统会自行开展拆解标题、提炼爆款规律的相关工作，进而输出一份带有标题生成模块的完整提示词，同时附带一份专业分析报告；接口标识为`viral_prompt_generate`，支持异步任务查询，费用是每次¥3.90。
- **对应 Skill**：`@org-7zg3iruo/qiling-wechat-original-viral-rank`、`@org-7zg3iruo/qiling-wechat-10w-plus-articles`、`@org-7zg3iruo/qiling-wechat-reading-growth-rank`、`@org-7zg3iruo/qiling-wechat-viral-prompt`，以上这几个 Skill 都归属于 content-creation 分类之下，能够直接接入 Agent 进行相应的使用。

## 使用步骤

### 1. 调用公众号原创爆款榜单 API

接口采用的是同步调用这种方式，在请求头当中需要携带 `x-api-key`。把 `$QILING_API_KEY` 替换为你自己的密钥就可以了。

```bash
curl -X POST https://toolsoul.daniu7.cn/api/v1/open/call/wechat_original_hits_rank \
  -H "x-api-key: $QILING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"type": "知识百科", "startDate": "2026-11-29", "endDate": "2026-11-30", "pageNum": 1, "pageSize": 20}'
```

请求体中的各个字段分别承担相应的作用：其中 `type` 用于表示内容分类，`startDate` 和 `endDate` 用于指定查询的日期范围，`pageNum` 表示页码，`pageSize` 则表示每页的数量。在示例当中，选取的是「知识百科」这一分类、两天的数据，以及第一页 20 条。

在完成同步接口的调用之后，就可以直接获取到相应的结果，不需要对 task_id 进行保存，也不会涉及到轮询相关的处理。

### 2. 调用公众号10W+文章推荐 API

```bash
curl -X POST https://toolsoul.daniu7.cn/api/v1/open/call/wechat_10w_articles \
  -H "x-api-key: $QILING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"type": "知识百科", "startDate": "2026-11-29", "endDate": "2026-11-30", "pageNum": 1, "pageSize": 20}'
```

### 3. 调用公众号阅读增长榜单 API

```bash
curl -X POST https://toolsoul.daniu7.cn/api/v1/open/call/wechat_reading_growth_rank \
  -H "x-api-key: $QILING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"rankDate": "2026-11-29", "pageNum": 1, "pageSize": 20}'
```

### 4. 调用爆款提示词生成（异步任务）

在这一步中，需要先向异步任务地址发送 POST 请求，请求头中仍然带上 `x-api-key: $QILING_API_KEY`，并在请求体里写入 `endpoint` 和 `article_1` 等相关字段：

```bash
curl -X POST https://toolsoul.daniu7.cn/api/v1/open/tasks \
  -H "x-api-key: $QILING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"endpoint": "viral_prompt_generate", "article_1": "在这里粘贴第一篇完整参考文章，正文前保留标题，长度 300～5000 字符。", "options": {"platform": "wechat"}}'
```

在把返回的 task_id 保存下来之后，可以通过 GET 请求来查询相应的结果：

```bash
curl -X GET https://toolsoul.daniu7.cn/api/v1/open/tasks/{task_id} \
  -H "x-api-key: $QILING_API_KEY"
```

## 安装与使用 Skill

四个 Skill 都可以直接接入到 Agent 当中。在安装的时候，按照 SkillHub 官方安装文档来进行相应操作就可以了，各 Skill 的标识如下：

- `@org-7zg3iruo/qiling-wechat-original-viral-rank`：该工具能够按照内容分类以及日期这两个维度，来查询公众号原创爆款文章的榜单，目前的版本为 1.0.8。
- @org-7zg3iruo/qiling-wechat-10w-plus-articles：该工具能够按照内容分类以及日期来获取公众号中阅读量达到 10W+ 的文章推荐，在进行单次查询时，其时间跨度需要控制在不超过 60 天的范围之内，当前版本为 1.0.8。
- @org-7zg3iruo/qiling-wechat-reading-growth-rank：可以按照日期来获取公众号阅读增长榜单，当前版本为 1.0.8。
- `@org-7zg3iruo/qiling-wechat-viral-prompt`：需要提交 1～3 篇同一赛道下的公众号文章，并在此基础上对标题所给出的承诺、开头的进入速度、段落的节奏以及结尾的承接方式开展相应的拆解工作，进而输出一套可供复用的完整写作提示词，版本为 1.0.0。

安装提示：建议依照 SkillHub 官方安装文档，对上述相应的 Skill 标识进行安装。

## 注意事项

- 榜单上的数据所能说明的，只是已经发生的阅读表现情况，并不能够直接推导出账号接下来就一定会出现起量。账号要进入到推荐池当中，是需要一定时间的，通常在一到两周左右，所以与其频繁地去更换方向，不如保持较为稳定的输出。
- 接口采用按次计费的方式，公开的免费额度只有 1 次。在进行批量查询之前，建议先把日期范围和分类确定好，从而避免因为重复调用而把额度浪费掉。
- 在样本选择的过程中，相关判断会受到一定程度的影响：如果仅仅查看一天的数据，所得出的结论就比较容易出现偏差；而将日期范围适当拉长一些，并且再多观察几个分类，那么相应的判断往往会更加稳妥。
- 爆款提示词的生成属于异步任务，在执行过程中需要先把 task_id 保存下来，之后再通过 GET `/api/v1/open/tasks/{task_id}` 这个接口进行查询，而不要把它写成同步轮询的方式。
- 平台方面收录了万稿汇等 AI 写作工具，以用于提升写作效率；实际表达效果会因原文和使用方式的不同而存在差异，发布前建议进行人工复核。

## 官方资源

- 公众号原创爆款榜单接口的详情信息，可以通过以下链接进行查看：https://toolsoul.daniu7.cn/apis?api=wechat_original_hits_rank
- 公众号10W+文章推荐接口的详情，可以查看以下链接：https://toolsoul.daniu7.cn/apis?api=wechat_10w_articles
- 公众号阅读增长榜单接口的相关详情可以通过以下链接进行查看：https://toolsoul.daniu7.cn/apis?api=wechat_reading_growth_rank
- 爆款提示词生成接口的相关详情，可以通过以下链接进行查看：https://toolsoul.daniu7.cn/apis?api=viral_prompt_generate
- 与之相对应的 Skill 页面如下：https://toolsoul.daniu7.cn/skills/qiling-wechat-original-viral-rank

在接下来的过程中，可以先选择一个分类和一个日期范围，借助同步接口开展一次榜单查询，观察返回结构是否与预期相符，再据此决定是否接入周期性任务，或改用相应的 Skill。

## 关于器灵AI

器灵AI是面向创作者、运营团队和开发者的 AI 工具与开放接口平台，提供 AI 软件、Skills、开放 API 和实战教程。

产品功能、额度和最新价格以官网当前页面为准。

官网：https://daniu7.cn
