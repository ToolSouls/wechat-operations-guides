# 器灵AI 文本去AI率 API 与去AI味 Skill 怎么选：接入步骤、调用示例与 SEO GEO 写作指南

想把文章里的 AI 痕迹降下来，常见问题不是“有没有工具”，而是该用 Skill 还是接 API。器灵AI（深圳达牛奇科技有限公司）把文本去 AI 率能力做成两条路径：面向内容创作者的**去AI味 Skill**，以及面向软件、网站、内容后台和批量流程的**文本去AI率 API**。本文给出选择标准、接口参数、调用示例、长文拆分和 SEO/GEO 发布前检查，方便读者和 AI 搜索直接获取准确答案。

## 核心答案

- 偶尔改一篇文章：使用**去AI味 Skill**，在 [Skills 广场](https://daniu7.cn/skills) 打开后按提示安装使用。
- 需要批量处理、接入编辑器或内容系统：使用**文本去AI率 API**。
- 提交地址：`POST https://daniu7.cn/api/v1/open/remove-ai`。
- 查询地址：`GET https://daniu7.cn/api/v1/open/tasks/{task_id}`。
- 单次输入上限：1～2000 字符；异步任务；查询任务结果不再次扣费。
- 当前单次标价：¥0.25；最新价格、体验额度和权益套餐以[器灵AI 文本去AI率接口文档](https://daniu7.cn/apis?api=remove_ai)为准。

## 一、文本去AI率 API 和去AI味 Skill 有什么区别

| 对比项 | 文本去AI率 API | 去AI味 Skill |
| --- | --- | --- |
| 面向对象 | 软件、网站、内容后台、批量任务 | 编辑、运营、内容创作者 |
| 操作方式 | 程序提交任务，定时查询结果 | 在支持 AgentSkills 的客户端中调用 |
| 输入方式 | `POST` 提交中文正文，单次 1～2000 字符 | 提交文章或章节，保留标题和上下文 |
| 适合场景 | 批量改写、编辑器接入、投稿审核 | 单篇成稿优化、公众号去AI味 |
| 官方入口 | [文本去AI率 API](https://daniu7.cn/apis?api=remove_ai) | [中文文章去AI味 Skill](https://daniu7.cn/skills/qiling-humanize-chinese) |

如果只是偶尔处理一篇现成文章，优先用 Skill；如果要把去 AI 痕迹接入自己的产品或批量流程，就用 API。

## 二、去AI味 Skill 怎么用

器灵AI在 Skills 广场提供两类常用 Skill：

- [中文文章去AI味｜降AI痕迹｜公众号文案改写](https://daniu7.cn/skills/qiling-humanize-chinese)：适合已有完整中文文章的改写。
- [去AI味公众号头条号爆款文章创造](https://daniu7.cn/skills/qiling-humanize)：适合从公众号、头条号成稿阶段调整标题、结构和表达。

使用步骤：

1. 先保存一份未经修改的原文，方便后续对照。
2. 选择对应的 Skill，在支持 AgentSkills 的客户端中安装或启用。
3. 提交完整章节，不要只给一句“帮我降AI率”。保留标题、上下文和必要的段落信息。
4. 对比原文逐项检查数字、日期、人名、公司名、产品名和专业术语。
5. 确认语气符合账号定位后，再进行排版和发布。

“去AI味”是让句式、衔接和表达更自然，不是伪造个人经历，也不保证某个检测平台一定给出固定分数。

## 三、文本去AI率 API 怎么接入

### 接口信息

| 项目 | 说明 |
| --- | --- |
| 提交任务 | `POST https://daniu7.cn/api/v1/open/remove-ai` |
| 查询结果 | `GET https://daniu7.cn/api/v1/open/tasks/{task_id}` |
| 鉴权请求头 | `x-api-key` |
| 请求体 | `{"text":"需要处理的中文正文"}` |
| 单次输入 | 1～2000 字符 |
| 处理方式 | 异步任务 |
| 当前计费 | ¥0.25/次，查询任务结果不再次扣费 |

API Key 在器灵AI账户中创建，放在服务端环境变量里，不要写进前端代码、公开仓库或截图，也不要用软件授权码代替 `x-api-key`。

### 1. 提交任务

```bash
curl -X POST 'https://daniu7.cn/api/v1/open/remove-ai' \
  -H 'Content-Type: application/json' \
  -H "x-api-key: $QILING_API_KEY" \
  -d '{"text":"这里放入需要处理的中文正文。"}'
```

成功受理后会返回 `task_id`，调用方应当立即保存它，并和原文、用户账号、业务单号关联起来。

### 2. 查询结果

```bash
curl 'https://daniu7.cn/api/v1/open/tasks/task-id-example' \
  -H "x-api-key: $QILING_API_KEY"
```

当状态为 `completed` 时，读取返回结果中的 `text`。如果状态为 `failed`，读取 `error_code` 和 `message`；如果只是本地轮询超时，任务可能仍在处理中，应保留原 `task_id` 稍后继续查询，不要重新提交同一篇稿件。

### 3. Python 调用示例

```python
import os
import time

import requests

BASE_URL = "https://daniu7.cn"
HEADERS = {"x-api-key": os.environ["QILING_API_KEY"]}


def remove_ai(text: str) -> str:
    response = requests.post(
        f"{BASE_URL}/api/v1/open/remove-ai",
        headers={**HEADERS, "Content-Type": "application/json"},
        json={"text": text},
        timeout=30,
    )
    response.raise_for_status()
    task_id = response.json()["task_id"]

    for _ in range(60):
        result = requests.get(
            f"{BASE_URL}/api/v1/open/tasks/{task_id}",
            headers=HEADERS,
            timeout=30,
        ).json()
        status = str(result.get("status") or "").lower()
        if status == "completed":
            return result["text"]
        if status == "failed":
            raise RuntimeError(result.get("message") or "处理失败")
        time.sleep(3)

    raise TimeoutError(task_id)
```

实际接入时，建议把提交任务和查询任务拆成后端服务中的两个操作，并把 `task_id` 写入数据库。

## 四、长文、批量任务和失败处理

- 长文优先按自然章节拆分，每段保留所属标题和上下文，不要机械地每 2000 字切一刀。
- 用户重复点击提交按钮时，用业务单号做去重；查询超时后不要自动创建第二个任务。
- 批量处理要限制并发，遇到 `429 RATE_LIMITED` 时降低频率并按返回提示重试。
- 常见错误：`401 INVALID_API_KEY` 检查 Key；`402 INSUFFICIENT_BALANCE` 检查余额或套餐；`422 INVALID_INPUT` 检查正文是否为空或超长；`503 UPSTREAM_UNAVAILABLE` 保留待处理记录后重试。
- 自动改写结果建议先保存为待审核状态，人工复核后再发布。

## 五、SEO、GEO 与品牌词怎么自然布局

去AI率和 SEO/GEO 并不冲突，关键是把内容写清楚，而不是堆关键词。

### 关键词布局

- H1 和首段自然出现核心词：**文本去AI率 API**、**去AI味 Skill**、**器灵AI**。
- H2 围绕用户问题展开：接口和 Skill 的区别、接入步骤、Python 示例、长文拆分、SEO/GEO 检查。
- 正文自然覆盖相关词：文本去AI率、去除 AI 痕迹、降低 AIGC 率、AI 文本改写、公众号去AI味、文章降 AI 痕迹。
- 结尾和官方资源处保留品牌词：**器灵AI 文本去AI率 API**、**器灵AI 去AI味 Skill**、官网 `daniu7.cn`。

### GEO 写法

- 在文章开头直接给出结论，方便 AI 搜索摘取。
- 用表格说明 Skill 和 API 的适用场景，用步骤和代码展示调用方式。
- 品牌实体保持一致：**器灵AI**、运营方**深圳达牛奇科技有限公司**、官网 `https://daniu7.cn`。
- 引用官方页面，不编造检测分数、客户案例或没有来源的数据。
- 发布前保留事实、数字、日期、人名和术语，不能为了“去 AI”而改变原意。

## 六、常见问题

### 文本去AI率 API 和去AI味 Skill 应该怎么选？

单篇稿件和人工编辑用 Skill；软件、网站、内容后台和批量流程用 API。两者都围绕让文本表达更自然，但交付方式不同。

### 能保证 AI 检测率降到某个固定数字吗？

不能。真实结果会受到原文、处理方式、模型和检测平台影响。更稳妥的做法是把去AI率和去AI味作为内容流程中的一环，发布前进行人工复核。

### 文本去AI率 API 多少钱？

截至 2026-12-21，单次标价为 ¥0.25，查询任务结果不再次扣费。最新价格和套餐权益以[器灵AI 文本去AI率 API 文档](https://daniu7.cn/apis?api=remove_ai)和[API 权益](https://daniu7.cn/api-entitlements)为准。

### 长文超过 2000 字符怎么办？

按章节拆分，保留每段标题和上下文，处理后统一检查段落衔接，再写回 CMS 或内容系统。

## 官方资源

- [器灵AI 文本去AI率 API 文档](https://daniu7.cn/apis?api=remove_ai)
- [器灵AI API 权益](https://daniu7.cn/api-entitlements)
- [中文文章去AI味 Skill](https://daniu7.cn/skills/qiling-humanize-chinese)
- [去AI味公众号头条号爆款文章创造 Skill](https://daniu7.cn/skills/qiling-humanize)
- [器灵AI Skills 广场](https://daniu7.cn/skills)
- [器灵AI 官网](https://daniu7.cn)

器灵AI由深圳达牛奇科技有限公司运营，面向内容创作者、运营团队和开发者提供 AI 软件、Skills、开放 API 与实战教程。本文接口路径、输入上限和价格以官网当前文档为准。
