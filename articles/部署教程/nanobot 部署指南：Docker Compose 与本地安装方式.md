<!-- toolsoul-content-id: 23 -->
# nanobot 部署指南：Docker Compose 与本地安装方式

nanobot 是由 HKUDS 开源的一个轻量级个人 AI 代理工作区，在使用的过程中支持通过浏览器 WebUI、终端 TUI 以及多种聊天应用来进行访问，其核心则是一个较为轻量的 Python 网关。仓库资料中所给出的部署方式包括安装脚本、uv、pip 以及源码安装，此外还提供了 Docker Compose 和 Render 等自托管方面的线索。本文仅对公开仓库中明确写出来的命令和配置进行整理，对于没有写明的部分，则会标注为“官方仓库当前资料未说明”。

## 功能清单

- 浏览器 WebUI、终端 TUI 以及聊天应用这几类入口的接入工作 浏览器 WebUI、终端 TUI 和聊天应用这三条接入路径，各自有着相应的适用场景。WebUI 较为适合那些需要图形界面的用户，打开浏览器就可以直接使用，操作起来也比较直观；TUI 则面向习惯使用终端的人群，在命令行里直接运行，整体较为轻量，并且不依赖图形环境；聊天应用则是把入口放到了日常使用的 IM 工具当中，随手就能够调起来。这三者在底层可以共用同一套能力，区别主要在于交互形态以及接入方式上。
- 关于并行会话、模型预设以及 MCP 支持这几个方面
- 面向自托管的场景，采用 MIT 协议。
- 这一使用场景需要 Python 3.11 及以上版本，并且还需要具备以下条件之一：云端模型服务、OAuth 订阅或者本地模型服务器。

## 使用步骤

### 方式一：使用安装脚本

1. 在 macOS 和 Linux 系统上，可以通过仓库中的 `scripts/install.sh` 来完成相应的安装操作。仓库 README 里所给出的原始命令，是借助远程脚本地址来进行执行的，本文不会直接复制那个远程地址，需要前往官方仓库的 `scripts/install.sh` 获取脚本，之后再按照仓库中的说明进行执行。
2. 在 Windows PowerShell 环境下，可以使用仓库中的 `scripts/install.ps1` 这个安装脚本进行安装。该脚本同样需要从官方仓库获取，之后再按照仓库中的说明来运行。
3. 在仓库的 README 当中，还提供了 dry-run 这种预览方式，可以先通过它来查看安装脚本大致会执行哪些操作；至于具体的命令，则以官方仓库 `scripts/install.sh` 和 `scripts/install.ps1` 里面的相关说明为准。

### 方式二：使用 uv 或 pip

1. 在相关的使用过程中，可以借助 uv 来开展相应的操作：

```bash
uv tool install nanobot-ai
nanobot webui
```

2. 在虚拟环境中使用 pip 进行相应操作：

```bash
python -m pip install nanobot-ai
nanobot webui
```

### 方式三：从源码安装

1. 在完成克隆仓库的相关操作之后，进入对应的目录。

```bash
git clone https://github.com/HKUDS/nanobot.git
cd nanobot
```

2. 创建虚拟环境，并完成相应的激活操作。

```bash
python3 -m venv .venv
source .venv/bin/activate   # Windows PowerShell: .venv\Scripts\Activate.ps1
```

3. 在可编辑模式之下完成 WebUI 的安装并进行启动。

```bash
python -m pip install -e .
nanobot webui
```

### 方式四：Docker Compose 自托管

在 README 的 Deploy 部分当中，Docker Compose 被列为自托管方式之一，同时指向了 `docs/deployment.md#docker-compose` 这一位置。仓库根目录下存在 `docker-compose.yml` 以及 `docker-compose.bwrap.yml` 这两个文件。不过，在给定资料里面并没有给出 Compose 的具体启动命令、端口映射、环境变量或者数据卷方面的说明，因此本文不会对这些内容进行补充或编造。在执行之前，请直接查看仓库中的 `docker-compose.yml` 和 `docs/deployment.md` 的 Docker Compose 章节，并且以仓库的最新内容为准。

### 配置说明

在完成安装之后，README 的 Quick Start 部分建议在 WebUI 当中打开 **Settings → Models** 来添加模型预设，其中可以选择的包括 OpenRouter、Anthropic、OpenAI、Gemini、DeepSeek、Codex/Copilot OAuth，或者是本地的 Ollama/vLLM/LM Studio。在选好工作区文件夹之后，就可以进行发送消息的相关操作了。

