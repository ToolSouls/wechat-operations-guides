<!-- toolsoul-content-id: 27 -->
# 器灵AI 公众号榜单 API 与 Skill 接入：原创爆款、10W+、阅读增长与抖音热榜

器灵AI把公众号榜单、选题对标这些方面的能力，做成了可以直接进行调用的开放API以及Agent Skill。这篇文章对四个接口的调用方式进行了整理，包括公众号原创爆款榜单、公众号10W+文章推荐、公众号阅读增长榜单、抖音每日热门作品榜，另外还附有四个配套Skill的安装和使用说明。

## 功能清单

- 获取公众号原创爆款文章榜单这一操作，可以通过调用 `wechat_original_hits_rank` 这个接口来开展相应的获取工作。
- 获取公众号10W+文章推荐这一事项，可以通过 `wechat_10w_articles` 来开展相应的操作。
- 按照日期来获取公众号阅读增长榜单，可以使用 `wechat_reading_growth_rank` 这个接口。
- 关于查询抖音每日热门作品榜这一事项，可以通过 `douyin_daily_popular_videos` 来开展相应的查询工作。
- 这四个接口都是采用同步返回的方式，在发起一次请求之后就可以直接获取到相应的结果，不需要先把 task_id 保存下来再进行轮询操作。

## 使用步骤

1. 在开展相关准备工作的时候，需要先准备一个 API 密钥，在调用的时候通过请求头 `x-api-key` 将其传递进去。
2. 在完成接口的选择之后，按照该接口所提出的要求，把请求体当中的分类、日期以及分页参数相应地填写上去。
3. 通过发送 POST 请求，可以同步读取响应中所包含的榜单结果。
4. 如果需要在 Agent 中直接进行使用，可以安装相对应的 Skill，并按照内容分类以及日期来对榜单开展相应的查询工作。

## 调用示例

### 公众号原创爆款榜单

```bash
curl -X POST 'https://toolsoul.daniu7.cn/api/v1/open/call/wechat_original_hits_rank' \
  -H 'x-api-key: $QILING_API_KEY' \
  -H 'Content-Type: application/json' \
  -d '{"type": "知识百科", "startDate": "2026-11-29", "endDate": "2026-11-30", "pageNum": 1, "pageSize": 20}'
```

请求体中的 `type` 用于表示内容分类，`startDate` 和 `endDate` 用于指定相应的日期范围，而 `pageNum` 与 `pageSize` 则用于控制分页的相关设置。示例值只是用来演示格式的，实际调用时替换成你需要查询的值即可。这个接口是同步返回结果的，响应中会直接带回榜单结果。

### 公众号10W+文章推荐

```bash
curl -X POST 'https://toolsoul.daniu7.cn/api/v1/open/call/wechat_10w_articles' \
  -H 'x-api-key: $QILING_API_KEY' \
  -H 'Content-Type: application/json' \
  -d '{"type": "知识百科", "startDate": "2026-11-29", "endDate": "2026-11-30", "pageNum": 1, "pageSize": 20}'
```

该接口主要用于获取公众号中阅读量达到10W+的文章推荐内容，在参数结构方面与原创爆款榜单保持一致，同样采取同步返回的方式。

### 公众号阅读增长榜单

```bash
curl -X POST 'https://toolsoul.daniu7.cn/api/v1/open/call/wechat_reading_growth_rank' \
  -H 'x-api-key: $QILING_API_KEY' \
  -H 'Content-Type: application/json' \
  -d '{"rankDate": "2026-11-29", "pageNum": 1, "pageSize": 20}'
```

该接口主要用于按日期来获取公众号阅读增长榜单的相关数据。在请求体当中，通过 `rankDate` 来指定所需要查询的榜单日期，同时借助 `pageNum` 和 `pageSize` 这两个参数来对分页进行相应的控制，查询结果会一并同步返回。

### 抖音每日热门作品榜

```bash
curl -X POST 'https://toolsoul.daniu7.cn/api/v1/open/call/douyin_daily_popular_videos' \
  -H 'x-api-key: $QILING_API_KEY' \
  -H 'Content-Type: application/json' \
  -d '{"type": "二次元", "startTime": "2026-11-29", "endTime": "2026-11-30", "pageNum": 1, "pageSize": 20}'
```

该接口主要用于查询抖音每日热门作品榜的相关数据。在请求体当中，可以通过 `type` 来指定相应的内容分类，同时借助 `startTime` 与 `endTime` 来指定对应的日期范围，查询结果会以同步的方式返回。

