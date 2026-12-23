<!-- toolsoul-content-id: 39 -->
# LibreChat 部署教程：用 Docker Compose 自托管多模型 AI 聊天平台

LibreChat 是一个开源且支持自托管的 AI 聊天平台，所采用的是 MIT 协议。它能够通过统一的界面来接入 OpenAI、Claude、Gemini、DeepSeek 以及本地模型，同时也提供 Agents、MCP、多用户认证等相关功能。在仓库当中提供了 Dockerfile、docker-compose.yml、deploy-compose.yml 等文件，由此可以看出它是支持采用 Docker Compose 的方式来进行部署的。

下面这些内容是根据 LibreChat 官方 GitHub 仓库的公开资料进行整理的，并不保证部署一定能够成功。对于仓库资料中没有明确写出的端口、环境变量取值以及依赖版本等相关信息，下文会标注为“官方仓库当前资料未说明”，在开展部署工作之前，请以项目的最新文档为准。

## 功能清单

- 在接入层面，统一支持多家 AI 服务商以及本地模型，其中包括 Anthropic（Claude）、AWS Bedrock、OpenAI、Azure OpenAI、Google、Vertex AI、OpenAI Responses API（含 Azure），以及 Ollama、groq、Cohere、Mistral AI、OpenRouter、DeepSeek、Qwen 等；与此同时，也支持通过自定义端点的方式接入任意 OpenAI 兼容 API。
- Agents、Subagents、MCP、Skills、Artifacts、Code Interpreter、Web Search、Memory、Projects 等。
- 多模态聊天、语音以及图像生成等方面的功能。
- 在安全的多用户访问方面，README 中提到 Admin Panel 会随 Docker Compose 栈一起提供，从而可以用于管理用户、分组、角色以及配置覆盖等相关内容。
- 在仓库的根目录之下，存在着 `.env.example` 和 `librechat.example.yaml` 这两个文件，它们分别作为环境变量以及 YAML 配置的示例文件而存在。
- 在仓库当中还可以看到 `rag.yml`、`redis-config`、`otel` 这样的一些目录或文件，从中可以看出它具备与 RAG、Redis、OpenTelemetry 相关的配置能力。

## 使用步骤

1. 在获取仓库代码的过程中，默认分支为 main：

```bash
git clone https://github.com/LibreChat-AI/LibreChat.git
cd LibreChat
```

2. 需要准备相应的环境变量文件。在仓库的根目录中可以看到 `.env.example` 这个文件，如果有需要的话，可以把它复制为 `.env`，然后再进行填写。

```bash
cp .env.example .env
```

关于环境变量的具体名称、哪些属于必填项以及各项对应的取值，官方仓库目前的资料中并没有作出相应说明，建议以仓库内的 `.env.example` 以及最新文档为准。

3. 可以先对仓库中的 Compose 文件进行查看。在根目录下，存在 `docker-compose.yml`、`deploy-compose.yml`、`docker-compose.mongo-replica.yml` 以及 `docker-compose.override.yml.example` 这几份文件。至于究竟应当选择哪一份来作为主要的部署文件，官方仓库目前所提供的资料中并没有作出相应说明；如果需要进行配置的覆盖，则可以参考 `docker-compose.override.yml.example` 这份文件。
4. 在使用 Docker Compose 进行启动的过程中，下面所列出的这些命令仅仅是较为通用的写法，具体应当采用哪些文件组合，还需要依据仓库资料以及最新的文档来加以确认：

```bash
docker compose up -d
```

在需要指定仓库当中的 Compose 文件的情况下，可以依据实际的文件名来进行相应的调整，例如：

```bash
docker compose -f docker-compose.yml up -d
```

在仓库资料当中并没有把启动命令的组合完整地记录下来，因此在执行之前，较为稳妥的做法是先对最新的文档进行相应的核对。

5. 查看容器的状态。

```bash
docker compose ps
```

在完成启动之后，可以先用 `docker compose ps` 来查看一下容器相应的状态。仓库资料中并没有写明默认的访问端口和访问路径，具体情况需要以 `.env` 示例、Compose 文件里的端口映射以及最新的文档为准。至于 Admin Panel 应当如何访问、初始账号是什么，官方仓库目前的资料里也没有进行说明。

## 注意事项

- 基础环境方面，需要具备一个能够正常使用的 Docker 环境。就官方仓库目前所提供的相关资料来看，其中并没有提及 Docker 以及 Docker Compose 的最低版本要求。
- 关于端口与域名方面，在官方仓库目前的资料当中，并没有提及默认端口以及反向代理配置的具体细节。
- 在数据持久化方面，仓库中提供了 `docker-compose.mongo-replica.yml` 这类文件，由此可以看出数据库相关的编排工作是有相应涉及的。不过关于具体存储目录应当如何设置、备份需要怎么开展，官方仓库目前的资料中并没有作出说明。
- 在配置字段这方面，像具体的环境变量名称、AI 服务商密钥字段、数据库连接参数、端口映射以及默认管理员账号这些内容，从官方仓库目前的资料来看并没有进行相应的说明，因而需要以仓库内的示例文件和项目最新文档作为依据。
- 在进行升级之前，README 当中其实已经比较明确地提醒过，更新前需要先查看 changelog，以便了解其中存在哪些破坏性变更。仓库根目录下有一个 `UPGRADING.md`，在升级过程中可以把它作为相应的参考。通用的升级流程是先拉取最新的代码，然后再对容器进行重建：

```bash
git pull
docker compose up -d --build
```

至于具体会采取怎样的升级方式，以及是否需要开展数据库迁移相关的工作，从官方仓库当前所提供的资料来看，都还没有作出相应的说明。

- 在开展卸载操作的过程中，可以对容器进行停止并移除的相应处理：

```bash
docker compose down
```

关于是否需要对数据卷进行删除，以及应当如何开展数据备份工作，目前在官方仓库所提供的相关资料当中并没有相应的说明，因此在开展操作之前，请自行确认数据所在的位置。

## 官方资源

- 官方仓库：
- 关于开源协议这一项，所采用的是 MIT 协议。
- 默认分支设置为 main。
- 该资料所对应的日期为2026-12-23，这也是仓库最近一次推送的时间。
- 在 README 中已经写明，当前版本的更新说明对应的是 v0.8.9，完整的变更内容可以前往仓库的 Releases 以及 changelog 中进行查看；至于许可证所涉及的具体权利与义务，则应当以 LICENSE 原文为准，本文在此不作相应的法律结论。
- 项目部署方面的参考链接如下：https://toolsoul.daniu7.cn/articles/seo-librechat-docker-compose
- 器灵AI的官方网站地址为：

在接下来的步骤安排上，建议先在测试环境当中按照上述步骤把容器启动起来，并对照 `.env.example` 以及 Compose 文件，对端口映射和相关配置项进行相应的核对，之后再考虑是否接入到正式环境之中。

## 关于器灵AI

器灵AI是面向创作者、运营团队和开发者的 AI 工具与开放接口平台，提供 AI 软件、Skills、开放 API 和实战教程。

产品功能、额度和最新价格以官网当前页面为准。

官网：https://daniu7.cn
