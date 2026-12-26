<!-- toolsoul-content-id: 47 -->
# 用开放 API 与 Skill 定位公众号发文时段：器灵AI 视频文案提取接入说明

关于公众号究竟在几点发布文章更为合适，这件事其实并没有一个统一的标准答案。相对较为稳妥的做法是，先去观察同赛道账号都在哪些时间点进行发布，以及相应内容的表现情况如何，再借助工具把口播视频转换成文字，从而积累起一批可以进行检索的样本。

这个项目主要会介绍灵AI 开放 API「视频文案提取」的调用方式，以及配套 Skill 的安装和使用方法，从而帮助把“几点发”这件事从依靠感觉去猜，逐步转变成一套可以进行测试的流程。

## 功能清单

- 视频文案提取接口所覆盖的平台数量达到了72个，其中包含快手、抖音、小红书、哔哩哔哩、微信公众号、视频号、知乎、TikTok、YouTube等平台。
- 接口方面会按照不同的平台来对相应的 endpoint 进行区分，例如抖音所对应的是 `video_copy_douyin`，快手对应的是 `video_copy_kuaishou`，视频号对应的是 `video_copy_shipinhao`，而小红书对应的则是 `video_copy_xiaohongshu`。
- 在调用的方式上，采用的是异步任务查询这一形式：在提交任务之后，需要先把 `task_id` 保存下来，随后再通过 `GET /api/v1/open/tasks/{task_id}` 这一接口来获取相应的结果。
- 在官网所公开的价格信息当中，每次的费用为 ¥0.30；同时公开的免费额度为 1 次；单个视频最长可以支持到 20 分钟。
- 配套的 Skill 能够直接接入到 Agent 当中，从而支持公众号榜单的查询以及多平台视频文案的提取等相关操作。

## 使用步骤

### 1. 调用开放 API

接口地址为 `POST https://toolsoul.daniu7.cn/api/v1/open/tasks`，在请求头当中需要携带 `x-api-key: $QILING_API_KEY`。请求体包含两个字段，分别是 `endpoint` 和 `input`，其中 `input` 这个字段是用来传递视频链接的。

抖音示例：

```bash
curl -X POST https://toolsoul.daniu7.cn/api/v1/open/tasks \
  -H "x-api-key: $QILING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"endpoint": "video_copy_douyin", "input": "https://v.douyin.com/pjE9uqFMK68/"}'
```

由于当前给出的内容只有“快手示例：”这几个字，并没有可供改写的正文段落，所以暂时无法开展相应的改写处理。还请您把需要处理的那一段具体文字补充完整，我会按照前面说明的方式，只针对这一段进行改写，并保持原意与事实不变。

```bash
curl -X POST https://toolsoul.daniu7.cn/api/v1/open/tasks \
  -H "x-api-key: $QILING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"endpoint": "video_copy_kuaishou", "input": "https://www.kuaishou.com/short-video/3xabin6qa7k2jn9"}'
```

视频号示例：

```bash
curl -X POST https://toolsoul.daniu7.cn/api/v1/open/tasks \
  -H "x-api-key: $QILING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"endpoint": "video_copy_shipinhao", "input": "https://weixin.qq.com/sph/As0liHeOg6"}'
```

小红书示例：

```bash
curl -X POST https://toolsoul.daniu7.cn/api/v1/open/tasks \
  -H "x-api-key: $QILING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"endpoint": "video_copy_xiaohongshu", "input": "https://www.xiaohongshu.com/explore/6a3c7aa6000000001003e071"}'
```

在完成提交之后，需要把返回的 `task_id` 进行保存，随后再去开展相应的结果查询工作：

```bash
curl -X GET https://toolsoul.daniu7.cn/api/v1/open/tasks/{task_id} \
  -H "x-api-key: $QILING_API_KEY"
```

异步接口在提交之后并不太适合立刻去获取相应的结果，一般建议先把任务号保存到数据库当中，然后再按照自己的节奏来进行轮询。

### 2. 安装与使用 Skill

如果不太想自己去拼接接口以及进行轮询的话，可以直接安装相对应的 Skill。

