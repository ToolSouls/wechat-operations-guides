<!-- toolsoul-content-id: 29 -->
# MoneyPrinterTurbo 部署指南：Docker Compose、GHCR 镜像与本地构建

MoneyPrinterTurbo 是一个开源的 AI 短视频生成工具，采用 Python 编写，能够依据视频主题或关键词自动完成脚本生成、素材匹配、字幕与背景音乐生成，并合成高清短视频。该仓库中提供了 Dockerfile 以及多个 docker-compose 文件，可以通过 Docker Compose 来运行 WebUI 和 API 服务。本文内容是根据项目公开仓库资料进行整理的，在部署之前请核对项目的最新文档。

## 功能清单

- 依据主题或者关键词来开展短视频脚本的生成工作。
- 在相关内容的处理过程中，可以开展素材的自动匹配工作，并相应地生成字幕与背景音乐。
- 合成高清短视频这一事项，通常需要开展相应的处理工作。
- 在调用方式上，可以支持 WebUI 与 API 这两种形式。
- 仓库中所包含的 Topics 涉及 ai-video-generator、ffmpeg、llm、short-video、subtitles、text-to-speech、video-automation 等相关方面。

仓库根目录下包含有这些文件：`Dockerfile`、`Dockerfile.gpu`、`Dockerfile.claude`、`docker-compose.yml`、`docker-compose.release.yml`、`docker-compose.gpu.yml`、`docker-compose.claude.yml`、`config.example.toml`、`main.py`、`webui` 等。根据仓库资料来看，默认分支为 `main`，最新 Release 为 `v1.3.13`，发布时间是 2026-12-15，开源协议为 MIT。

## 部署前准备

- 当前环境已经完成 Docker 的安装；如果要采用 Compose 这种方式来进行操作，那么还需要具备 `docker compose` 这一命令。
- 在使用 GPU 覆盖文件的情况下，仓库资料中要求宿主机上需要已经安装好 NVIDIA GPU 驱动以及 NVIDIA Container Toolkit，并且可以通过 `docker info | grep nvidia` 这一命令来开展相应的验证工作。
- 在使用 Claude 订阅方式的过程中，仓库资料里提到，需要先通过 `claude setup-token` 来生成一个长期令牌，然后再导出 `CLAUDE_CODE_OAUTH_TOKEN`。
- 仓库里所采用的 Dockerfile 使用的基础镜像是 `python:3.11-slim-trixie`，并且安装了 `git` 和 `ffmpeg`，所开放的端口是 8501。
- 相关的配置来源为 `config.example.toml`；在仓库资料当中，并没有对这个文件各项配置的完整字段含义作出相应说明，因此在部署的时候，需要以仓库当前的文件内容为准。

## 使用步骤

### 方式一：使用 docker-compose.yml 本地构建

1. 在获取仓库代码这一环节，需要先完成代码的获取工作，随后再进入项目目录。由于仓库资料中并未给出具体的克隆命令参数，因此按照 GitHub 仓库页面上所提供的地址进行获取即可。
2. 首先需要把配置文件和存储目录准备好。`docker-compose.yml` 会将整个项目目录挂载到容器中的 `/MoneyPrinterTurbo` 路径下，而 `docker-compose.release.yml` 则是分别对 `./config.toml` 和 `./storage` 进行挂载。在仓库资料当中并没有对 `config.toml` 应该如何生成作出说明，可以参考根目录下的 `config.example.toml`。
3. 启动 WebUI 以及 API 服务：

```bash
docker compose up -d --build
```

该文件会负责构建 `Dockerfile`，并在此基础上启动 `moneyprinterturbo-webui` 与 `moneyprinterturbo-api` 这两个容器。

### 方式二：使用 docker-compose.release.yml 运行 GHCR 镜像

该文件所使用的是镜像 `ghcr.io/harry0703/moneyprinterturbo:latest`，在本地并不会开展相应的构建工作。启动命令如下：

```bash
docker compose -f docker-compose.release.yml up -d
```

仓库资料中并没有明确写明这个镜像具体是在什么时候构建的，也没有说明版本标签与镜像之间是如何对应的，因此在使用之前，最好先对镜像和 Release 信息进行核对。

### 方式三：使用 Dockerfile 直接构建与运行

在 Dockerfile 的注释当中所写着的构建命令为：

```bash
docker build -t moneyprinterturbo .
```

在 Linux 或者 macOS 环境下，可以运行相应的命令：

```bash
docker run -v $(pwd)/config.toml:/MoneyPrinterTurbo/config.toml -v $(pwd)/storage:/MoneyPrinterTurbo/storage -p 127.0.0.1:8501:8501 moneyprinterturbo
```

Windows 所对应的运行命令为：

```bash
docker run -v ${PWD}/config.toml:/MoneyPrinterTurbo/config.toml -v ${PWD}/storage:/MoneyPrinterTurbo/storage -p 127.0.0.1:8501:8501 moneyprinterturbo
```

