<!-- toolsoul-content-id: 20 -->
# last30days-skill 部署指南：Agent Skills 安装与配置

last30days-skill 是一个用 Python 编写的 AI Agent 技能，主要用于在 Reddit、X、YouTube、TikTok、Hacker News、Polymarket 等来源之间开展检索工作，并对近 30 天的话题信息进行相应的汇总。在安装方式上，它是通过 Agent Skills 宿主（比如 Claude Code、Codex、Cursor、Gemini CLI 等）以插件或者技能的形式装入，而不是作为独立服务来进行部署。

本文内容是基于项目公开仓库中的相关资料进行整理的，在开展部署工作之前，建议核对一下项目最新的文档内容。就仓库目前所提供的资料来看，其中并没有包含 Docker 镜像、独立服务端口或者自托管服务端方案，因此下面的内容也就不涉及这一类步骤。

## 项目简介与适用场景

这个项目的定位是“agentic social search engine”，由 AI Agent 在调用相关技能之后，对多个社交与信息源开展并行检索，再按照互动数据进行排序，从而生成相应的简报。该项目可以用于在会前了解人物或公司的动态、在购买产品之前查看相关评价、发现正在升温的话题、对工具进行比较，以及在旅行之前查看社区反馈等场景。

该项目所采用的主要语言是 Python，开源协议为 MIT，默认分支设定为 main，最新的 Release 版本为 v5.0.1，其发布时间是 2026-12-18。根据仓库资料所显示的信息，其 Topics 包括 agent-skills、claude-code、mcp-server、python3 等。

## 功能清单

- 针对近 30 天内的相关内容，在多个社交与信息源之间开展相应的检索工作。
- 这一部分主要支持 Reddit、X、YouTube、TikTok、Hacker News、Polymarket 这些来源。
- 在完成互动数据的排序之后，再开展简报的生成工作。
- 以 Agent Skills 插件或技能的形式，将其集成到相应的宿主环境当中。
- 在开源协议方面，采用的是 MIT 协议，默认分支则设定为 main。

## 使用步骤

### 部署前准备

- 在开展相关准备工作时，需要先准备一个受到支持的 Agent Skills 宿主环境。仓库资料当中已经较为明确地列出了 Claude Code（推荐）、Grok（xAI Build CLI）、Codex、Cursor、Copilot、Gemini CLI，另外还有“50+ Agent Skills 宿主”这一项。
- 在使用 `npx skills add` 这种方式的过程中，本机需要具备一个能够正常运行 npx 的 Node.js 环境。至于具体需要哪一个 Node.js 版本，仓库资料当中并没有作出相应的说明。
- 有一些数据源在使用的时候需要额外提供相应的凭据，或者需要依赖本地工具才能够正常使用。比如说 X、YouTube、TikTok、arXiv、Techmeme 这些数据源，在第一次运行设置向导的过程中就可以进行解锁；而 LinkedIn 和 Amazon 则需要用到 treg 密钥。至于具体凭据的名称是什么、应当如何进行配置，需要查看仓库中的 CONFIGURATION.md 文件，本文对于资料中没有写清楚的部分不作涉及。
- 仓库资料中提到，Reddit、HN、Polymarket、GitHub 这几个是可以零配置直接使用的，不过在实际使用过程中到底能不能用，还需要看凭据情况、已经装好的工具、主题，以及有没有显式启用。

### 方式一：Claude Code 插件市场安装（仓库推荐）

1. 在 Claude Code 当中执行插件市场的添加命令：

```
/plugin marketplace add mvanhorn/last30days-skill
```

2. 关于 last30days 插件的安装，可以按照相应的步骤来进行操作。

```
/plugin install last30days
```

3. 在安装完成之后，按照仓库当中所提供的相关说明，既能够通过插件市场来进行自动更新，也可以使用下面所列出的命令来开展相应的更新操作：

```
claude plugin update last30days@last30days-skill
```

### 方式二：通用 Agent Skills 宿主安装

1. 针对 Codex、Cursor、Copilot、Gemini CLI 等相关宿主，可以开展相应的执行操作：

```
npx skills add mvanhorn/last30days-skill -g
```

2. 仓库说明中提到，`-g` 这一参数表示按照用户全局范围进行安装，完成安装之后所有项目都可以使用；如果把 `-g` 去掉，则是按照项目范围来开展相应的安装。

### 方式三：Grok（xAI Build CLI）安装

1. 关于添加插件市场这一事项：

```
grok plugin marketplace add mvanhorn/last30days-skill
```

2. 在开展插件安装的相关操作时，可以按照相应的步骤来进行。

```
grok plugin install last30days
```

