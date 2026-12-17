<!-- toolsoul-content-id: 12 -->
# 器灵AI 爆款提示词生成 API 与 Skill 接入说明：异步任务、榜单接口与安装方式

这个仓库所说明的，是如何借助器灵AI开放API来提交1～3篇同类参考文章，并按照目标平台对标题进行拆解、对爆款规律加以提炼，从而获得带有标题生成模块的完整提示词以及专业分析报告。接口方面采用的是异步任务查询方式，同时也提供了一个可以接入Agent的Skill。

## 功能清单

- 在爆款提示词的生成过程中，提交1～3篇同类的参考文章，并选定相应的目标平台之后，就能够输出带有标题生成模块的完整提示词以及专业分析报告。
- 异步任务在提交完成之后会返回一个 `task_id`，后续可以通过相应的查询接口来获取该任务的处理状态以及最终的结果。
- 公众号榜单接口方面，阅读增长榜单、原创爆款榜单以及10W+文章推荐，这些内容都可以作为选题样本的来源。
- 配套的 Skill，例如公众号爆款提示词、抖音视频文案提取、公众号榜单查询等，可以直接接入到 Agent 的工作流当中进行使用。

## 使用步骤

### 1. 提交爆款提示词生成任务

关于调用地址这一项，具体内容如下：

```
POST https://toolsoul.daniu7.cn/api/v1/open/tasks
```

请求头：

```
x-api-key: $QILING_API_KEY
```

这里给出一个请求体示例：

```json
{
  "endpoint": "viral_prompt_generate",
  "article_1": "在这里粘贴第一篇完整参考文章，正文前保留标题，长度 300～3000 字符。",
  "options": {
    "platform": "wechat"
  }
}
```

在完成提交之后，需要把返回的 `task_id` 进行相应的保存。

### 2. 查询异步结果

```
GET https://toolsoul.daniu7.cn/api/v1/open/tasks/{task_id}
```

在请求头当中，同样也包含了相应的内容：

```
x-api-key: $QILING_API_KEY
```

在任务尚未完成的情况下，可以返回处理中的状态；而在任务已经完成之后，则返回生成好的提示词以及相应的分析报告。

### 3. 调用榜单接口获取参考样本

公众号阅读增长相关的榜单情况如下：

```
POST https://toolsoul.daniu7.cn/api/v1/open/call/wechat_reading_growth_rank
```

请求头：

```
x-api-key: $QILING_API_KEY
```

请求体的相关示例内容如下：

```json
{"rankDate": "2026-11-29", "pageNum": 1, "pageSize": 20}
```

公众号原创爆款榜单这一内容，在此阶段进行相应的呈现。

```
POST https://toolsoul.daniu7.cn/api/v1/open/call/wechat_original_hits_rank
```

请求头部分：

```
x-api-key: $QILING_API_KEY
```

请求体的一个示例情况。

```json
{"type": "知识百科", "startDate": "2026-11-29", "endDate": "2026-11-30", "pageNum": 1, "pageSize": 20}
```

公众号上阅读量达到10W+的文章推荐：

```
POST https://toolsoul.daniu7.cn/api/v1/open/call/wechat_10w_articles
```

请求头：

```
x-api-key: $QILING_API_KEY
```

这里给出一个请求体示例：

```json
{"type": "知识百科", "startDate": "2026-11-29", "endDate": "2026-11-30", "pageNum": 1, "pageSize": 20}
```

## 安装与使用

### 公众号爆款提示词 Skill

Skill 标识：

```
@org-7zg3iruo/qiling-wechat-viral-prompt
```

关于安装方面，建议按照 SkillHub 官方安装文档的相关步骤，来对 `@org-7zg3iruo/qiling-wechat-viral-prompt` 进行相应的安装操作。

用途方面：提交 1～3 篇同赛道的公众号文章，围绕公众号这一场景，对标题承诺、开头进入速度、段落节奏以及结尾承接这几个方面进行拆解，最后输出一套可复用的完整写作提示词。适合公众号运营、品牌栏目和长文作者使用。样本质量会直接影响分析结果，因此在发布之前仍然需要人工进行判断。

### 抖音视频文案提取 Skill

Skill 标识方面：

```
@org-7zg3iruo/qiling-douyin-video-transcript
```

安装提示方面，需要按照 SkillHub 官方安装文档的相关要求，对 `@org-7zg3iruo/qiling-douyin-video-transcript` 进行安装。

该功能的用途在于提交抖音视频链接或者分享文本，通过异步的方式提取出完整的文案内容，以及带有时间戳的分句信息。

### 公众号阅读增长榜 Skill

Skill 标识：

