<!-- toolsoul-content-id: 44 -->
# 器灵AI 公众号10W+文章推荐 API 接入指南：用爆款数据验证换领域方向

在公众号更换领域之前，可以先了解一下目标分类在最近一段时间内是否有出现过10W+的文章。器灵AI开放API所提供的「公众号10W+文章推荐」功能，能够按照内容分类以及日期范围来返回相应的爆款文章推荐，并且是同步响应的，较为适合在正式动手之前开展一次方向层面的验证工作。

本仓库的风格文档对该接口的调用方式、请求体字段、配套 Skill 的安装方法，以及换领域流程中的使用建议进行了相应整理。

## 功能清单

- 在按内容分类以及日期范围进行获取的基础上，开展公众号10W+文章推荐的相关工作。
- 在同步返回的情况下，不需要对 task_id 进行保存，也不需要开展轮询相关操作。
- 在这一过程中，鉴权环节主要依据请求头中所包含的 `x-api-key` 来进行相应的判断。
- 配套的 Skill 能够较为直接地接入到 Agent 的工作流当中。
- 可以将其与公众号原创爆款榜单、阅读增长榜单进行相应的交叉验证。

## 调用示例

接口标识方面，相应的内容为 `wechat_10w_articles`。
调用方式为POST，采用同步返回的方式。官网公开的价格是每次¥0.10。公开提供的免费额度为1次。

```bash
curl -X POST https://toolsoul.daniu7.cn/api/v1/open/call/wechat_10w_articles \
  -H "x-api-key: $QILING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"type": "知识百科", "startDate": "2026-11-29", "endDate": "2026-11-30", "pageNum": 1, "pageSize": 20}'
```

请求体当中的字段：

- `type`：用于进行内容分类的相应标识。
- `startDate` / `endDate`：用于表示相应的日期范围。
- `pageNum`：所对应的页码信息
- `pageSize`：指的是每一页所对应的数量。

只需要将 `$QILING_API_KEY` 替换为你自己的密钥即可。接口详情页可以在这里查看：[公众号10W+文章推荐](https://toolsoul.daniu7.cn/apis?api=wechat_10w_articles)。

### 交叉验证接口

公众号原创爆款榜单的相关情况如下：

```bash
curl -X POST https://toolsoul.daniu7.cn/api/v1/open/call/wechat_original_hits_rank \
  -H "x-api-key: $QILING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"type": "知识百科", "startDate": "2026-11-29", "endDate": "2026-11-30", "pageNum": 1, "pageSize": 20}'
```

关于公众号阅读增长榜单的相关情况：

```bash
curl -X POST https://toolsoul.daniu7.cn/api/v1/open/call/wechat_reading_growth_rank \
  -H "x-api-key: $QILING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"rankDate": "2026-11-29", "pageNum": 1, "pageSize": 20}'
```

抖音每日热门作品榜，这一榜单可以作为跨平台方面的参考。

```bash
curl -X POST https://toolsoul.daniu7.cn/api/v1/open/call/douyin_daily_popular_videos \
  -H "x-api-key: $QILING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"type": "二次元", "startTime": "2026-11-29", "endTime": "2026-11-30", "pageNum": 1, "pageSize": 20}'
```

## 安装与使用

相应的 Skill 标识以及安装方式如下所示。在安装方面，需要提示的是，请依据 SkillHub 官方安装文档，开展对应 Skill 的安装工作。

- `@org-7zg3iruo/qiling-wechat-10w-plus-articles`：可以按照内容分类和日期来获取公众号 10W+ 阅读文章的推荐内容，单次查询所覆盖的日期跨度不超过 60 天。
- `@org-7zg3iruo/qiling-wechat-original-viral-rank`：这一功能主要是按照内容分类以及日期这两个维度，来查询公众号原创爆款文章的榜单情况。
- `@org-7zg3iruo/qiling-wechat-reading-growth-rank`：可以按照日期来获取公众号阅读增长相关的榜单信息。
- `@org-7zg3iruo/qiling-douyin-daily-popular-videos` 这个包可以按照内容分类以及日期范围，来对抖音每日热门作品榜进行相应的查询。

在 Skill 详情页这一部分，

- 这一链接指向的是公众号十万加爆文库这一工具平台，主要用于开展选题对标相关的参考工作。
- 这是第 1 轮处理。 公众号原创爆款榜，是一个用于查看原创文章榜单、了解爆款选题的工具页面，链接地址为（https://toolsoul.daniu7.cn/skills/qiling-wechat-original-viral-rank）
- 这是第 1 轮处理。 公众号阅读增长榜、公众号爆文查询以及选题分析，可以通过以下链接进行查看：https://toolsoul.daniu7.cn/skills/qiling-wechat-reading-growth-rank

## 换领域流程建议

1. 可以尝试列出两到三个候选领域，在准备方向上尽量不要只局限于一个。
2. 针对每一个候选分类，进行 `wechat_10w_articles` 的调用操作，日期范围选择近期这一时间段，从而查看 10W+ 文章在数量以及选题分布方面的相关情况。
3. 在确定好相应的方向之后，可以以3～5天作为一个观察窗口来开展发布工作，尽量不要因为一两天没有数据就再次更换方向。
4. 如果在好几个领域都没有什么起色，可以去看一看旧领域的文章是不是被慢推流重新推荐了，如果有必要的话，就转回垂直更新。
5. 当高粉账号开始发布新领域内容的时候，可以把群发功能关闭掉，这样一来，原有的粉丝群体就不会对新作品的推荐人群产生相应的干扰。

## 注意事项

- 免费额度目前只有 1 次，因此建议先基于真实的目标分类对返回结构进行验证，再进一步决定是否开展批量调用。
- 在确定日期范围的时候，不建议把时间跨度拉得过长，而在考虑更换领域的过程中，主要需要关注的是最近一段时间的热度情况。
- 接口所返回的内容是文章推荐数据，并不能作为账号诊断结论来看待，同时也无法代替文章在发布之后所获得的真实反馈。
- 在 Skill 的使用过程中，单次日期跨度不能超过 60 天，这种限制与直接调用接口时按需传入日期范围的做法存在一定差异。
- 对于旧的作品而言，如果其中并不包含营销类的内容，通常是不需要进行删除操作的，同样也不需要将其设置为隐藏状态。

## 官方资源

- 公众号10W+文章推荐的相关API
- 这里提供公众号原创爆款榜单 API 的访问链接：https://toolsoul.daniu7.cn/apis?api=wechat_original_hits_rank
- 这里提供一个用于公众号阅读增长榜单的 API 接口，可通过以下链接进行访问：[公众号阅读增长榜单 API](https://toolsoul.daniu7.cn/apis?api=wechat_reading_growth_rank)。
- 抖音每日热门作品榜相关的 API 接口
- 器灵AI的官方网站

接下来的一步，是利用免费额度实际发起一次目标分类请求，并对返回的字段进行核对，在此基础上再考虑是否将其纳入日常的选题流程之中。

## 关于器灵AI

器灵AI是面向创作者、运营团队和开发者的 AI 工具与开放接口平台，提供 AI 软件、Skills、开放 API 和实战教程。

产品功能、额度和最新价格以官网当前页面为准。

官网：https://daniu7.cn
