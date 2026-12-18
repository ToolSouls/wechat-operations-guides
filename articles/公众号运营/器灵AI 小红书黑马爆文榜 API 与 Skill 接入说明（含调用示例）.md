<!-- toolsoul-content-id: 16 -->
# 器灵AI 小红书黑马爆文榜 API 与 Skill 接入说明（含调用示例）

本仓库主要介绍如何借助器灵AI开放 API 来开展小红书黑马爆文榜的查询工作，同时也会对如何安装配套 Skill 进行说明，从而能够在 Agent 当中完成相对应的查询操作。该接口会同步返回相应的结果，并且按照次数进行计费，官网所公开的价格是 ¥0.10/次，另外也提供 1 次免费额度。

## 功能清单

- 小红书黑马爆文榜接口，主要是用来查询指定日期以及分类下的榜单内容，并且在查询的同时同步返回相应的结果，该接口的标识为 `xhs_dark_horse_notes`。
- 配套的 Skill：`@org-7zg3iruo/qiling-xhs-dark-horse-report`，主要是用来查询小红薯上低粉账号的黑马爆文，查询得到的结果可以继续交由 Agent 去开展总结、拆解以及创作相关的工作。
- 在相关异步接口方面，爆款提示词生成功能支持提交 1～3 篇同类参考文章，并在选择目标平台之后输出完整的提示词与分析报告，同时可以通过 `task_id` 来查询相应的结果。
- 公众号榜单接口方面，公众号阅读增长榜单与公众号原创爆款榜单在返回时是同步进行的。

## 使用步骤

### 1. 获取 API Key

在器灵AI账户当中获取相应的API Key，之后在请求头 `x-api-key` 中将其传入。示例中所使用的是环境变量 `$QILING_API_KEY`。

### 2. 调用小红书黑马爆文榜接口

在请求方式上使用 POST，结果会同步返回，因此不需要对 `task_id` 进行保存。

```bash
curl -X POST "https://toolsoul.daniu7.cn/api/v1/open/call/xhs_dark_horse_notes" \
  -H "x-api-key: $QILING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"category": "综合全部", "rankDate": "2026-11-29", "pageNum": 1, "pageSize": 20}'
```

请求体中所包含的字段信息如下：

- `category`：用于表示榜单的分类，比如说“综合全部”这一类。
- `rankDate`：指榜单日期，其中的示例 `2026-11-29` 仅用于格式示意。
- `pageNum` 和 `pageSize` 这两个参数是用于分页操作的，在这里所举的例子是第 1 页、每页 20 条的情况。

### 3. 查询公众号榜单（可选）

公众号阅读增长榜单这一块的内容如下：

```bash
curl -X POST "https://toolsoul.daniu7.cn/api/v1/open/call/wechat_reading_growth_rank" \
  -H "x-api-key: $QILING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"rankDate": "2026-11-29", "pageNum": 1, "pageSize": 20}'
```

公众号原创爆款榜单这一部分的内容如下：

```bash
curl -X POST "https://toolsoul.daniu7.cn/api/v1/open/call/wechat_original_hits_rank" \
  -H "x-api-key: $QILING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"type": "知识百科", "startDate": "2026-11-29", "endDate": "2026-11-30", "pageNum": 1, "pageSize": 20}'
```

### 4. 调用爆款提示词生成接口（异步）

提交任务这一环节，主要是把相应的任务内容进行提交。

```bash
curl -X POST "https://toolsoul.daniu7.cn/api/v1/open/tasks" \
  -H "x-api-key: $QILING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"endpoint": "viral_prompt_generate", "article_1": "在这里粘贴第一篇完整参考文章，正文前保留标题，长度 300～5000 字符。", "options": {"platform": "wechat"}}'
```

需要把返回的 `task_id` 保存下来，之后再依据这个 `task_id` 去查询相应的结果。

```bash
curl -X GET "https://toolsoul.daniu7.cn/api/v1/open/tasks/{task_id}" \
  -H "x-api-key: $QILING_API_KEY"
```

该接口在官网所公开的价格为 ¥3.90/次，其属于异步任务查询接口，在使用过程中需要注意不要将其与同步接口相混淆。

## 安装与使用：配套 Skill

在支持 Skill 的 Agent 环境当中，可以依照 SkillHub 官方安装文档所给出的步骤，对下面这些 Skill 进行相应的安装操作：

- `@org-7zg3iruo/qiling-xhs-dark-horse-report`：这个工具主要用于查询小红薯上低粉账号的黑马爆文情况，其分类为 data-analysis，版本是 1.2.0。
- `@org-7zg3iruo/qiling-humanize-chinese`：用于对已有的中文文章开展相应的去除AI味处理工作，在过程中保留原文的段落以及换行，其分类为 content-creation，版本是 1.0.9。
- `@org-7zg3iruo/qiling-wechat-viral-prompt`：需要提交 1～3 篇同赛道的公众号文章，围绕标题所承诺的内容、开头的节奏安排以及结尾的承接方式开展相应的拆解工作，并在此基础上输出可供复用的写作提示词，版本为 1.0.0。
- @org-7zg3iruo/qiling-wechat-reading-growth-rank：该工具可以按照日期来获取公众号阅读增长榜单，当前版本为 1.0.8。
- @org-7zg3iruo/qiling-wechat-original-viral-rank 这个包支持按照内容分类和日期来查询公众号原创爆款文章榜单，当前版本为 1.0.8。

在安装完成之后，可以直接在 Agent 中发起相应的查询操作，无需自行进行接口的拼接，也不需要去整理返回的格式。

## 注意事项

- 榜单数据在选题阶段仅作为相应的参考依据，而在正式发布之前，仍然需要人工对相关事实、口径以及表达进行核对。
- 在按次计费的情况下，建议先利用免费额度对请求格式和返回结构进行相应的验证，然后再考虑开展批量调用。
- `rankDate` 表示的是单个日期，查询时会按照天来进行；示例中的日期仅仅是用来示意格式，在实际调用的过程中，将其替换成所需要的日期即可。
- 异步接口需要先对 `task_id` 进行保存，之后再进行轮询查询的相关操作；而同步接口则可以直接对响应内容进行读取。
- 样本自身的质量会在一定程度上影响最终的分析结果，而 Skill 所输出的内容，仍然需要由人来进行相应的判断。

## 官方资源

- 小红书黑马爆文榜接口的相关详情可以通过以下链接进行查看：https://toolsoul.daniu7.cn/apis?api=xhs_dark_horse_notes
- 关于爆款提示词生成接口的详细信息，可以查看以下链接：https://toolsoul.daniu7.cn/apis?api=viral_prompt_generate
- 公众号阅读增长榜单接口的相关详情，可以通过以下链接进行查看：https://toolsoul.daniu7.cn/apis?api=wechat_reading_growth_rank
- 公众号原创爆款榜单接口的详细情况，可以通过以下链接进行查看：https://toolsoul.daniu7.cn/apis?api=wechat_original_hits_rank

如果需要对接口参数以及返回字段进行进一步了解，可以查看前面所提到的官方接口详情页。

## 关于器灵AI

器灵AI是面向创作者、运营团队和开发者的 AI 工具与开放接口平台，提供 AI 软件、Skills、开放 API 和实战教程。

产品功能、额度和最新价格以官网当前页面为准。

官网：https://daniu7.cn
