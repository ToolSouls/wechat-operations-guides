<!-- toolsoul-content-id: 13 -->
# career-ops 部署教程：npx 初始化与 Docker Compose 运行本地 AI 求职代理

career-ops 是一个开源的 AI 求职代理，能够在 Claude Code、Codex 这类本地 AI CLI 环境中运行起来。它会依据你的 CV 来给职位打出 1-5 分，并生成对 ATS 较为友好的简历和求职信，同时帮你准备面试、跟踪申请进度，而最后提交这一步仍然由你自己来完成。仓库里提供了 npx 的初始化方式，另外还带有 Dockerfile 和 docker-compose.yml，从而方便进行容器化运行。

以下这些内容是根据项目公开仓库中的相关资料整理而成的，在正式部署之前，建议再对项目最新的文档进行相应的核对。

## 功能清单

- 对于相关职位是否仍处于招聘状态这一点，需要进行相应的核实。
- 按照真实的 CV 来对职位进行相应的打分，分值区间为 1 到 5 分。
- 起草简历、求职信，以及针对申请问题所给出的答案
- 在发现联系人的基础上，开展相应的消息起草工作。
- 对拒信模式进行分析。
- 这里需要强调的是人工在环这一环节：系统不会自动提交申请，也不会自动发送邮件，相关草稿需要由用户自行审阅之后，再由用户自行完成提交。

该项目所使用的主要语言为 JavaScript，在开源协议方面采用的是 MIT 协议，默认分支设定为 main，最新的 Release 版本是 career-ops-v2.0.0（其发布时间为 2026-12-16），而仓库最近一次进行推送的时间则是 2026-12-18。

## 部署前准备

- 在 Node.js 与 npm 这一部分，README 的快速开始部分所使用的是 `npx` 命令；Dockerfile 则基于 `mcr.microsoft.com/playwright:v1.65.2-jammy` 这个镜像，在镜像内部会执行 `npm install` 这一操作。仓库资料当中并没有单独写明 Node.js 的最低版本要求，具体的情况请以项目的最新文档为准。
- 在仓库根目录下可以看到 `Dockerfile` 和 `docker-compose.yml` 这两个文件，而在 Compose 文件当中所采用的方式则是通过 `build` 以及 `image: career-ops:local` 来进行相应的配置。
- 关于 AI 提供方的相关凭据，在 `.env.example` 文件当中已经列出了 `GEMINI_API_KEY`、`OPENROUTER_API_KEY`、`OPENAI_API_KEY`、`ANTHROPIC_API_KEY` 等变量，可以依据你所选择的集成方式进行相应的填写。
- 在网络层面，Dockerfile 在构建阶段会从 `go.dev` 下载 Go 工具链，进行 SHA256 校验，并安装相应的系统软件包；而在运行阶段，则可能会访问 npm、Playwright 浏览器，以及所选 AI 提供方的接口。

在仓库的相关资料当中，并没有明确写明固定的服务端口；Compose 文件中所写的内容是“默认不暴露端口”，只是保留了交互式 TTY。

## 使用步骤

### 方式一：使用 npx 初始化

在 README 当中所给出的快速开始命令，是下面这样：

```bash
npx @santifer/career-ops init
```

该命令主要用于对 career-ops 进行初始化操作。按照 README 当中的相关说明，在首次启动的过程中，系统会在对话中询问 CV、求职偏好等方面的信息，因而并不需要开展手动配置工作。仓库资料对于这个命令所涉及的目录结构、生成的文件以及后续的启动命令，并没有作出进一步的说明，具体内容还请以项目最新的文档为准。

### 方式二：使用 Docker Compose 构建并运行

1. 在获取仓库代码之后，进入到项目的根目录，其中克隆地址就是官方仓库地址。
2. 在准备环境变量文件的过程中，`.env.example` 的顶部已经有相应说明，可以将其复制为 `.env`。

```bash
cp .env.example .env
```

接着，根据实际需要，在 `.env` 文件中对相应的键值进行填写。

3. 开展容器的构建与启动相关工作：

```bash
docker compose up -d --build
```

Compose 会依据根目录下的 `Dockerfile` 来构建镜像 `career-ops:local`，并将容器名设置为 `career-ops`，工作目录设为 `/app`，同时通过 `tail -f /dev/null` 让容器保持在运行状态，从而方便之后借助 `docker compose exec` 进入容器开展相关操作。

4. 在进入容器之后，开展项目脚本的执行工作：

```bash
docker compose exec career-ops bash
```

Compose 会把项目目录挂载到 `/app` 这个路径下，而 `node_modules` 则通过命名卷 `career-ops-node-modules` 保存在容器这一侧，这样一来，便能够在一定程度上避免宿主机与容器之间出现 ABI 不一致的相关问题。

## 配置说明

配置方面的内容主要来源于 `.env.example` 以及 Compose 环境变量这两个部分。在仓库资料当中明确出现的变量，具体如下所示：

