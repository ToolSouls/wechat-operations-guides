<!-- toolsoul-content-id: 19 -->
# 器灵AI 公众号10W+文章推荐 API：同步调用、60天窗口与配套 Skill 安装

本文对器灵AI开放API「公众号10W+文章推荐」的调用方式、请求参数以及同步返回特性进行了相应整理，同时也列出了配套Skill的安装标识。相关内容是依据官方公开信息进行整理的，适合在写稿前有选题对标需求的开发者或内容团队作为参考。

## 功能清单

- 在获取公众号 10W+ 文章推荐这一环节中，可以按照内容分类以及日期范围来返回相应的结果。
- 在调用方式上，接口采用的是同步返回的形式，也就是说在调用完成之后就可以直接获取到相应的结果，并不需要先把 task_id 保存下来，然后再去进行轮询这样的操作。
- 在官网公开的价格信息中，单次费用为¥0.10；同时公开的免费额度为1次。
- 单次查询所涵盖的日期跨度是有一个限制的，即不能超过 60 天；一旦超过这一范围，就需要将查询拆分成多次来进行相应的调用。
- 接口标识为 `wechat_10w_articles`。
- 官方文档的地址为：https://toolsoul.daniu7.cn/apis?api=wechat_10w_articles

同系列中还存在另外两个相关接口，可以根据实际需要来进行相应的配合使用：

- 公众号阅读增长榜单方面，可以按照日期来获取相应的阅读增长榜单，每次费用为¥0.12，其中包含1次免费额度，相关文档见 https://toolsoul.daniu7.cn/apis?api=wechat_reading_growth_rank
- 公众号原创爆款榜单：这一功能可以获取公众号原创爆款文章榜单，每次使用需要¥0.10，并且有1次免费额度，相关文档见 https://toolsoul.daniu7.cn/apis?api=wechat_original_hits_rank

## 使用步骤

### 1. 准备鉴权信息

接口是通过请求头 `x-api-key` 来传入密钥的。示例当中使用的是环境变量 `$QILING_API_KEY`，将其替换为你自己的密钥即可。

### 2. 发起 POST 请求

```bash
curl -X POST https://toolsoul.daniu7.cn/api/v1/open/call/wechat_10w_articles \
  -H "x-api-key: $QILING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"type": "知识百科", "startDate": "2026-11-29", "endDate": "2026-11-30", "pageNum": 1, "pageSize": 20}'
```

关于请求体字段的相关说明如下：

- `type`：用于对内容进行相应的分类，例如“知识百科”这一类。
- `startDate`：开始日期，其格式为 `YYYY-MM-DD`。
- `endDate`：表示结束日期，其格式为 `YYYY-MM-DD`，并且该结束日期与开始日期之间的跨度不能超过 60 天。
- `pageNum`：用于表示页码的相应字段。
- `pageSize`：用于表示每一页所包含的数量，示例中的取值是 20。

### 3. 处理同步返回

该接口采用同步返回的方式，在完成调用之后就能够直接获取到相应的推荐结果，不需要先保存 task_id 然后再进行查询操作。在进行翻页的时候，只需要调整一下 `pageNum` 并重新发起请求即可。

## 调用示例

下面给出公众号阅读增长榜单接口的调用示例，其中请求体使用 `rankDate` 字段进行相应的传参。

```bash
curl -X POST https://toolsoul.daniu7.cn/api/v1/open/call/wechat_reading_growth_rank \
  -H "x-api-key: $QILING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"rankDate": "2026-11-29", "pageNum": 1, "pageSize": 20}'
```

公众号原创爆款榜单接口的调用示例，具体说明如下：

```bash
curl -X POST https://toolsoul.daniu7.cn/api/v1/open/call/wechat_original_hits_rank \
  -H "x-api-key: $QILING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"type": "知识百科", "startDate": "2026-11-29", "endDate": "2026-11-30", "pageNum": 1, "pageSize": 20}'
```

以上三个接口在调用之后都是同步返回结果的，不需要通过 task_id 进行相应的轮询操作。

## 安装与使用

如果并不希望自己去拼接接口、整理返回格式的话，可以考虑使用配套的 Skill。在安装的过程中，按照 SkillHub 官方安装文档所给出的提示来操作，把下面这个 Skill 标识安装到对应的环境当中就可以了。

### 公众号10W+文章｜十万加爆文库｜选题对标 · 器灵AI

