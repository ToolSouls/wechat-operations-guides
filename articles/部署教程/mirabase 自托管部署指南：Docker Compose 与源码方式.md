<!-- toolsoul-content-id: 35 -->
# mirabase 自托管部署指南：Docker Compose 与源码方式

mirabase 是一个面向 AI Agent 的开源上下文系统，采用 Apache-2.0 协议进行授权。它能够把版本化文件、可搜索知识以及长期记忆编译成这样一种上下文包：每个任务对应一份，带有引用，并且受到 token 预算的相应约束，而 Claude Code、Codex、Cursor 等 MCP 客户端则可以共享同一个 Space。

本指南依据其公开仓库中的相关资料，对 Docker Compose、开发栈以及源码部署方面的准备工作、操作步骤、配置方式、验证流程、升级卸载和常见问题进行了相应的整理。在实际开展部署之前，建议核对项目的最新文档。

## 功能清单

- **Context Compiler**：通过一次调用，就可以将任务所需要的引用段落以及相关记忆一并返回，与此同时，整个过程也能够控制在相应的 token 预算范围之内。
- 这一部分所涉及的是四层能力，具体包括文件系统、知识库、长期记忆以及上下文编译器。
- 版本化文件方面，文件在发生变更之后，便会生成一个不可变的版本；而记忆则会关联到相应的来源版本以及具体的句子。
- **多端接入**：应用可以通过 REST API 来进行接入，也可以借助 TypeScript、Python、Go SDK 完成相应的接入工作；至于 Claude Code、Codex、Cursor 等客户端，则可以通过 MCP 进行接入。
- 在自托管与云服务同引擎这一方面，仓库同时提供了 Mirabase Cloud 托管服务，而自托管与云服务所采用的，是同一套引擎和 API。

## 部署前准备

在仓库的根目录之下，可以看到存在 `docker-compose.yml`、`compose.quickstart.yml`、`compose.gpu.yml`、`docker-compose.dev.yml`、`docker-compose.test.yml` 以及 `docker-compose.object-store-test.yml` 这些文件，从这一点上能够看出，该项目提供了多种不同的 Compose 部署入口。README 当中提到了“Run it locally”这一内容，说明其可以在一个容器当中进行运行，不过现有的相关资料并没有给出这种单容器模式所对应的完整命令，同时官方仓库目前已有的资料也没有对其具体参数作出相应的说明。

需要准备的基础环境方面，主要包括以下几项内容：

- Docker 和 Docker Compose 这两个工具，主要是用来运行 Compose 文件的。
- Node.js 和 pnpm 主要是用来以源码方式运行引擎、脚本以及迁移相关内容的；在仓库当中存在 `.node-version`、`.nvmrc`、`pnpm-lock.yaml` 和 `pnpm-workspace.yaml` 这些文件，具体应当使用哪一个 Node 版本，则以这些文件所提供的信息为准。
- 这里涉及的是一个兼容 OpenAI 的 LLM 端点；在仓库的说明当中可以看到，`LLM_BASE_URL` 与 `LLM_MODEL` 这两个配置项需要同时进行设置，如果只设置了其中的一个，那么在启动的过程中就会被阻止。
- 嵌入模型端点方面，`MIRABASE_EMBEDDING` 这一项可以选择 `dashscope`、`local`、`openai`、`tei`、`hash`、插件 id 或者 `auto`，其中如果选择的是 `local`，那么还需要设置 `MIRABASE_EMBED_URL`。

仓库资料中并没有给出生产部署所需的完整端口清单、域名、反向代理以及 TLS 终止方案，官方仓库目前的资料同样没有提到这些内容，因此在部署之前，较为稳妥的做法是先查阅一下项目的最新文档。

## 使用步骤

### 方式一：使用 docker-compose.yml 自托管

在仓库的根目录下存在一个 `docker-compose.yml` 文件，而 `.env.example` 中对这个文件会从 `.self-host/engine.env` 读取引擎设置的情况进行了相应说明。下面所涉及的这些步骤，只会用到资料中明确提及的文件和变量。