3. 更新插件这一操作，可以按以下步骤进行。

```
grok plugin update last30days
```

仓库资料中还提到，Grok Bot 能够从它的市场当中进行添加，相关的更新也由市场来负责管理，不过资料里并没有给出可以直接复制使用的本地命令。

### 配置说明

仓库资料中提到，首次运行的时候会触发相应的设置向导，从而用于解锁 X、YouTube、TikTok、arXiv、Techmeme 等来源。在 v5 版本当中，首次运行设置会在 ScrapeCreators 步骤之后提供 `treg login --github --source last30days` 这一登录选项；如果已经拥有 treg 密钥，那么在首次运行时会被询问一次，相应的答案会保存为 `TREG_DISCLOSURE`（`accepted` 或 `declined`），并存放于 `~/.config/last30days/.env`。

仓库资料中还提到，通过设置 `EXCLUDE_SOURCES=linkedin`，可以停止对所有 LinkedIn 人物信息的读取工作；借助 `INCLUDE_SOURCES`，则能够启用 juejin、v2ex、devto、dripstack 等来源；而 `LAST30DAYS_CORPUS_DIRS` 则是用于指定本地语料目录的相关配置。至于各个来源所对应的具体凭据名称、完整的环境变量清单以及默认值，官方仓库当前资料在给定内容中并没有给出较为完整的说明，因此仍请以 CONFIGURATION.md 与 skills/last30days/SKILL.md 中的内容为准。

### 启动验证

在完成安装之后，就可以在宿主当中调用这个技能，并将主题作为参数传入进去，例如：

```
/last30days Peter Steinberger
```

仓库资料中提到，Reddit、HN、Polymarket、GitHub 这几个来源都可以在不需要额外配置的情况下直接使用。在实际操作过程中，只要相应的命令能够被识别并且返回结果，就可以说明技能已经完成加载；至于具体返回的内容是什么，则需要根据主题、凭据以及已经启用的来源来加以判断。此外，仓库资料中并没有提供单独的健康检查接口，也没有提供相应的服务端口。

### 升级与卸载

升级的具体方式会因安装渠道的不同而有所差异：就 Claude Code 而言，可以通过执行 `claude plugin update last30days@last30days-skill` 这一命令来完成升级，同时也可以依靠市场进行自动更新；Grok 这边则是使用 `grok plugin update last30days` 这一命令；至于通用 Agent Skills 宿主所对应的更新命令，在仓库资料当中并没有给出较为明确的说明。

关于卸载命令，在给定的仓库资料当中同样没有进行相关说明，因此建议去查阅宿主自身的插件管理文档。版本方面的变化可以查看 CHANGELOG.md，而尚未发布的变更记录则存放在 changelog.d/ 目录里面。

## 注意事项

### 1. 是否可以用 Docker 部署？
给定仓库资料未提供 Dockerfile 使用说明、镜像地址或容器部署步骤，也未说明服务端口。该项目以 Agent 技能形式集成到宿主中，不建议按容器服务方式假设部署方式。

### 2. 不配置任何密钥能直接用吗？
仓库资料称 Reddit、HN、Polymarket、GitHub 可零配置工作，专利与招聘页面在公司主题下也可用。但 X、YouTube、TikTok、arXiv、Techmeme、LinkedIn、Amazon 等来源需要首次运行设置向导或额外凭据，实际可用性取决于凭据、工具与主题。

### 3. 安装后命令不生效怎么办？
先确认宿主是否在仓库列出的支持范围内，并核对安装命令是否与宿主匹配（Claude Code 用插件市场命令，其他宿主用 `npx skills add`）。仓库资料说明运行时技能规范位于 skills/last30days/SKILL.md，是最新命令与设置行为的来源，可据此核对。

## 官方资源

- 官方所对应的仓库如下：
- 开源协议方面，采用的是 MIT 协议。
- 默认分支设定为 main。
- 最新发布的版本为 v5.0.1，发布日期是 2026-12-18。
- 资料的对应日期，以仓库最近一次推送时间 2026-12-19 的公开资料作为依据。
- 器灵AI的参考资料链接为：https://toolsoul.daniu7.cn/articles/seo-last30days-skill-agent-skills

如果还需要进一步了解相关内容，可以查阅仓库中的 CONFIGURATION.md 以及 skills/last30days/SKILL.md 这两个文件。

## 关于器灵AI

器灵AI是面向创作者、运营团队和开发者的 AI 工具与开放接口平台，提供 AI 软件、Skills、开放 API 和实战教程。

产品功能、额度和最新价格以官网当前页面为准。

官网：https://daniu7.cn