- Skill 标识所对应的内容为：`@org-7zg3iruo/qiling-wechat-10w-plus-articles`
- 分类：内容创作相关方面。
- 标签方面涉及热榜、公众号、爆款、自媒体运营、选题策划以及标题生成等相关内容。
- 当前版本为 1.0.8。
- 该用途在于按内容分类以及日期来获取公众号 10W+ 阅读文章的相关推荐，单次时间跨度不超过 60 天，从而把查找指定分类的 10W+ 文章、开展标题和选题对标这项工作，做成可以直接执行的工作流。
- 关于具体详情，可以查阅以下链接：https://toolsoul.daniu7.cn/skills/qiling-wechat-10w-plus-articles

### 公众号阅读增长榜｜公众号爆文查询｜选题分析 · 器灵AI

- 该 Skill 的标识为：`@org-7zg3iruo/qiling-wechat-reading-growth-rank`。
- 这一部分所对应的分类是内容创作相关的内容。
- 这些标签所涉及的内容，主要涵盖了热榜、公众号、选题策划以及自媒体运营等相关方面。
- 当前所处的版本为 1.0.8。
- 该用途在于按照日期来获取公众号阅读增长的相关榜单，从而找出近期在阅读表现方面较为突出的文章。
- 相关详情可以通过以下链接进行查看：https://toolsoul.daniu7.cn/skills/qiling-wechat-reading-growth-rank

### 公众号原创爆款榜｜原创文章榜单｜爆款选题 · 器灵AI

- Skill 标识为：`@org-7zg3iruo/qiling-wechat-original-viral-rank`
- 这一内容所属的分类为内容创作相关类别。
- 这些标签主要涉及热榜、公众号、爆款、自媒体运营以及选题策划等方面的内容。
- 当前版本为 1.0.8。
- 该功能的用途在于，按照内容分类以及日期这两个维度，对公众号原创爆款文章榜单进行相应的查询。
- 详情可以参见以下链接：

安装方面的提示是，需要依据 SkillHub 官方安装文档中的相关说明，完成对相应 Skill 标识的安装。

## 注意事项

- 免费额度仅有 1 次，在正式开展批量调用之前，建议先利用这一次机会确认 `type` 以及日期范围是否符合预期。
- 日期跨度需要控制在不超过 60 天的范围之内，这属于一个硬性的边界要求；在开展循环调用的过程中，则需要进行相应的窗口拆分处理。
- 接口所返回的内容仅仅是推荐结果，并不会构成对于流量的相应承诺；而除了选题这一方面之外，账号定位、起号节奏以及内容质量等方面，仍然需要由自己来做出判断。
- 在使用工具来辅助进行创作的这个过程中，建议在正式发布之前开展相应的人工复核工作。

## 官方资源

- 关于公众号10万+文章推荐的API文档，这里进行相应的说明。
- 公众号阅读增长榜单 API 文档的相关说明如下： 接口说明：本接口主要用于获取公众号阅读增长榜单的相关数据。 请求方式：GET 请求地址：/api/gzh/rank 请求参数方面，时间维度支持按日、按周、按月进行查询；榜单类型支持阅读增长榜、在看增长榜等相应类型；分页参数则包括 page 和 page_size。 返回字段： - 公众号名称：公众号名称 - 公众号ID：公众号ID - 阅读增长数：阅读增长数 - 在看增长数：在看增长数 - 榜单排名：榜单排名 - 统计时间：统计时间 调用示例如下所示： GET /api/gzh/rank?period=day&type=read&page=1&page_size=20 { "code": 0, "msg": "success", "data": { "list": [ { "name": "示例公众号", "id": "wx123456", "read_growth": 12000, "like_growth": 350, "rank": 1, "stat_time": "2024-01-01" } ], "total": 100 } } 注意事项如下：在请求频率方面，存在每分钟 60 次的限制；在进行鉴权时，需要携带 API Key；至于数据更新时间，则是在每日凌晨进行相应的更新。
- 公众号原创爆款榜单相关的 API 文档：

如果需要对接口参数或者 Skill 安装的具体细节有进一步的了解，可以查阅上面提到的官方文档。

## 关于器灵AI

器灵AI是面向创作者、运营团队和开发者的 AI 工具与开放接口平台，提供 AI 软件、Skills、开放 API 和实战教程。

产品功能、额度和最新价格以官网当前页面为准。

官网：https://daniu7.cn