1. 获取仓库代码这一环节，可以按照相应的流程来开展。

```bash
git clone https://github.com/mirabase/mirabase.git
cd mirabase
```

2. 在准备引擎环境文件的过程中，资料里提到，`docker-compose.yml` 会从 `.self-host/engine.env` 读取引擎设置，不过并没有给出这个文件完整的模板内容；可以参考 `.env.example` 里的变量说明，至少需要把 LLM 和嵌入相关的变量配置好：

```bash
# .self-host/engine.env 示例，仅列出资料中出现的变量
LLM_BASE_URL=
LLM_MODEL=
LLM_API_KEY=
LLM_PROTOCOL=openai
MIRABASE_EMBEDDING=
MIRABASE_EMBED_URL=
MIRABASE_EMBED_MODEL=
MIRABASE_EMBED_DIM=1024
```

3. 启动 Compose 服务时，需要开展相应的操作。

```bash
docker compose up -d
```

在现有的资料当中，并没有给出 `docker-compose.yml` 里各个服务相对应的端口映射、健康检查命令以及首次初始化步骤，官方仓库目前的资料同样没有提到这些细节，具体的情况还是以仓库中的该文件以及最新文档为准。

### 方式二：使用 compose.quickstart.yml 快速体验

在 `.env.example` 当中，已经对 `compose.quickstart.yml` 会读取这个文件的情况作出了相应说明；若是与 LLM 相关的那些行尚未进行设置，那么它便会指向自带的替身模型以及内置嵌入器。

1. 复制环境模板，随后再根据实际需要开展取消注释的相关操作。

```bash
cp .env.example .env
```

2. 在这里，开展快速体验栈的启动工作：

```bash
docker compose -f compose.quickstart.yml up -d
```

在现有资料当中，并没有给出这个栈的访问地址、端口以及默认凭据等相关信息，而官方仓库目前的资料同样也没有对这些内容作出相应的说明。

### 方式三：使用开发栈（/v2 开发者 API）

`docker-compose.dev.yml` 这个文件主要是用来在本地开展 `/v2` 开发者 API 的试用工作的，其中包含了 PostgreSQL（pgvector）、Qdrant 向量索引以及 SeaweedFS 对象存储这几个部分。根据文档中的说明，这一整套栈是由 `pnpm dev:stack`（也就是 `scripts/dev/stack.sh`）来进行驱动的，该脚本会执行生成证书、创建 bucket 和运行时角色以及执行迁移等相关操作，之后会在宿主机上启动引擎并签发密钥。

1. 在开展依赖安装这一环节时，需要按照相应的步骤进行相关的安装操作。

```bash
pnpm install
```

2. 启动开发栈这一环节，可以按照相应的流程来开展。

```bash
pnpm dev:stack
```

3. 停止并删除相应的数据卷：

```bash
pnpm dev:stack:down
```

该文件当中说明了端口的默认情况，分别是 54379、63379、9379，同时也可以通过 `MIRABASE_DEV_PG_PORT`、`MIRABASE_DEV_QDRANT_PORT`、`MIRABASE_DEV_S3_PORT` 这几个环境变量来进行相应的覆盖。资料里面也写明了，这一套栈是提供给本机试用 API 来使用的，并不适用于测试或者生产环境。

### 方式四：源码方式运行引擎

仓库里面包含 `package.json`、`pnpm-workspace.yaml`，同时还有 `apps` 和 `packages` 这两个目录，从这些内容可以看出该项目是借助 pnpm workspace 来进行管理的。资料当中所提到的与源码相关的命令包括 `pnpm --filter @mirabase/engine test` 以及 `pnpm env:reference`，不过完整的源码构建和启动命令并未给出，官方仓库目前的资料同样没有对源码部署的完整步骤作出说明。

## 配置说明

`.env.example` 是引擎在环境变量方面的一个模板，它是由 `scripts/quality/env-reference.mjs` 依据源码相应生成出来的，完整的表格可以查看 `docs/environment-variables.md`。所有的变量在默认情况下都处于注释状态，在有需要的时候再去取消注释；而对于那些标有 `[secret]` 的变量，应该由密钥存储来提供，不要提交真实的值。

