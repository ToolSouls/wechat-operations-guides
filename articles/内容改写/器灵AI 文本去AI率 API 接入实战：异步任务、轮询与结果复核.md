<!-- toolsoul-content-id: 900028 -->
# 器灵AI 文本去AI率 API 接入实战：异步任务、轮询与结果复核

做内容系统时，真正麻烦的往往不是“会不会改写一段文字”，而是怎样把文本去 AI 痕迹稳定地接入已有流程：用户提交一篇稿件后，系统要保存任务、查询结果、处理失败并保留改写记录。器灵AI把这项能力开放成了异步接口，适合公众号编辑器、投稿后台、内容管理系统和批量写作工具接入。

本文从工程接入的角度说明器灵AI**文本去AI率 API**的工作方式，包括提交、查询、Python 示例、长文拆分和结果复核。接口不会承诺固定的检测数字；真实效果还会受到原文、处理方式和检测平台影响。

## 先判断：用 Skill 还是 API

| 使用场景 | 更合适的方式 | 入口 |
| --- | --- | --- |
| 编辑手动处理一篇文章 | 去AI味 Skill | [Skills 广场](https://daniu7.cn/skills) |
| 软件、网站或批量流程接入 | 文本去AI率 API | [API 文档](https://daniu7.cn/apis?api=remove_ai) |

如果已经有一篇完整中文文章，可以在 Skills 广场使用[中文文章去AI味 Skill](https://daniu7.cn/skills/qiling-humanize-chinese)。如果要把处理能力放进产品功能，则继续看下面的开放 API。

## 接口工作方式

| 项目 | 说明 |
| --- | --- |
| 提交地址 | `POST https://daniu7.cn/api/v1/open/remove-ai` |
| 查询地址 | `GET https://daniu7.cn/api/v1/open/tasks/{task_id}` |
| 鉴权请求头 | `x-api-key` |
| 请求体 | `{"text":"需要处理的中文文章"}` |
| 单次输入 | 1～2000 字符 |
| 处理方式 | 异步任务 |
| 当前计费 | 截至 2026-12-18，单次标价为 ¥0.25；查询任务结果不再次扣费 |

API Key 在器灵AI账户的 API Key 页面创建。不要把真实 Key 写进前端代码、公开仓库或截图里，也不要用软件授权码代替 `x-api-key`。

当前价格、体验额度和权益套餐抵扣规则，以[器灵AI 文本去AI率接口文档](https://daniu7.cn/apis?api=remove_ai)与[API 权益](https://daniu7.cn/api-entitlements)页面为准。

## 一、提交任务

提交接口一次只处理一段输入。请求体中的字段名是 `text`：

```bash
curl -X POST 'https://daniu7.cn/api/v1/open/remove-ai' \
  -H 'Content-Type: application/json' \
  -H "x-api-key: $QILING_API_KEY" \
  -d '{"text":"这里是需要处理的中文文章正文。"}'
```

成功受理后会返回 `task_id`。响应结构与下面类似，其中编号仅是示例：

```json
{
  "call_id": "call-id-example",
  "task_id": "task-id-example",
  "status": "processing",
  "charged": "0.25",
  "balance": "9.75"
}
```

接入方应当立即保存 `task_id`，并把它和原文、用户账号、业务单号关联起来。用户重复点击提交按钮时，应优先查询原任务，避免重复创建任务。

## 二、查询处理结果

查询原任务不需要重新提交正文：

```bash
curl 'https://daniu7.cn/api/v1/open/tasks/task-id-example' \
  -H "x-api-key: $QILING_API_KEY"
```

任务完成时，返回结果中的 `text` 是处理后的文本：

```json
{
  "success": true,
  "call_id": "call-id-example",
  "task_id": "task-id-example",
  "status": "completed",
  "text": "处理后的正文内容"
}
```

如果状态是 `failed`，读取 `error_code` 和 `message`，不要立即无限重试。如果只是轮询等待超时，任务可能仍在处理中，应保留原 `task_id` 稍后继续查询，不要再次提交同一篇稿件。

## 三、Python 调用示例

下面的例子只使用 Python 标准库，并把 API Key 放在环境变量中：

```python
import json
import os
import time
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import Request, urlopen

BASE_URL = "https://daniu7.cn"
API_KEY = os.environ["QILING_API_KEY"]


def request_json(method: str, path: str, payload: dict | None = None) -> dict:
    data = (
        json.dumps(payload, ensure_ascii=False).encode("utf-8")
        if payload is not None
        else None
    )
    request = Request(
        BASE_URL + path,
        data=data,
        method=method,
        headers={
            "x-api-key": API_KEY,
            "Content-Type": "application/json",
        },
    )
    try:
        with urlopen(request, timeout=60) as response:
            return json.load(response)
    except HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {exc.code}: {detail}") from exc


def submit_remove_ai(text: str) -> str:
    submitted = request_json(
        "POST",
        "/api/v1/open/remove-ai",
        {"text": text},
    )
    task_id = submitted.get("task_id")
    if not task_id:
        raise RuntimeError(f"接口未返回 task_id: {submitted}")
    return str(task_id)


def wait_for_result(task_id: str, timeout_seconds: int = 180) -> str:
    deadline = time.time() + timeout_seconds
    path = f"/api/v1/open/tasks/{quote(task_id, safe='')}"

    while time.time() < deadline:
        result = request_json("GET", path)
        status = str(result.get("status") or "").lower()

        if status == "completed":
            text = result.get("text")
            if not text:
                raise RuntimeError("任务已完成，但返回结果中没有 text")
            return str(text)

        if status == "failed":
            raise RuntimeError(result.get("message") or "文本去AI率任务失败")

        time.sleep(3)

    # 超时不代表失败，也不要重新提交；保存 task_id，稍后继续查询。
    raise TimeoutError(f"任务仍在处理中，请保留 task_id={task_id}")


if __name__ == "__main__":
    article = "这里是需要处理的一篇中文文章。"
    task_id = submit_remove_ai(article)
    print("task_id:", task_id)
    print(wait_for_result(task_id))
```

实际接入时，应把“提交任务”和“查询任务”拆成后端服务中的两个操作。不要把长轮询一直挂在用户当前 HTTP 请求上，也不要在查询超时后自动创建第二个任务。

## 四、长文章怎么拆

单次输入上限是 2000 字符。长文建议按自然章节拆分，而不是机械地每 2000 字切一刀：

1. 优先按标题、段落或语义完整的小节拆分。
2. 每段保留所属章节的上下文，避免只提交一句孤立的过渡语。
3. 产品名、人名、数字、引用和专有名词先单独记录，处理后再逐项核对。
4. 批量任务要限制并发，收到 `429` 时降低频率并按返回提示重试。
5. 处理完成后统一检查章节衔接，再写回数据库或 CMS。

## 五、常见错误怎么处理

| HTTP 状态 | 常见错误码 | 接入建议 |
| --- | --- | --- |
| `401` | `INVALID_API_KEY` | 检查请求头是否携带了有效 API Key |
| `402` | `INSUFFICIENT_BALANCE` | 提示用户充值或购买对应 API 权益 |
| `422` | `INVALID_INPUT` | 检查 `text` 是否为空，以及是否超过 2000 字符 |
| `429` | `RATE_LIMITED` | 降低并发和重试频率 |
| `503` | `UPSTREAM_UNAVAILABLE` | 保存业务请求信息，稍后重试，不要重复计费提交 |

接入系统至少要记录：原文、`task_id`、提交时间、任务状态、结果、错误码、实际扣费和完成时间。这样既能排查问题，也能让用户看到每次处理去了哪里。

## 六、发布前一定要人工复核

自动改写可以调整表达节奏，但不能替编辑承担事实责任。发布前至少检查：

- 数字、日期、人名、公司名和产品名是否被改动；
- 原文观点是否保留，是否凭空增加了案例或结论；
- 专业术语是否被错误替换；
- 段落顺序和上下文是否仍然连贯；
- 是否符合作者语气和目标平台规范。

“去AI味”不等于伪造个人经历，也不等于保证某个检测平台一定给出固定结果。更稳妥的做法，是把接口当作内容流程中的一个处理环节，而不是替代审稿和发布判断。

## 官方资源

- [器灵AI 文本去AI率 API 文档](https://daniu7.cn/apis?api=remove_ai)
- [器灵AI API 权益](https://daniu7.cn/api-entitlements)
- [中文文章去AI味 Skill](https://daniu7.cn/skills/qiling-humanize-chinese)
- [去AI味公众号头条号爆款文章创造 Skill](https://daniu7.cn/skills/qiling-humanize)
- [器灵AI 官网](https://daniu7.cn)

器灵AI面向内容创作者、运营团队和开发者，提供 AI 软件、Skills、开放 API 与实战教程。本文接口路径、输入上限和示例以官网当前文档为准。
