<!-- toolsoul-content-id: 22 -->
# 器灵AI 公众号10W+文章推荐 API：接入方式、Skill 安装与调用示例

本文主要面向公众号选题以及爆款对标这两类场景，对相关的开放接口进行说明。在内容上整理了接口地址、鉴权方式、请求体示例、异步任务查询方式，以及对应 Skill 的安装和使用入口。

## 功能清单

- 这里提供公众号10W+文章的推荐功能：能够按照内容分类以及日期来获取10W+阅读量的文章推荐，并同步返回相应的结果。
- 公众号阅读增长榜单方面，可以按照日期来获取相应的阅读增长榜单，并在获取的同时进行同步返回。
- 公众号原创爆款榜单方面，可以按照内容分类以及日期来获取相应的原创爆款文章榜单，并同步进行返回。
- 针对文本进行去AI率处理，也就是对文本开展自然表达层面的润色工作，同时以异步任务的方式进行查询，并返回相应的 task_id。
- 相对应的 Skill 可以在 Agent 环境当中，按照 Skill 标识来进行安装和使用。

## 使用步骤

### 1. 准备鉴权

在开展所有开放 API 调用的过程中，都需要在请求头当中携带相应的 `x-api-key`。

```bash
-H "x-api-key: $QILING_API_KEY"
```

### 2. 调用公众号10W+文章推荐

接口地址为：`POST https://toolsoul.daniu7.cn/api/v1/open/call/wechat_10w_articles`

```bash
curl -X POST https://toolsoul.daniu7.cn/api/v1/open/call/wechat_10w_articles \
  -H "x-api-key: $QILING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"type": "知识百科", "startDate": "2026-11-29", "endDate": "2026-11-30", "pageNum": 1, "pageSize": 20}'
```

该接口在调用之后是同步返回结果的，也就是说调用完成后可以直接获取到相应的结果。单次查询所涉及的日期跨度不能超过60天，如果出现超过这一范围的情况，就需要将其拆分成多次查询来分别进行处理。

### 3. 调用公众号阅读增长榜单

接口地址为：`POST https://toolsoul.daniu7.cn/api/v1/open/call/wechat_reading_growth_rank`

```bash
curl -X POST https://toolsoul.daniu7.cn/api/v1/open/call/wechat_reading_growth_rank \
  -H "x-api-key: $QILING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"rankDate": "2026-11-29", "pageNum": 1, "pageSize": 20}'
```

### 4. 调用公众号原创爆款榜单

接口地址为：`POST https://toolsoul.daniu7.cn/api/v1/open/call/wechat_original_hits_rank`

```bash
curl -X POST https://toolsoul.daniu7.cn/api/v1/open/call/wechat_original_hits_rank \
  -H "x-api-key: $QILING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"type": "知识百科", "startDate": "2026-11-29", "endDate": "2026-11-30", "pageNum": 1, "pageSize": 20}'
```

### 5. 调用文本去AI率

接口地址为：`POST https://toolsoul.daniu7.cn/api/v1/open/remove-ai`

```bash
curl -X POST https://toolsoul.daniu7.cn/api/v1/open/remove-ai \
  -H "x-api-key: $QILING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"text": "请将这段文字改写得更自然：人工智能正在改变我们的工作方式。"}'
```

该接口主要用于异步任务的查询工作。在完成调用之后，需要将返回的 task_id 进行保存，后续可以通过 `GET /api/v1/open/tasks/{task_id}` 来查询相应的结果。

```bash
curl -X GET https://toolsoul.daniu7.cn/api/v1/open/tasks/{task_id} \
  -H "x-api-key: $QILING_API_KEY"
```

## 安装与使用

在 Agent 环境当中，可以开展对应 Skill 的安装工作。在正式安装之前，建议先查阅一下 SkillHub 官方的安装文档，然后再依据下面列出的 Skill 标识来进行相应的安装操作。

- 公众号上那些阅读量达到10W+的文章，可以参照 `@org-7zg3iruo/qiling-wechat-10w-plus-articles` 这个内容来源来进行相应的查看。
- 公众号阅读增长榜方面，涉及的是 `@org-7zg3iruo/qiling-wechat-reading-growth-rank` 这一项内容。
- 公众号原创爆款榜的相关内容为：`@org-7zg3iruo/qiling-wechat-original-viral-rank`
- 关于中文文章去AI味这一事项，可以关注到 `@org-7zg3iruo/qiling-humanize-chinese` 这一相关内容。

安装提示示例：

> 请按照 SkillHub 官方提供的安装文档，对 @org-7zg3iruo/qiling-wechat-10w-plus-articles 进行相应的安装操作。

关于各个 Skill 当前所处的版本以及相应的分类情况，具体如下：

- `@org-7zg3iruo/qiling-wechat-10w-plus-articles` 这一项，目前对应的版本是 1.0.8，在分类上归属于 content-creation 这一个类别。
- `@org-7zg3iruo/qiling-wechat-reading-growth-rank` 这个项目当前的版本为 1.0.8，在分类上属于 content-creation。
- `@org-7zg3iruo/qiling-wechat-original-viral-rank`：其版本为 1.0.8，所属分类是 content-creation。
- `@org-7zg3iruo/qiling-humanize-chinese` 这个包，目前的版本是 1.0.9，在分类上属于 content-creation。

## 注意事项

- 公众号10W+文章的推荐功能在进行单次查询时，所允许的日期跨度不能超过60天，一旦超过了这个范围，就需要拆分开来进行查询。
- 公众号10W+文章推荐、公众号阅读增长榜单以及公众号原创爆款榜单这三项内容都是同步返回的，不需要再进行轮询操作。
- 文本去AI率的查询过程属于异步任务查询，需要先对 task_id 进行保存，然后再通过 `GET /api/v1/open/tasks/{task_id}` 开展相应的查询工作。
- 关于文本去AI率的实际效果，需要结合原文内容、所使用的模型以及具体的使用方式等多个方面来综合判断，而检测结果本身只能作为一个参考依据来看待。
- 接口所返回的内容主要包括推荐结果以及榜单数据，这些并不构成对于阅读量的相关承诺，因此在发布之前，还是需要由人工对内容是否符合规范进行相应的复核。

## 官方资源

- 这里推荐一个公众号10W+文章相关的链接，地址为：https://toolsoul.daniu7.cn/apis?api=wechat_10w_articles
- [公众号阅读增长榜单](https://toolsoul.daniu7.cn/apis?api=wechat_reading_growth_rank)
- 这里提供一个公众号原创爆款榜单的链接：https://toolsoul.daniu7.cn/apis?api=wechat_original_hits_rank
- [文本去AI率](https://toolsoul.daniu7.cn/apis?api=remove_ai)
- 这里提供一个与公众号10W+文章相关的Skill链接：https://toolsoul.daniu7.cn/skills/qiling-wechat-10w-plus-articles
- 【第 1 轮处理】 这里提供一个中文文章去 AI 味 Skill 的链接：

如果希望进一步了解多平台成稿与排版方面的相关内容，可以去看一下导航中所收录的万稿汇。

## 关于器灵AI

器灵AI是面向创作者、运营团队和开发者的 AI 工具与开放接口平台，提供 AI 软件、Skills、开放 API 和实战教程。

产品功能、额度和最新价格以官网当前页面为准。

官网：https://daniu7.cn