与模型相关的变量：

- `LLM_BASE_URL`：主 LLM 端点的地址。它需要和 `LLM_MODEL` 一起进行设置，LLM 才会处于启用状态；如果只设置其中的一个，启动过程会被阻止。
- `LLM_MODEL`：在向主 LLM 端点发送请求时，所对应的模型 id。
- `LLM_API_KEY`：用于主 LLM 端点的 API key，该项被标记为 secret；本地 OpenAI 兼容服务在相应情况下可能不需要配置这一项。
- `LLM_PROTOCOL` 这一项可以填写为 `openai`、`anthropic` 或者 `gemini`，在值无法被识别的情况下，则会按照 `openai` 来进行相应的处理。
- `LLM_REASONING_EFFORT`：这个参数在取值上可以选 `none`、`minimal`、`low`、`medium` 或者 `high`，并且仅适用于 openai 协议。
- `MIRABASE_EMBEDDING`：用于选择相应的嵌入提供方。
- `MIRABASE_EMBED_URL`：这是一个与 OpenAI 兼容的嵌入端点地址，在 `MIRABASE_EMBEDDING=local` 的情况下，该地址是必须进行填写的。
- `MIRABASE_EMBED_MODEL`这个配置项所对应的，是嵌入模型的名称。
- `MIRABASE_EMBED_DIM` 这个参数对应的是向量维度，其取值区间在 8 到 4096 之间，默认情况下为 1024；在对其做出改动之后，需要重新新建集合，然后再进行相应的重新嵌入操作。

关于引擎相关变量的示例，可以作如下说明：

- `MIRABASE_API_KEY` 是用于保护 `/metrics` 的操作员 bearer key，标记为 secret；在 `MIRABASE_DEVELOPER_API` 开启的情况下，该项为必填。
- `MIRABASE_ANSWER_CONTEXTS`：在答案提示当中可以放入若干条证据，其范围是 1 到 50，默认值为 6。
- `MIRABASE_AUTO_DISTILL` 是自动记忆蒸馏的总开关，可以填写 on/off、true/false、1/0、yes/no 等取值。
- `MIRABASE_CAPTURE_ORIGIN_STORE`：捕获到的原始内容会被写入到哪一个位置，可选为 `l0` 或者 `object`。
- `MIRABASE_DISTILL_CONCURRENCY`：这一参数用于设定记忆蒸馏过程中的并发上限，其取值应当是一个正整数。

开发栈相关的端口变量包括：`MIRABASE_DEV_PG_PORT`、`MIRABASE_DEV_QDRANT_PORT`、`MIRABASE_DEV_S3_PORT`。测试栈的端口变量则包括：`MIRABASE_TEST_PG_PORT`、`MIRABASE_TEST_S3_PORT`。至于生产 Compose 所使用的端口环境变量，现有资料中并没有给出相应的说明，官方仓库目前的资料也没有对此进行说明。

## 启动验证

在现有资料当中，能够确认的验证线索主要包括以下几个方面：

- 开发栈脚本 `pnpm dev:stack` 会在宿主机上开展启动引擎以及签发密钥的相关操作，据此可以判断脚本流程是否已经完成。
- 在 `docker-compose.dev.yml` 这个文件当中，针对 PostgreSQL、Qdrant 以及 SeaweedFS 都配置了相应的 healthcheck，如果想要查看容器的健康状态，使用 `docker compose -f docker-compose.dev.yml ps` 这条命令就可以了。
- 引擎提供了 `POST /v2/retrieval/context` 这一接口，可以用来获取带有引用的上下文段落。相关资料中还提及了 `/v2` 开发者 API 以及 `/metrics` 端点。

在现有的资料当中，并没有给出具体的健康检查 URL、默认访问地址或者登录方式等相关内容，官方仓库目前的资料同样也没有提及这些方面的信息。在进行验证的时候，还是应当以项目最新的文档以及实际启动日志作为相应的依据。

## 升级与卸载

