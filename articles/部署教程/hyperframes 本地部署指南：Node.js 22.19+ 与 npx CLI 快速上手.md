<!-- toolsoul-content-id: 48 -->
# hyperframes 本地部署指南：Node.js 22.19+ 与 npx CLI 快速上手

hyperframes 是 HeyGen 开源的一个 AI 视频编辑器兼框架，它能够把 HTML、CSS、JavaScript、媒体以及可定位动画渲染成确定性的 MP4 视频，同时也可以配合 Claude Code、Codex 这类编码代理来使用。这份 README 风格指南是依据它公开仓库里的资料进行整理的，所讲的内容是基于 Node.js 和 `npx hyperframes` CLI 的本地使用方式。

## 功能清单

- 这是一款开源的 AI 视频编辑器，同时还包含一个用于将 HTML 转换为 MP4 的框架，所采用的是 Apache-2.0 协议。
- 该项目所采用的主要语言是 TypeScript，默认分支设定为 `main`，而最新的 Release 版本则是 `v0.10.75`（2026-12-26）。
- 该工具支持将 HTML、CSS、JavaScript、媒体以及可定位动画渲染为 MP4 格式，在这一过程中并不需要使用 React。
- 仓库里列出了四种用法，分别是浏览器版的 HyperFrames Studio、桌面版的 Studio 应用、编码代理或者 CLI，以及在 Claude/ChatGPT/Grok 当中所提供的 beta 连接方式。
- 开发者路径主要是在相应的使用过程中，通过 `npx` 来安装 skills，或者采用 `hyperframes` CLI 进行相关操作。

## 使用步骤

以下所列举的命令，是摘自仓库 README 中开发者 Quick start 部分的内容，并且只保留了与本地使用直接相关的那些命令。

1. 在开展相关操作之前，可以先对 Node.js 的版本情况进行确认，其版本不能低于 22.19，仓库徽章上所标注的要求为 `>=22.19`。
2. 在编码代理中安装 skills 这件事上，可以按照 README 所推荐的方式来进行相应的操作。

```bash
npx skills add heygen-com/hyperframes
```

README 中提示，需要在选择器中选择“Core Skills”。如果是在脚本或 CI 的场景下使用、不需要选择器的话，则可以采用以下方式：

```bash
npx hyperframes skills update
```

3. 针对视频项目，可以借助 CLI 来开展手动初始化方面的相关工作：

```bash
npx hyperframes init my-video
```

4. 仓库中的 `.env.example` 文件有提到，可以通过 `bun run dev` 来启动 studio，也可以使用 `npx hyperframes render` 来进行视频的渲染。同时，这个文件还注明了一点，即基础使用的情况下并不需要配置环境变量。

```bash
bun run dev
npx hyperframes render
```

在仓库资料当中，并没有明确写明 `bun run dev` 需要哪一个版本的 Bun，也没有提到启动之后应当访问什么地址、监听哪一个端口；至于 `npx hyperframes render` 的完整参数，同样没有作出交代。因此，在执行之前，最好先翻阅一下项目的最新文档。

## 注意事项

- 仓库中的 `.env.example` 文件写得较为明确：基础使用并不需要设置环境变量。在可选集成部分，文件只列出了 `GEMINI_API_KEY` 这一项，其注释中说明该项是用于网站捕获期间开展 AI 图片描述相关工作的，同时还给出了大约 $0.001/张的成本提示。除此之外，该文件并没有提到其他环境变量、配置文件路径或者默认值。
- 在仓库的根目录下确实存在一个 `Dockerfile.test` 文件，不过相关资料当中并没有给出与之相对应的 Docker 运行命令、镜像构建参数以及端口映射方面的内容，同时也没有提供 Compose 文件，因此这份指南就不再进行 Docker 部署步骤的编写了。
- 在仓库的相关资料当中，并没有提到操作系统方面的限制，也没有涉及磁盘空间、内存要求等内容，同时也没有写明网络代理配置或者端口信息。因此在开展部署工作之前，最好还是先对项目最新的 README 以及 Release 说明进行一下核对。
- 从仓库资料当中能够获得的验证线索其实并不算多：其中 `bun run dev` 是用来启动 studio 的，而 `npx hyperframes render` 则是用来完成视频渲染的。至于在启动成功之后日志会呈现出什么样的状态、是否存在健康检查接口、以及默认的访问地址是什么，这些内容在相关资料当中都没有被提及。
- 仓库资料中并没有给出与升级或卸载相关的命令。目前能够参考的只有 `npx hyperframes skills update` 这一条，而这条命令所对应的用途是更新 skills。至于 CLI 本身、Studio 应用，以及全局安装情况下的升级和卸载方式，官方仓库现有的资料中均未作出说明。

## 官方资源

- 项目相关的官方仓库情况如下：
- 本文是依据该仓库所公开的相关资料进行整理的，所对应的默认分支为 `main`，最新 Release 为 `v0.10.75`（2026-12-26）。该项目采用 Apache-2.0 协议，关于具体的许可条款，还请查看仓库中的 LICENSE 文件。在进行部署之前，建议核对项目最新的 README 以及 Release 说明。
- 参考链接为：https://toolsoul.daniu7.cn/articles/seo-hyperframes-cli-node-js

## 常见问题

### hyperframes 必须用 Docker 部署吗？

仓库 README 中所写的开发者路径，主要涉及的是 `npx` 和 CLI 这两种方式，并没有给出 Docker Compose 或者容器化部署的相关步骤。在根目录下虽然存在一个 `Dockerfile.test`，但相关资料中并没有说明它的具体用途以及应当如何运行，因此不能仅仅依据这个文件就推断 Docker 是较为推荐的部署方式。

### 基础使用需要配置环境变量吗？

在 `.env.example` 当中，已经写明了基础使用并不需要环境变量。在可选集成部分，则列出了 `GEMINI_API_KEY`，主要是用于网站捕获期间的 AI 图片描述，并且也标注了大致的成本情况。至于其他的环境变量，就目前官方仓库所提供的资料来看，并没有作出相应的说明。

### 启动 studio 后应该访问哪个端口？

在仓库的相关资料当中，只记录了 `bun run dev` 可以用来启动 studio，至于具体监听的是哪一个端口、访问地址是什么、启动日志会呈现什么样的内容，都没有进行相应的说明。这些信息需要查看项目最新的文档，或者在实际运行起来之后根据输出内容来确认，本指南不会在没有依据的情况下补充端口相关的信息。

在 README 里面，有关于代理使用方式的示例可以作为参考：在把 skills 安装完成之后，可以让编码代理去开展类似的工作，比如说借助 `/hyperframes` 来生成一个 10 秒的产品介绍，其中需要包含淡入标题、背景视频以及轻量的背景音乐。这个示例的作用只是用来说明应当如何去使用，并不代表部署验证所依据的标准。

## 关于器灵AI

器灵AI是面向创作者、运营团队和开发者的 AI 工具与开放接口平台，提供 AI 软件、Skills、开放 API 和实战教程。

产品功能、额度和最新价格以官网当前页面为准。

官网：https://daniu7.cn