抖音视频文案提取 Skill 的标识为 `@org-7zg3iruo/qiling-douyin-video-transcript`，其主要用途在于提交抖音视频链接或者分享文本，从而以异步的方式提取完整文案以及带时间戳的分句。关于安装方面的提示：请依据 SkillHub 官方安装文档，完成对 `@org-7zg3iruo/qiling-douyin-video-transcript` 的安装。

其他平台也是同样的道理：

- 快手方面：`@org-7zg3iruo/qiling-kuaishou-video-transcript`
- 视频号：`@org-7zg3iruo/qiling-wechat-channels-transcript`
- 小红书：`@org-7zg3iruo/qiling-xhs-transcript-notes`

在安装方式上，其实是一样的，按照 SkillHub 官方安装文档当中的说明来进行操作就可以了。

至于“几点发”这个问题，实际上还是需要结合公众号那边的相关数据来进行判断。可以安装一个公众号阅读增长榜 Skill，其标识为 `@org-7zg3iruo/qiling-wechat-reading-growth-rank`，按照日期来拉取阅读增长榜单；同时也可以安装公众号原创爆款榜 Skill，标识是 `@org-7zg3iruo/qiling-wechat-original-viral-rank`，依据内容分类和日期来查询原创爆款文章。关于安装方面的提示，同样可以查看 SkillHub 官方安装文档。

一个能够真正落地执行的流程大致是这样的：先借助榜单 Skill 去找出同赛道中近期表现较好的文章和账号，然后再通过视频文案提取接口，把这些账号的口播视频转成文字内容，同时将发布时间以及内容结构记录下来，从中挑选一个时段进行连续一周以上的测试；如果数据表现不理想，就换到下一个时段继续测试，等到找出完读率较为稳定的时段之后，再把它固定下来。

## 调用示例

### 提交任务

```bash
curl -X POST https://toolsoul.daniu7.cn/api/v1/open/tasks \
  -H "x-api-key: $QILING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"endpoint": "video_copy_douyin", "input": "https://v.douyin.com/pjE9uqFMK68/"}'
```

### 查询任务结果

```bash
curl -X GET https://toolsoul.daniu7.cn/api/v1/open/tasks/{task_id} \
  -H "x-api-key: $QILING_API_KEY"
```

在完成提交之后，需要把返回的 `task_id` 相应地保存下来，随后通过上面所提到的查询地址去获取相应的结果。对于异步接口而言，需要按照任务号进行轮询操作，而素材当中并没有给出固定的返回时长。

## 注意事项

- 接口会按照平台来区分相应的 endpoint，如果链接和平台对不上，往往就会出现失败的情况，所以在提交之前需要先确认一下来源。
- 单个视频的时长最长一般控制在20分钟以内，如果内容超出了这个范围，就需要先进行相应的截取处理。
- 异步任务需要把 `task_id` 妥善保存起来，因为一旦丢失了，就没有办法查到相应的结果了。
- 榜单和文案方面的数据，其实只能作为一个参考来看待，并没有办法替代你自己账号所开展的实际测试。毕竟每个账号的粉丝结构都存在差异，在同一个时段发布出去，最终的效果也可能会有比较大的差别。
- 把别人内容提取出来的文案，拿来开展分析和学习方面的工作是没有问题的，但如果直接搬运去进行发布，就会存在相应的风险。

## 官方资源

- 器灵AI 的官方网站地址为：
- 针对视频文案提取接口页（抖音），其对应的访问地址为：https://toolsoul.daniu7.cn/apis?api=video_copy_douyin
- 视频文案提取接口页（快手）的链接为：https://toolsoul.daniu7.cn/apis?api=video_copy_kuaishou
- 视频文案提取接口页（视频号）的访问地址为：https://toolsoul.daniu7.cn/apis?api=video_copy_shipinhao
- 视频文案提取接口页（小红书）对应的访问地址为：https://toolsoul.daniu7.cn/apis?api=video_copy_xiaohongshu
- 公众号阅读增长榜 Skill 的相关链接为：https://toolsoul.daniu7.cn/skills/qiling-wechat-reading-growth-rank
- 公众号原创爆款榜这个 Skill：

## 关于器灵AI

器灵AI是面向创作者、运营团队和开发者的 AI 工具与开放接口平台，提供 AI 软件、Skills、开放 API 和实战教程。

产品功能、额度和最新价格以官网当前页面为准。

官网：https://daniu7.cn