在升级这一块，仓库的默认分支是 `main`，最新的 Release 版本为 `v0.11.8`，其发布时间是 2026-12-19。至于镜像升级、数据库迁移以及回滚的完整命令，资料当中并没有给出相应的说明，官方仓库目前的资料里也没有进行相关说明。可以前往仓库中查看 `@mirabase/migrate` 包以及 `docs/self-hosting.md` 的最新内容，作为相应的参考。

在卸载这块，开发栈可以通过 `pnpm dev:stack:down` 来完成停止并删除数据卷的相关操作；其他 Compose 文件使用 `docker compose down` 即可，至于是否需要加上 `-v` 来删除数据卷，则需要根据实际的数据保留需求来进行确定。对于生产环境的卸载，资料当中同样没有给出较为完整的说明。

## 注意事项

- 在配置 `LLM_BASE_URL` 和 `LLM_MODEL` 的时候，需要把这两项一起设置好，如果只设置了其中的一个，那么在启动的过程中就会被拦截下来。
- 开发栈所默认使用的端口分别为 54379、63379 和 9379，在实际使用过程中，可以通过设置 `MIRABASE_DEV_PG_PORT`、`MIRABASE_DEV_QDRANT_PORT` 以及 `MIRABASE_DEV_S3_PORT` 这几个环境变量来进行相应的覆盖。
- 在 `MIRABASE_EMBED_DIM` 发生改动之后，就需要去新建集合并且重新进行嵌入处理；而如果已有集合的维度与之对不上，那么在启动的过程中就会直接出现失败的情况。
- 标记为 `[secret]` 的变量，应当从密钥存储中获取，不要把真实值提交上去。
- 开发栈的作用主要是用于在本机环境中试用 API，并不适用于测试或生产环境。

## 常见问题

### 1. 只设置 LLM_BASE_URL 或只设置 LLM_MODEL 会怎样？

在 `.env.example` 里面已经写得比较清楚：LLM 只有在 `LLM_BASE_URL` 和 `LLM_MODEL` 这两项都设置好的情况下才会被启用，如果只设置其中一项，就会导致启动失败。所以在进行配置的时候，这两项需要一起填写，而 `LLM_API_KEY` 和 `LLM_PROTOCOL` 则可以根据实际需要来设置。

### 2. 开发栈默认端口冲突怎么办？

在 `docker-compose.dev.yml` 这个文件当中已经写了，默认的端口分别是 54379、63379 和 9379，如果需要进行修改的话，可以通过 `MIRABASE_DEV_PG_PORT`、`MIRABASE_DEV_QDRANT_PORT`、`MIRABASE_DEV_S3_PORT` 这几个变量来进行覆盖，而脚本所读取的也是同样的这几个变量。在完成修改之后，重新运行一下 `pnpm dev:stack` 就可以了。

### 3. 修改 MIRABASE_EMBED_DIM 后需要注意什么？

在 `.env.example` 当中，对于向量集合是按照这个维度来进行创建的情况有所说明，如果已有集合的维度与之对不上，那么在启动的时候就会失败；如果值不是 1024，则会被写入模型标签，一旦进行改动，就相当于新建了一个集合，下次启动时便会按照新的维度把已有内容重新嵌入一遍。所以，在调整之前，最好先就数据量以及重新嵌入的成本进行评估。

## 官方资源

- 官方仓库：
- 默认分支为 main。
- 最新一版 Release 为 v0.11.8，其对应的发布时间是 2026-12-19。
- 该开源项目所采用的开源协议为 Apache-2.0。
- 资料所对应的日期方面，仓库最近一次的推送时间为 2026-12-22。
- 官方所给出的部署参考链接为：https://toolsoul.daniu7.cn/articles/seo-mirabase-docker-compose

在正式部署之前，建议先对项目的最新文档进行相应的核对工作。如果希望进一步了解器灵AI的相关内容，可以前往官网  进行查看。

## 关于器灵AI

器灵AI是面向创作者、运营团队和开发者的 AI 工具与开放接口平台，提供 AI 软件、Skills、开放 API 和实战教程。

产品功能、额度和最新价格以官网当前页面为准。

官网：https://daniu7.cn
