<!-- toolsoul-content-id: 42 -->
# Unsloth 部署指南：用 Docker 与源码运行 Unsloth Studio

Unsloth 是一个开源项目，它能够支持你在本地环境当中运行和训练大语言模型以及扩散模型，并且对 GGUF、MLX 等格式提供了相应的支持。这个项目给出了三种使用方式，分别是桌面端、Web UI（Unsloth Studio）以及代码库（Unsloth Core）。下面这份指南是依据其公开仓库资料进行整理的，内容涵盖了 Docker 镜像运行以及源码本地安装的相关步骤。

## 功能清单

- 该工具支持在 Windows、Linux、WSL 以及 macOS 等环境下进行相应的运行。
- 能够开展 LLM、扩散、嵌入、视频以及音频等相关模型的运行和训练工作。
- 该功能提供与 OpenAI 兼容的 API，并且在局域网访问和远程 HTTPS 访问等方面具备相应的支持。
- 该功能可以用于开展微调、推理以及模型导出部署等相关工作。
- 这里提供三种形态，分别是 Unsloth Desktop 桌面应用、Unsloth Studio Web UI，以及 Unsloth Core 代码库。

## 部署前准备

- 操作系统方面，仓库说明中已经写明，相应支持 Windows、Linux、WSL 以及 macOS。
- 在 GPU 方面，仓库说明中提及支持 NVIDIA、AMD、Intel GPU，以及 CPU 和 Vulkan 后端；而 Docker 示例中所使用的 `--gpus all`，则是面向 NVIDIA 环境来进行相应配置的。
- 关于 Docker 方面，需要事先把 Docker 安装好，并且能够拉取 `unsloth/unsloth` 这个镜像；至于具体需要哪一个 Docker 版本，仓库里并没有写明。
- 在源码方式下，仓库里已经提供了 Python 3.13 和 uv 的相关安装命令；如果是在 Windows 环境下，则需要先把 Python 3.13 和 uv 安装好。
- 许可证方面：本项目所采用的是 Apache-2.0 协议，关于具体的使用限制，还请自行查阅仓库中的 LICENSE 文件。
- 资料所对应的日期方面，仓库最近一次推送的时间是在 2026-12-24，最新的 Release 版本为 v0.1.942-beta，该版本于 2026-12-24 进行发布，默认分支则为 main。

## 使用步骤

### 方式一：Docker 运行 Unsloth Studio

1. 在 Linux 或者 Mac 系统上配置 NVIDIA 容器工具链的过程中，按照仓库说明，这一操作只需要执行一次即可。仓库中的示例脚本位于仓库的 `docker` 目录之下，可以通过仓库地址来获取 `docker/install_nvidia_toolkit.sh`，随后再开展相应的执行操作：

```bash
sudo -E bash install_nvidia_toolkit.sh
```

2. 启动容器（以下为 Linux / WSL Bash 的示例）：

```bash
docker run -d --name unsloth --gpus all --ipc=host \
  -p 8000:8000 -p 8888:8888 \
  -v "$PWD":/workspace/host \
  -v unsloth-workspace:/workspace \
  -v "$HOME/.cache/huggingface":/workspace/.cache/huggingface \
  -v unsloth-studio:/opt/unsloth-studio \
  unsloth/unsloth && docker logs -f unsloth
```

3. 可以通过查看容器日志来确认相应的启动状态。仓库示例在启动完成之后执行 `docker logs -f unsloth` 这一操作。

仓库说明：如果你这边需要获取一个公开的 Cloudflare HTTPS 链接，可以把 `-p 8000:8000` 这一项替换成 `-e UNSLOTH_STUDIO_SECURE=1`，与此同时，也需要把 `-p 8888:8888` 替换为 `-p 127.0.0.1:8888:8888`。如果只是使用 notebook，那么可以选择 `unsloth/unsloth:core` 这个标签；而在 AMD 环境下，则需要使用单独的镜像 `unsloth/unsloth-rocm`。至于在 Windows 上进行 Docker 相关操作，请参考仓库中所指向的 Docker 指南，本文就不再展开说明了。

### 方式二：源码本地安装 Unsloth Studio

1. 开展克隆仓库的操作，并进入相应的目录。

```bash
git clone https://github.com/unslothai/unsloth
cd unsloth
```

2. 在本地环境中开展安装脚本的执行工作，具体操作如下：

```bash
./install.sh --local
```

3. 在启动 Studio 的过程中，需要相应地指定所使用的端口。

```bash
unsloth studio -p 8888
```

仓库说明方面，开发者在进行安装时，是基于 main 分支所构建的版本。如果想要将其安装到隔离目录当中，可以通过设置 `UNSLOTH_STUDIO_HOME` 来实现：

```bash
UNSLOTH_STUDIO_HOME="$PWD/.studio" ./install.sh --local
UNSLOTH_STUDIO_HOME="$PWD/.studio" unsloth studio -p 8888
```

### 方式三：Unsloth Core 代码库安装

Linux 或 WSL 环境下的相关操作。

```bash
uv venv unsloth_env --python 3.13
source unsloth_env/bin/activate
uv pip install unsloth --torch-backend=auto
```

根据仓库资料，在安装 Core 之前需要先完成 uv 的安装工作，而仓库中所给出的 uv 安装命令包含有外部安装脚本地址，本文不对该地址进行摘录，请按照仓库原文的要求执行 uv 安装，之后再运行上述命令。

Windows 方面：

