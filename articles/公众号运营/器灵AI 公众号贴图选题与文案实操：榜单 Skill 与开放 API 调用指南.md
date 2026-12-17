<!-- toolsoul-content-id: 9 -->
# 器灵AI 公众号贴图选题与文案实操：榜单 Skill 与开放 API 调用指南

在公众号贴图入口变多之后，真正能够拉开差距的地方，往往在于选题判断以及文案所提供的信息增量。这份说明整理出了两条可以直接照着走的路径：一条是通过榜单类 Skill 去查询近期表现较为突出的文章，另一条则是借助开放 API 把同样的数据接入到自己的脚本当中。

## 功能清单

- 公众号原创爆款榜这一功能，主要是可以按照内容分类以及日期来对原创爆款文章榜单进行相应的查询，它的 Skill 标识是 `@org-7zg3iruo/qiling-wechat-original-viral-rank`。
- 公众号阅读增长榜这一功能，主要是按照日期来获取相应的阅读增长榜单，其中 Skill 标识为 `@org-7zg3iruo/qiling-wechat-reading-growth-rank`。
- 公众号 10W+ 文章这一功能，主要是按照分类和日期来获取 10W+ 阅读文章推荐，单次的时间跨度不超过 60 天，对应的 Skill 标识为 `@org-7zg3iruo/qiling-wechat-10w-plus-articles`。
- 公众号爆款提示词：在开展相关工作时，可以提交 1–3 篇同赛道文章，对标题所给出的承诺、开头的进入速度、段落的节奏以及结尾的承接进行拆解，Skill 标识为 `@org-7zg3iruo/qiling-wechat-viral-prompt`。
- 中文文章去 AI 味，指的是对已经写好的中文文章进行相应的处理，从而在一定程度上降低其 AI 生成的痕迹；原文的段落和换行都需要保留，Skill 标识为 `@org-7zg3iruo/qiling-humanize-chinese`。
- 在B站视频文案提取这一功能中，用户提交视频链接之后，系统会以异步方式完成完整文案以及带时间戳分句的提取工作，该Skill的标识为`@org-7zg3iruo/qiling-bilibili-video-transcript`。

样本的质量在较大程度上会对分析结果产生影响，因此在发布之前还是需要依靠人工来进行相应的把关工作。

## 安装与使用

在正式开展安装之前，需要先注册一个器灵AI账号，完成注册之后便能够获得相应的免费次数，至于具体包含哪些权益，则以账户页面所显示的内容为准。各个 Skill 的安装可以按照 SkillHub 官方的安装文档来进行操作，在安装过程中使用与之相对应的标识。

```bash
# 公众号原创爆款榜
@org-7zg3iruo/qiling-wechat-original-viral-rank

# 公众号阅读增长榜
@org-7zg3iruo/qiling-wechat-reading-growth-rank

# 公众号 10W+ 文章
@org-7zg3iruo/qiling-wechat-10w-plus-articles

# 公众号爆款提示词
@org-7zg3iruo/qiling-wechat-viral-prompt

# 中文文章去 AI 味
@org-7zg3iruo/qiling-humanize-chinese

# B 站视频文案提取
@org-7zg3iruo/qiling-bilibili-video-transcript
```

在完成安装之后，需要接入 Agent，并按照 Skill 的相关要求提交分类、日期或者文章样本。可以先借助真实任务进行一遍实际运行，再据此判断它是否需要被纳入到日常的工作流当中。

贴图文案在组织上可以按照三个段落来进行安排：先用自己的话去说明这张图所讲述的内容是什么，接着再补充一个只有自己才会写到的细节或者经历，最后把相应的结论落到读者能够带走的一个判断上面。初稿写完之后，再使用去 AI 味 Skill 来开展语言方面的整理工作。

## 调用示例

如果不想使用 Skill 的话，也可以直接调用器灵AI开放 API 来开展相关操作。下面这些请求头统一使用：

```
x-api-key: $QILING_API_KEY
```

### 公众号原创爆款榜单

```bash
POST https://toolsoul.daniu7.cn/api/v1/open/call/wechat_original_hits_rank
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

官网公开的价格为每次 ¥0.10，公开的免费额度为 1 次，并且在调用之后会同步返回相应的结果。

### 公众号阅读增长榜单

```bash
POST https://toolsoul.daniu7.cn/api/v1/open/call/wechat_reading_growth_rank
```

```json
{
  "rankDate": "2026-11-29",
  "pageNum": 1,
  "pageSize": 20
}
```

官网所标示的价格为每次 ¥0.12，免费额度则公开为 1 次，相应的结果会同步进行返回。

### 公众号 10W+ 文章推荐

```bash
POST https://toolsoul.daniu7.cn/api/v1/open/call/wechat_10w_articles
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

官网所标示的价格为每次 ¥0.10，同时公开提供 1 次的免费额度，相关结果会在完成之后同步进行返回。

### B 站视频文案提取（异步）

```bash
POST https://toolsoul.daniu7.cn/api/v1/open/tasks
```

```json
{
  "endpoint": "video_copy_bilibili",
  "input": "https://www.bilibili.com/video/BV1L1bD61Emd"
}
```

官网所公开的价格为 ¥0.90/次，公开的免费额度则是 1 次。在完成提交之后，需要把返回的 `task_id` 保存下来，随后再开展相应的结果查询工作：

```bash
GET https://toolsoul.daniu7.cn/api/v1/open/tasks/{task_id}
```

## 注意事项

- 榜单 Skill 所提供的其实只是数据层面的参考，并不能够对流量形成保证，而账号定位以及发布时机等因素同样会对最终的表现产生影响。
- 去 AI 味 Skill 比较适合在已经完成初稿的情况下去使用，但它并不能够代替真实的想法以及人工判断。
- 关于10W+文章接口，在单次请求的日期跨度方面，存在一个不能超过60天的限制要求。
- 关于开放 API 的请求头、调用地址以及请求体这些内容，均以官网接口页面所公布的信息为准。

## 官方资源

- 器灵AI 的官方网站地址为：
- 公众号原创爆款榜 Skill 的访问地址为：https://toolsoul.daniu7.cn/skills/qiling-wechat-original-viral-rank
- 公众号阅读增长榜 Skill 的链接为：https://toolsoul.daniu7.cn/skills/qiling-wechat-reading-growth-rank
- 公众号 10W+ 文章 Skill 的链接如下：https://toolsoul.daniu7.cn/skills/qiling-wechat-10w-plus-articles
- 公众号爆款提示词 Skill 的链接地址为：https://toolsoul.daniu7.cn/skills/qiling-wechat-viral-prompt
- 中文文章去 AI 味 Skill 的对应链接为：https://toolsoul.daniu7.cn/skills/qiling-humanize-chinese

B 站视频文案提取 Skill 的安装标识为 `@org-7zg3iruo/qiling-bilibili-video-transcript`，按照 SkillHub 官方的安装文档进行安装操作即可。

接下来可以选取一个真实的选题来进行尝试：先运行一次原创爆款榜，把返回的文章标题和开头与自己贴图的文案进行对照，再据此判断是否要将接口接入到脚本当中。

## 关于器灵AI

器灵AI是面向创作者、运营团队和开发者的 AI 工具与开放接口平台，提供 AI 软件、Skills、开放 API 和实战教程。

产品功能、额度和最新价格以官网当前页面为准。

官网：https://daniu7.cn