### 方式四：GPU 覆盖文件

仓库资料中所给出的相应使用方式：

```bash
docker compose -f docker-compose.yml -f docker-compose.gpu.yml up -d
```

该覆盖文件会进行 `Dockerfile.gpu` 的构建工作，同时为 `webui` 和 `api` 这两个服务申请相应的 NVIDIA GPU 设备。

### 方式五：Claude 订阅方式

仓库方面的资料当中有所说明，在正式启动之前，需要先开展令牌的导出工作：

```bash
export CLAUDE_CODE_OAUTH_TOKEN="$(claude setup-token)"
docker compose -f docker-compose.claude.yml up -d --build
```

这种方式会构建 `Dockerfile.claude`，并将整个项目目录挂载进去，同时还要求环境变量 `CLAUDE_CODE_OAUTH_TOKEN` 必须存在，否则 Compose 就会直接报错。

## 配置说明

- 在端口方面，WebUI 的映射配置为 `127.0.0.1:8501:8501`，API 的映射配置为 `127.0.0.1:8080:8080`。至于容器内部，WebUI 则是监听在 `0.0.0.0:8501` 这一地址上。
- 关于挂载情况，`docker-compose.yml` 和 `docker-compose.claude.yml` 这两个文件会把整个项目目录挂载进去；而 `docker-compose.release.yml` 则是挂载 `./config.toml` 和 `./storage` 这两个路径。
- 关于环境变量方面，在 `docker-compose.claude.yml` 这个文件里所使用的是 `CLAUDE_CODE_OAUTH_TOKEN`。而在 Dockerfile 当中出现的 `DOCKER_BUILD_MIRROR`、`PIP_USE_OFFICIAL`、`APT_FORCE_IPV4` 这几个内容，都属于构建参数的范畴，仓库中的相关资料并没有将它们列为运行配置。
- 配置文件方面，根目录下存在一个 `config.example.toml`，不过在仓库的相关资料当中，并没有较为清楚地说明各个配置项具体代表什么意思，也没有说明哪些配置项属于必填的内容。

## 启动验证

在 Compose 启动之后，可以通过下面所给出的命令来查看容器相应的状态：

```bash
docker compose ps
```

WebUI 在默认情况下会被映射到本机的 `127.0.0.1:8501`，API 在默认情况下则会被映射到本机的 `127.0.0.1:8080`。在仓库资料当中，并没有明确写明 API 具体的健康检查路径以及相应的返回格式，因此在进行验证的时候，请以项目当前的文档为准。

## 升级与卸载

在使用 GHCR 镜像方式的情况下，可以先进行最新镜像的拉取操作，随后再重新启动。

```bash
docker compose -f docker-compose.release.yml pull
docker compose -f docker-compose.release.yml up -d
```

在本地构建方式升级的过程中，更新仓库代码之后需要重新执行 `docker compose up -d --build`。如果要停止并移除容器，可以使用 `docker compose down`；不过仓库资料中并没有对数据目录应该如何清理作出说明，因此在删除 `storage` 之前，还请自行进行确认。

## 注意事项

- 在正式开展部署工作之前，建议先对项目最新的文档以及 Release 信息进行相应的核对。
- 在使用 GPU 进行部署之前，可以先确认一下宿主机是否已经安装好 NVIDIA GPU 驱动以及 NVIDIA Container Toolkit，然后再通过 `docker info | grep nvidia` 进行相应的验证。
- 在使用 Claude 订阅方式的过程中，需要相应地设置 `CLAUDE_CODE_OAUTH_TOKEN` 环境变量，否则 Compose 会直接出现报错的情况。
- 仓库资料中并没有较为清楚地说明 `config.toml` 是通过何种方式生成的，也没有对各个配置项分别代表什么意思进行相应说明，具体内容请以 `config.example.toml` 以及仓库当前的文件为准。
- 在仓库的相关资料当中，并没有对 API 的具体健康检查路径以及返回格式作出明确说明，因此在开展验证工作的过程中，还是应当以项目当前的文档作为依据。
- 在删除 `storage` 目录之前，需要先对数据清理的方式做出确认。

## 官方资源

- 官方仓库相关情况如下：
- 该开源项目所采用的协议为 MIT 协议。
- 默认分支为 main。
- 最新发布的版本为 v1.3.13，发布时间是 2026-12-15。
- 该资料所对应的日期为2026-12-21。

如果需要对其他部署方式以及相关配置细节进行了解，可以查看仓库中的 `docker-compose.yml`、`docker-compose.release.yml`、`docker-compose.gpu.yml`、`docker-compose.claude.yml` 以及 `config.example.toml` 这几个文件。

## 关于器灵AI

器灵AI是面向创作者、运营团队和开发者的 AI 工具与开放接口平台，提供 AI 软件、Skills、开放 API 和实战教程。

产品功能、额度和最新价格以官网当前页面为准。

官网：https://daniu7.cn