## 安装与使用

如果希望能够在 Agent 当中直接进行榜单查询，那么可以安装相应的 Skill。至于具体的安装方式，按照官方提示来操作即可：请依据 SkillHub 官方安装文档，安装对应的 Skill 标识。

### 公众号原创爆款榜

- 这一处的 Skill 标识为：`@org-7zg3iruo/qiling-wechat-original-viral-rank`。
- 这一用途主要在于，按照内容分类以及日期来对公众号原创爆款文章榜单进行查询，并把查看指定分类下的原创爆款、比较某一日期范围内的热门原创文章，做成一个可以直接执行的工作流。
- 当前所处的版本为 1.0.8。
- 这一分类属于内容创作方面的相关类别。

### 公众号10W+文章

- 该 Skill 的标识为：`@org-7zg3iruo/qiling-wechat-10w-plus-articles`
- 该用途在于，按照内容分类和日期来获取公众号 10W+ 阅读文章的推荐，单次跨度控制在不超过 60 天的范围之内，从而把查找指定分类的公众号 10W+ 文章、开展公众号标题和选题对标这项工作，做成一个可以直接执行的工作流。
- 目前所对应的版本为 1.0.8。
- 这一段落可以归类到内容创作这一类别之中。

### 公众号阅读增长榜

- Skill 标识为：`@org-7zg3iruo/qiling-wechat-reading-growth-rank`
- 这一工作流的用途在于，按照日期来获取公众号阅读增长榜单，从而找出近期阅读表现较为突出的文章，并将“查看指定日期的公众号阅读增长榜”以及“研究近期表现突出的文章题目”这两项工作，做成可以直接执行的工作流。
- 当前所处的版本为 1.0.8。
- 分类：内容创作

### 抖音每日热门作品榜

- 该 Skill 的标识为：`@org-7zg3iruo/qiling-douyin-daily-popular-videos`
- 该工作流的用途在于，按照内容分类以及日期范围来查询抖音每日热门作品榜，从而把按分类查看抖音每日热门作品、比较日期范围内的热门视频这两项工作，整合成一个可以直接执行的工作流。
- 当前所处的版本为 1.0.8。
- 这一项分类为 data-analysis。

API 与 Skill 实际上是两条不同的实现路径：API 更适用于自己编写程序、自行掌控调用节奏的场景；Skill 则更适用于在 Agent 中直接以对话方式开展使用。两者所对应的都是同一类榜单场景，因此并没有必要把两个都安装上。

## 注意事项

- 这四个接口在调用时都采用同步返回的方式，也就是说，调用完成之后便可以直接获取到相应的结果，不需要先将 task_id 存储下来，然后再进行轮询查询。
- 请求体示例中所给出的分类、日期以及分页值，主要是用来对格式进行演示的，在实际调用的时候，将其替换成你需要查询的相应值即可。
- 公众号10W+文章推荐所对应的 Skill，在单次查询的跨度上不能超过60天。
- 榜单数据所反映的，其实只是某一个分类在某一时间段内的热门情况，因此并不能直接当作发布建议来使用。至于选题是否符合规范、账号应当如何运营，这些方面还是需要依靠人工来进行相应的判断。
- 如果所关注的是阅读量增长趋势，而非原创爆款分布情况，那么可以通过阅读增长榜单接口来获取相应的数据；如果希望寻找十万加级别的文章推荐，则可以使用公众号10W+文章推荐接口。

## 官方资源

- [公众号原创爆款榜单](https://toolsoul.daniu7.cn/apis?api=wechat_original_hits_rank)
- [公众号10W+文章推荐](https://toolsoul.daniu7.cn/apis?api=wechat_10w_articles) 这一链接所指向的内容，是公众号10W+文章的推荐入口。
- [公众号阅读增长榜单](https://toolsoul.daniu7.cn/apis?api=wechat_reading_growth_rank)
- 关于抖音每日热门作品榜，可以通过以下这个链接进行相应的查看与访问：https://toolsoul.daniu7.cn/apis?api=douyin_daily_popular_videos
- 这里给出的是器灵AI的官方网站链接：

在前期阶段，可以先选择一个榜单场景，通过示例请求把整个格式流程跑通，之后再根据实际需要接入相应的程序，或者安装对应的 Skill。

## 关于器灵AI

器灵AI是面向创作者、运营团队和开发者的 AI 工具与开放接口平台，提供 AI 软件、Skills、开放 API 和实战教程。

产品功能、额度和最新价格以官网当前页面为准。

官网：https://daniu7.cn