```
@org-7zg3iruo/qiling-wechat-reading-growth-rank
```

安装方面的提示是，需要按照 SkillHub 官方所提供的安装文档，来安装 `@org-7zg3iruo/qiling-wechat-reading-growth-rank` 这个包。

该工具的用途在于按照日期来获取公众号阅读增长方面的榜单，从而找出近期在阅读表现上较为突出的文章。

### 公众号原创爆款榜 Skill

Skill 的相应标识为：

```
@org-7zg3iruo/qiling-wechat-original-viral-rank
```

安装提示方面，需要依据 SkillHub 的官方安装文档，来开展 `@org-7zg3iruo/qiling-wechat-original-viral-rank` 的安装工作。

该工具的用途在于，按照内容分类以及日期，对公众号原创爆款文章榜单进行查询。

### 公众号10W+文章 Skill

Skill 标识：

```
@org-7zg3iruo/qiling-wechat-10w-plus-articles
```

安装提示：建议按照 SkillHub 官方安装文档的说明，安装 `@org-7zg3iruo/qiling-wechat-10w-plus-articles`。

该用途在于，按照内容分类以及日期来获取公众号 10W+ 阅读文章的推荐，单次时间跨度不超过 60 天。

## 调用示例

### 爆款提示词生成（异步）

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

### 查询异步任务

```bash
curl -X GET https://toolsoul.daniu7.cn/api/v1/open/tasks/{task_id} \
  -H "x-api-key: $QILING_API_KEY"
```

### 榜单接口（同步）

```bash
curl -X POST https://toolsoul.daniu7.cn/api/v1/open/call/wechat_reading_growth_rank \
  -H "x-api-key: $QILING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"rankDate": "2026-11-29", "pageNum": 1, "pageSize": 20}'
```

```bash
curl -X POST https://toolsoul.daniu7.cn/api/v1/open/call/wechat_original_hits_rank \
  -H "x-api-key: $QILING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"type": "知识百科", "startDate": "2026-11-29", "endDate": "2026-11-30", "pageNum": 1, "pageSize": 20}'
```

```bash
curl -X POST https://toolsoul.daniu7.cn/api/v1/open/call/wechat_10w_articles \
  -H "x-api-key: $QILING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"type": "知识百科", "startDate": "2026-11-29", "endDate": "2026-11-30", "pageNum": 1, "pageSize": 20}'
```

## 注意事项

- 在提交之前，需要先对单篇参考文章的长度进行相应检查，其长度要求大致在300到3000字符的范围之内。
- 在开展相关提交工作时，可以一次提交1～3篇参考文章，较为建议选择同一赛道、同一平台的文章。
- 爆款提示词生成接口属于异步任务类型，在完成调用之后，需要把 `task_id` 保存下来，随后再主动去查询相应的结果。
- 官网所公开的价格情况如下：爆款提示词生成的价格为 ¥3.90/次；公众号阅读增长榜单的价格为 ¥0.12/次，同时公开提供 1 次的免费额度；公众号原创爆款榜单的价格为 ¥0.10/次，同样公开提供 1 次的免费额度；公众号10W+文章推荐的价格为 ¥0.10/次，也公开提供 1 次的免费额度。具体的计费情况以账户页面所显示的内容为准。
- 榜单接口采用的是同步返回的方式；而公众号10W+文章的推荐，在单次日期跨度上不能超过60天。
- 样本质量会在一定程度上对分析结果产生影响，因此在相关内容生成之后、正式发布之前，需要开展相应的人工判断工作。

## 官方资源

- 这里提供一个用于生成爆款提示词的 API 接口链接：https://toolsoul.daniu7.cn/apis?api=viral_prompt_generate
- 在公众号阅读增长榜单 API 这一项上，可以通过相应的链接进行查看和访问。
- [公众号原创爆款榜单 API](https://toolsoul.daniu7.cn/apis?api=wechat_original_hits_rank) 这一接口可在相关场景中用于获取相应的榜单数据。
- 这里提供的是公众号10W+文章推荐API的链接。
- 这里提供一个公众号爆款提示词 Skill 的相关链接：https://toolsoul.daniu7.cn/skills/qiling-wechat-viral-prompt

建议可以先借助榜单接口，把近期同一赛道中表现较为突出的文章筛选出来，从中挑出 1～3 篇，提交给爆款提示词生成接口进行相应的拆解，之后再把这些返回的提示词应用到日常的写作流程当中。

## 关于器灵AI

器灵AI是面向创作者、运营团队和开发者的 AI 工具与开放接口平台，提供 AI 软件、Skills、开放 API 和实战教程。

产品功能、额度和最新价格以官网当前页面为准。

官网：https://daniu7.cn
