<!-- toolsoul-content-id: 40 -->
# 器灵AI 开放 API 与 Skill 接入指南：公众号爆款数据、抖音飙升榜查询

本仓库主要介绍的是如何调用器灵AI所提供的开放API以及配套的Skill，从而获取到公众号10W+文章推荐、公众号阅读增长榜单、公众号原创爆款榜单和抖音每日点赞飙升榜等相关数据，用于内容选题和赛道判断方面的工作。所有接口均为同步返回，请求头通过 `x-api-key` 传入密钥。

## 功能清单

- 公众号十万加文章推荐方面，可以按照内容分类以及日期范围来进行相应的获取工作，从而得到十万加文章的推荐。
- 公众号阅读增长榜单这一功能，能够按照日期来对公众号阅读增长榜单进行相应的查询。
- 公众号原创爆款榜单这一功能，能够按照内容分类以及日期来进行相应的获取，从而得到公众号原创爆款文章的榜单信息。
- 抖音每日点赞飙升榜这一功能，能够按照内容分类以及日期来对抖音每日点赞飙升作品榜进行查询。
- 配套的 Skill 方面，可以把上面这个查询封装成一个能够直接接入 Agent 的工作流，这样一来就不需要自己去拼接接口，也不需要再对返回格式进行整理。

## 调用示例

以下这些示例都是通过 `POST` 请求来进行的，在请求发出之后会同步返回相应的结果，不需要先把 `task_id` 保存下来再去进行轮询查询。

### 公众号 10W+ 文章推荐

接口标识为：`wechat_10w_articles`。

```bash
curl -X POST https://toolsoul.daniu7.cn/api/v1/open/call/wechat_10w_articles \
  -H "x-api-key: $QILING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"type": "知识百科", "startDate": "2026-11-29", "endDate": "2026-11-30", "pageNum": 1, "pageSize": 20}'
```

### 公众号阅读增长榜单

接口标识为：`wechat_reading_growth_rank`

```bash
curl -X POST https://toolsoul.daniu7.cn/api/v1/open/call/wechat_reading_growth_rank \
  -H "x-api-key: $QILING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"rankDate": "2026-11-29", "pageNum": 1, "pageSize": 20}'
```

### 公众号原创爆款榜单

接口标识为：`wechat_original_hits_rank`。

```bash
curl -X POST https://toolsoul.daniu7.cn/api/v1/open/call/wechat_original_hits_rank \
  -H "x-api-key: $QILING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"type": "知识百科", "startDate": "2026-11-29", "endDate": "2026-11-30", "pageNum": 1, "pageSize": 20}'
```

### 抖音每日点赞飙升榜

接口标识为：`douyin_daily_like_surge`

```bash
curl -X POST https://toolsoul.daniu7.cn/api/v1/open/call/douyin_daily_like_surge \
  -H "x-api-key: $QILING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"type": "全部", "startTime": "2026-11-29", "pageNum": 1, "pageSize": 20}'
```

## 安装与使用

配套的 Skill 能够直接接入 Agent，并按照内容分类和日期来执行相应的查询操作。在进行安装的时候，可以参照 SkillHub 的官方安装文档，使用对应的 Skill 标识来完成相关操作。

- 公众号 10W+ 文章｜十万加爆文库｜选题对标：`@org-7zg3iruo/qiling-wechat-10w-plus-articles`，单次跨度需要控制在 60 天以内。
- 公众号阅读增长榜、公众号爆文查询以及选题分析相关功能，可参考 `@org-7zg3iruo/qiling-wechat-reading-growth-rank` 进行了解。
- 公众号原创爆款榜｜原创文章榜单｜爆款选题：`@org-7zg3iruo/qiling-wechat-original-viral-rank`。
- 抖音每日点赞飙升榜以及抖音日榜相关的短视频选题：`@org-7zg3iruo/qiling-douyin-daily-like-surge`。

安装提示：建议依据 SkillHub 官方安装文档的相关说明，对上面标注了对应标识的 Skill 进行安装。

## 注意事项

- 接口所返回的内容通常是公开榜单或者推荐样本，这些内容并不代表某个特定账号的推荐结果，同时也不能够用来对阅读量进行相应的预测。
- 在设置日期范围的时候，尽量不要把它卡得过窄，分类名称也尽可能贴近实际内容所指向的方向，这样一来，最终产出的结果在参考价值上才不会显得不足。
- 爆款标题只能作为对标的参考，不宜直接照搬。
- 在使用 Skill 开展公众号 10W+ 文章的查询工作时，单次查询所覆盖的跨度范围不能超过 60 天。
- 各个接口在返回方式上都是同步的，调用完成之后便能够直接获取到相应的结果，不需要再开展轮询相关的工作。

## 官方资源

- 这里推荐一篇公众号 10W+ 文章，链接如下：[公众号 10W+ 文章推荐](https://toolsoul.daniu7.cn/apis?api=wechat_10w_articles)
- [公众号阅读增长榜单](https://toolsoul.daniu7.cn/apis?api=wechat_reading_growth_rank)
- [公众号原创爆款榜单](https://toolsoul.daniu7.cn/apis?api=wechat_original_hits_rank)
- [抖音每日点赞飙升榜](https://toolsoul.daniu7.cn/apis?api=douyin_daily_like_surge)这一项，主要是用来查看抖音平台上每日点赞量出现较为明显上升的相关榜单内容。
- 这里是器灵AI的官方网站链接：

可以根据实际的选题需求情况，选择直接进行 API 的调用，或者通过安装 Skill 的方式来接入 Agent。

## 关于器灵AI

器灵AI是面向创作者、运营团队和开发者的 AI 工具与开放接口平台，提供 AI 软件、Skills、开放 API 和实战教程。

产品功能、额度和最新价格以官网当前页面为准。

官网：https://daniu7.cn