```powershell
winget install -e --id Python.Python.3.13
winget install --id=astral-sh.uv  -e
uv venv unsloth_env --python 3.13
.\unsloth_env\Scripts\activate
uv pip install torchao
uv pip install unsloth --torch-backend=auto
```

仓库说明方面，在 Windows 环境下需要先把 torchao 安装好，否则在使用 `--torch-backend` 的时候，可能会解析到版本相对旧一些的 Unsloth。

## 配置说明

仓库的相关资料当中，已经较为明确地列出的配置项，主要包含以下这些：

- `UNSLOTH_DESKTOP_PORT` 对应的是桌面端本地 HTTP 端口，示例中所给出的值是 9000；如果留空，则会使用 8888 作为默认值，其可选范围在 1024–65515 之间。在端口被占用的情况下，桌面端会相应地往后尝试 20 个端口。
- `UNSLOTH_STUDIO_SECURE=1`：在 Docker 环境中，这一项设置主要用于启用公开的 Cloudflare HTTPS 链接。
- `UNSLOTH_STUDIO_PASSWORD`：在无交互启动的情况下，可以通过环境变量来设置管理员密码。
- `UNSLOTH_STUDIO_PROXY_HOSTS`：在反向代理或者自定义域名的场景下，用来指定允许的主机名列表，各项之间以逗号进行分隔。
- `UNSLOTH_STUDIO_SSL_CERTFILE` 和 `UNSLOTH_STUDIO_SSL_KEYFILE`：这两个配置项主要是用来对自定义的 HTTPS 证书路径进行相应的指定。
- `UNSLOTH_STUDIO_HOME`：在通过源码方式进行安装的过程中所使用的一个隔离目录。

在端口这一部分，Docker 示例所映射的端口是 8000 和 8888；通过 `unsloth studio -p 8888` 可以对端口进行相应指定，而 `-H 0.0.0.0` 则能够实现对全部地址的监听。仓库当中也给出了相应提醒，即在对外暴露的情况下，服务端工具默认处于开启状态，因此密码安全方面需要加以留意，或者也可以使用 `--disable-tools` 将其关闭。

## 启动验证

在 Docker 方式下，可以通过执行 `docker logs -f unsloth` 来查看相应的启动日志。如果是通过源码方式启动的，则可以按照仓库中的示例去访问对应的端口，比如 8888。仓库资料里并没有说明具体的健康检查接口，也没有提到成功提示文本，官方仓库目前同样没有相关说明，因此建议以日志能否正常输出以及页面能否访问作为判断依据。

## 升级与卸载

从源码方式开展升级的相关工作：

```bash
cd unsloth && git pull
./install.sh --local
unsloth studio -p 8888
```

如果采用 Docker 方式来进行升级，可以通过重新拉取镜像并且重建容器的方式来开展相应操作，不过在仓库资料当中并没有给出具体的升级命令，官方仓库目前的资料也没有对此进行说明。在卸载这一方面，README 里提到高级安装章节中包含了卸载说明，但是给定的资料里没有摘录出具体的卸载命令，官方仓库当前的资料同样也没有作出说明。

## 常见问题

### 1. Docker 启动时端口被占用怎么办？

仓库方面对桌面端所给出的说明是，在端口被占用的情况下，会尝试后续的 20 个端口，并且对于包含浏览器受限端口的范围会予以拒绝。至于 Docker 示例当中的端口映射，需要自行进行调整，仓库并没有就 Docker 场景下自动避让的相关情况给出说明。

### 2. 对外暴露 Unsloth Studio 时如何设置密码？

仓库说明中提及，当使用 `--secure`、`--cloudflare` 或者非回环的 `-H` 时，会要求进行管理员密码的设置；如果希望以无交互的方式启动，则可以通过设置 `UNSLOTH_STUDIO_PASSWORD` 环境变量来实现。至于重置密码的操作，执行 `unsloth studio reset-password` 即可。

### 3. Windows 上安装 Unsloth Core 为什么要先装 torchao？

仓库说明部分：`--torch-backend` 这一参数只在 PyTorch 索引当中查找 torchao，而该索引并没有提供较新的 Windows 版本，所以在进行一步安装的过程中，可能会解析到旧版的 Unsloth，因此需要先执行 `uv pip install torchao`。

## 注意事项

- 在部署之前，建议核对一下项目的最新文档，仓库资料所对应的日期为 2026-12-24。
- 在对外暴露服务的过程中，密码安全方面需要多加留意，也可以考虑通过 `--disable-tools` 将服务端工具关闭掉。
- 这里给出的 Docker 示例主要是针对 NVIDIA 环境来进行配置的，如果你实际使用的是 AMD 环境，那么就需要相应地改用 `unsloth/unsloth-rocm` 这个镜像。
- 在仅使用 notebook 的情况下，可以选用 `unsloth/unsloth:core` 这一标签。

## 官方资源

- 官方仓库方面：
- 官方所发布的部署教程链接如下：https://toolsoul.daniu7.cn/articles/seo-unsloth-docker-unsloth-studio

本文内容是根据公开仓库资料进行整理的，该项目采用 Apache-2.0 协议，最新的 Release 版本为 v0.1.942-beta，默认分支是 main。在开展部署工作之前，建议先对项目的最新文档进行相应的核对。

## 关于器灵AI

器灵AI是面向创作者、运营团队和开发者的 AI 工具与开放接口平台，提供 AI 软件、Skills、开放 API 和实战教程。

产品功能、额度和最新价格以官网当前页面为准。

官网：https://daniu7.cn