仓库相关的资料并没有在 README 中列出一份统一的环境变量清单，也没有给出默认端口或者配置文件路径，这些内容需要去查阅 `docs/configuration.md` 和 `docs/deployment.md`。就官方仓库目前所呈现的资料而言，在给定的片段当中并没有对具体端口号作出说明，因此不宜去假设存在某个固定端口。

### 启动验证

1. 如果安装器已经打开了 WebUI，那么直接在浏览器中继续开展相应的操作即可；如果没有打开的话，可以运行以下命令：

```bash
nanobot webui
```

2. 在 WebUI 里进入 Settings → Models 这一路径，添加一个相应的模型预设，随后选择好工作区，发送第一条消息，看一下网关和模型是否都已经连接成功。
3. 终端 UI 可以通过下面这条命令来开展相应的验证工作：

```bash
nanobot onboard --wizard
nanobot
nanobot agent -m "Hello!"
```

4. 关于后台网关这一方式：

```bash
nanobot gateway --background
nanobot gateway status | logs | restart | stop
```

在远程 SSH 场景下，仓库中的示例是在服务器上执行 `nanobot webui --no-open` 来进行启动，随后在本地运行 `ssh -N -L 127.0.0.1:8765:127.0.0.1:8765 user@SERVER`。需要说明的是，这里的 8765 只是 README 中所给出的 SSH 转发示例端口，并非所有部署方式都固定使用这个端口。

### 升级与卸载

在仓库的相关资料当中提到，更新指南被放置于 `docs/updating.md` 这一位置，最新的 Release 版本为 v0.5.1，其发布时间是 2026-12-14。README 里面说明安装器会去安装最新的稳定版本，而 README 本身所跟踪的是 `main` 分支。

不过，在给定的资料当中，并没有给出具体的升级命令或者卸载命令。官方仓库目前的资料也没有对统一的卸载步骤作出说明，因此建议先查阅 `docs/updating.md` 以及项目的最新文档，然后再进行相应的操作。

## 注意事项

- 在安装的过程中，系统会提示当前的 Python 版本不满足相关要求，因为在 README 当中已经明确提出了需要 Python 3.11+ 这一条件。建议先对当前所使用的 Python 版本进行确认，然后再根据实际情况选择使用安装脚本、uv 或者 pip 的方式来进行相应操作。至于降级或者兼容旧版本 Python 的相关方案，仓库资料当中并没有提供。
- 在启动之后，WebUI 会出现连不上模型的情况。README 当中提到，可以在 WebUI 的 Settings → Models 里进行模型预设的添加，所支持的方式包括云端服务、OAuth 订阅或者本地模型服务器。至于各个提供商具体应当怎样配置、以及出现问题时如何进行排查，可以去看仓库里的 `docs/providers.md` 和 `docs/troubleshooting.md`；不过给定的资料里面并没有把具体报错与原因之间的对应关系列出来。
- 在进行 Docker Compose 部署的过程中，关于端口以及环境变量方面的情况是：现有的资料仅仅提到仓库中包含有 `docker-compose.yml` 这一文件，并且指向了 `docs/deployment.md#docker-compose` 这一位置，但是并没有将端口、环境变量或者卷配置等相关内容列出来。官方仓库目前的资料在本文所引用的范围之内，同样也没有针对这些细节进行相应的说明，因此建议直接去查看仓库中的 Compose 文件以及部署文档。

## 官方资源

- 官方所设立的仓库：
- 该项目的开源协议采用的是 MIT。
- 默认分支为 main。
- 最新发布的版本为 v0.5.1，发布日期是 2026-12-14。
- 资料所对应的日期为：仓库最近一次推送的时间是 2026-12-20；本文是依据给定的仓库资料进行整理的，在部署之前，请核对项目的最新文档。
- 部署方面的参考链接如下：https://toolsoul.daniu7.cn/articles/seo-nanobot-docker-compose

在开展部署工作之前，建议先对项目的最新文档进行相应核对，之后再结合实际情况对环境配置做出调整。

## 关于器灵AI

器灵AI是面向创作者、运营团队和开发者的 AI 工具与开放接口平台，提供 AI 软件、Skills、开放 API 和实战教程。

产品功能、额度和最新价格以官网当前页面为准。

官网：https://daniu7.cn