- `GEMINI_API_KEY` 主要是供 `node gemini-eval.mjs` 这个脚本使用的，在示例注释当中也提到了可以申请免费的 API Key；其默认模型为 `gemini-3.6-flash`，如果希望进行更换的话，可以通过 `GEMINI_MODEL` 来进行相应的覆盖设置。
- `OPENROUTER_API_KEY` 这一项，主要是提供给 `node openrouter-runner.mjs` 来使用的。
- `OPENAI_API_KEY`、`OPENAI_BASE_URL`、`OPENAI_MODEL` 这几个变量是供 `node openai-eval.mjs` 这个脚本使用的，在使用的过程中可以接入任意一个与 OpenAI 相兼容的端点。
- `CAREER_OPS_MAX_TOKENS` 指的是单次评估或者定制简历时的输出上限。在示例当中默认填写的是 32768，而在 `openrouter-runner.mjs` 当中默认则是 8192。
- `CAREER_OPS_HTTP_TIMEOUT_MS`：用于设定单次请求提供方时的超时时间，其默认值为 10000 毫秒。
- `CAREER_OPS_SCAN_CONCURRENCY` 和 `CAREER_OPS_SCAN_HOST_CONCURRENCY` 这两个配置项所对应的是扫描并发数，它们的默认值均为 10。
- `PRIVACY_GUARD`、`PRIVACY_BYPASS_TOKEN`、`PRIVACY_REDACT`、`CAREER_OPS_PRIVACY` 这几个配置项，主要涉及出站 LLM 的隐私保护相关设置，在默认情况下会启用相应的拦截机制。
- 与插件相关的可选变量包括：`APIFY_TOKEN`、`NOTION_ACCESS_TOKEN`、`NOTION_PARENT_PAGE_ID`、`GMAIL_CLIENT_ID`、`GMAIL_CLIENT_SECRET`、`GMAIL_REFRESH_TOKEN`。在默认情况下，插件处于关闭状态。

Compose 文件会将宿主机上的 `GEMINI_API_KEY`、`ANTHROPIC_API_KEY`、`OPENAI_API_KEY` 传递到容器当中，如果没有进行设置的话，则会传入空值。在 Dockerfile 里面设置了 `NODE_ENV=development` 以及 `PLAYWRIGHT_BROWSERS_PATH=/ms-playwright`，同时还安装了 Go 工具链（`GO_VERSION=1.27.2`），以便供仪表盘 TUI 进行使用。

在仓库的相关资料当中，并没有提及 Web 服务端口、数据库或者反向代理配置方面的内容，因此这里也就不再作相应的补充了。

## 启动验证

在容器启动之后，可以通过下面这条命令来对容器状态进行相应的确认：

```bash
docker compose ps
```

在进入到容器之后，可以对项目文件以及环境变量是否已经处于就绪状态进行相应的检查：

```bash
docker compose exec career-ops bash
node --version
```

README 里提到，`doctor` 命令在使用共享地图的时候会检查服务器是否可用，不过仓库资料并没有给出完整的验证命令清单。如果采用的是 npx 方式，README 说明首次运行会在对话中引导填写相关信息，可以据此来判断初始化有没有完成。仓库资料里没有提供健康检查端点，也没有固定的成功标志，请以实际输出和项目最新文档为准。

## 升级与卸载

升级方面，仓库资料所显示的情况是，最新的 Release 为 career-ops-v2.0.0，默认分支则是 main。如果采用 Docker 的方式，可以先把最新的代码拉取下来，然后再进行相应的重新构建：

```bash
docker compose up -d --build
```

在使用 npx 方式的过程中，仓库资料里并没有对升级命令作出说明，具体还请以项目的最新文档为准。

卸载方面，主要是停止并移除相应的容器与本地镜像，命名卷可以按照 Docker 的常规操作来执行，不过仓库资料当中并没有给出官方的卸载步骤。如果后续不再需要相关内容，可以把本地的 `.env` 与项目目录一并删除；至于具体的清理范围，还是需要自行进行确认，从而避免出现误删个人数据的情况。

## 注意事项

- 仓库中的 `docker-compose.yml` 已经写明了默认情况下不会暴露端口，容器主要依靠一个长期运行的 shell 来维持，平时主要是通过 `docker compose exec` 进入容器进行操作。仓库资料中并没有提到内置 Web 服务的端口或者访问地址，README 里面所提到的网页地图是 career-ops.org 网站上的内容，并不是本地部署的服务。
- 在 `.env.example` 文件中，列出了 `GEMINI_API_KEY`、`OPENROUTER_API_KEY`、`OPENAI_API_KEY` 等，这些是各集成所需要的密钥。README 中提到了对免费模型和本地模型的支持，并且还给出了预算运行文档的链接，不过就仓库现有资料来看，并没有进一步展开本地模型的具体配置步骤，因此需要去查看项目最新的文档。
- Dockerfile 在构建阶段会从 `go.dev` 下载 Go 归档并进行 SHA256 校验，同时还需要安装系统软件包，因此构建过程需要处于能够访问这些资源的网络环境之中。如果网络受限，构建过程可能会失败；仓库资料里没有提供离线构建或跳过 Go 工具链的官方参数，具体情况请以项目最新文档为准。

## 官方资源

- 官方所提供的仓库：
- 该开源项目所采用的协议为 MIT。
- 默认分支为 main。
- 本次最新发布的版本为 career-ops-v2.0.0，发布时间是 2026-12-16。
- 资料所对应的日期，为仓库最近一次推送的时间，即2026-12-18。

在正式部署之前，建议先把项目的 README 以及 `.env.example` 完整地通读一遍，再依照其中所给出的步骤，选择通过 npx 或者 Docker Compose 的方式来开展相应的运行工作；如果在这个过程中遇到与本文内容存在不一致的地方，则以仓库中最新的文档作为准。

## 关于器灵AI

器灵AI是面向创作者、运营团队和开发者的 AI 工具与开放接口平台，提供 AI 软件、Skills、开放 API 和实战教程。

产品功能、额度和最新价格以官网当前页面为准。

官网：https://daniu7.cn
