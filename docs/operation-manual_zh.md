# Claude Code Toolkit — 操作手册

> 让 Claude Code 节省 50%+ Token 的实战规则集。零门槛安装，告诉 Agent 一句就能用。

---

## 目录

1. [这是什么](#这是什么)
2. [30 秒快速开始](#30-秒快速开始)
3. [安装方式](#安装方式)
4. [规则详解](#规则详解)
5. [告诉 Agent 怎么用](#告诉-agent-怎么用)
6. [常见问题](#常见问题)
7. [进阶定制](#进阶定制)

---

## 这是什么

你在用 Claude Code 的时候有没有遇到过这些情况：

- Agent 明明读过文件，换个话题又读一遍
- 批量改 10 个文件，一个一个改，改了 10 轮
- 生成图片 prompt 少写了负向词，导致反复迭代 3-5 次
- 训练 ML 模型，每次只修一个 bug，重启了 8 次才跑通
- 会话断了重连，Agent 凭记忆汇报进度，结果全说错了

**这个工具集就是解决这些问题的。**

它是一组规则（Rules），放在你的 `CLAUDE.md` 文件里。Agent 在每次会话开始时自动读取，然后按照高效模式执行。

不是"教 Agent 做什么"，而是"教 Agent 怎么做更省 Token"。

### 效果数据

| 场景 | 之前 | 之后 | 节省 |
|------|------|------|------|
| 批量编辑 10 个文件 | 12-15 轮 | 2-3 轮 | ~80% |
| ML 训练脚本启动 | 8 次重启 | 1 次 | ~87% |
| 图片 prompt 生成 | 3-5 次迭代 | 1-2 次 | ~50% |
| 会话续接 | 重新调查项目状态 | 读缓存直接继续 | ~30% |

---

## 30 秒快速开始

### 方式 1：一键安装（推荐）

```bash
# 在终端执行这一行即可
curl -fsSL https://raw.githubusercontent.com/qingfengyu153781-star/claude-code-toolkit/main/scripts/install.sh | bash
```

### 方式 2：克隆后安装

```bash
git clone https://github.com/qingfengyu153781-star/claude-code-toolkit.git
cd claude-code-toolkit
python scripts/install.py
```

### 方式 3：手动复制（零依赖）

打开 `claude-code-toolkit/claude.md`，全选复制，粘贴到你的 `CLAUDE.md` 文件末尾。

**就这么简单。不需要安装任何依赖，不需要配置任何环境变量。**

---

## 安装方式

### 安装到全局（所有项目生效）

```bash
python scripts/install.py --global
```

这会修改 `~/.claude/CLAUDE.md`（用户级全局配置）。

### 安装到当前项目

```bash
python scripts/install.py --project
```

这会修改当前目录的 `./CLAUDE.md`（项目级配置）。

### 安装到两者

```bash
python scripts/install.py --all
```

### 验证安装

```bash
# 检查 CLAUDE.md 中是否有 toolkit 标记
grep "claude-code-toolkit" ~/.claude/CLAUDE.md
# 应该看到: <!-- <<< claude-code-toolkit START >>> -->
```

### 更新

重新运行安装脚本即可，旧版本会被自动替换。

```bash
git pull origin main
python scripts/install.py --all
```

### 卸载

打开 `CLAUDE.md`，删除 `<!-- <<< claude-code-toolkit START >>> -->` 到 `<!-- <<< claude-code-toolkit END >>> -->` 之间的全部内容。

---

## 规则详解

### 规则 1：Token 效率铁律

**解决什么问题：** Agent 重复读文件、啰嗦输出、浪费上下文。

**生效条件：** 每次会话自动加载，每 10 轮交流自动触发效率审计。

**核心内容：**
- 会话续接时先检查 system-reminder 缓存，已缓存的文件不重复读
- 所有独立文件一次性并行写入，不"先试一个"
- 汇报项目状态前必须先读源文件，禁止凭记忆
- Prompt 迭代 2 次失败就诊断根因，不盲目重写
- 标准设置/路径只写一次，后续写"同上"

### 规则 2：批量操作

**解决什么问题：** Agent 一个一个改文件，浪费 N 轮对话。

**生效条件：** 当任务涉及 3 个以上独立输出文件时自动触发。

**核心内容：**
- N 个独立文件 = N 个并行 Write → 1 次 ls 验证，完成
- HTML 模板批改：先建设计模式 → 并行读所有源 → 并行写所有输出
- 跑代码前：检查所有 API 签名、列出所有要修的 bug，一口气修完

### 规则 3：会话管理

**解决什么问题：** 断点续传时 Agent 凭记忆汇报，数据前后矛盾。

**生效条件：** 每次会话开始和结束时自动触发。

**核心内容：**
- 磁盘是唯一真相源，任何时候汇报状态前先 `ls`
- 任何数字/状态/进度只在文件中声明一次，其他地方引用
- 改一个数字 → 同步更新 metadata JSON + CLAUDE.md + README.md
- 会话结束前跑 `sync_check.py` 验证一致性

### 规则 4：Prompt 六要素自检

**解决什么问题：** 图片/视频 prompt 缺关键信息，用户无法直接用，反复迭代。

**生效条件：** 输出任何图像/视频生成 prompt 前强制执行。

**核心内容：**
- ① 正向提示词 ② 负向提示词 ③ 参考图路径 ④ 预期画面描述
  ⑤ 模型设置 ⑥ 保存文件名
- 以上 6 项缺一不可，输出前逐项自检
- 每批 prompt 必须以 `①✓ ②✓ ③✓ ④✓ ⑤✓ ⑥✓` 结尾

### 规则 5：ML 训练启动

**解决什么问题：** 训练脚本启动失败 → 修一个 bug → 重启 → 又失败 → 循环。

**生效条件：** 任何 ML/LoRA/微调训练任务启动时触发。

**核心内容：**
- 写代码前先确认第三方库 API 签名
- 先建 venv 再写代码
- 8GB 显卡分阶段加载模型（缓存时 UNet 放 CPU）
- 读完完整 traceback，列出所有 bug，一次性全部修复，一次重启

### 规则 6：环境搭建

**解决什么问题：** 装依赖 → 报错 → 盲试修复 → 更多错误 → 无限循环。

**生效条件：** 任何 pip/conda/GPU 相关安装操作时触发。

**核心内容：**
- 装 GPU 工具前先验证 GPU 架构 × CUDA 版本 × PyTorch 版本的兼容性
- 环境修复最多 2 轮，第 3 轮必须问用户
- 社区整合包 = 提取模型 + 丢弃运行时 + 系统 Python 重装
- pip install 优先于源码编译

---

## 告诉 Agent 怎么用

这是这个工具集最核心的设计理念：**不需要用户学习规则，只需要用户告诉 Agent 一句话。**

### 场景 1：你刚克隆了这个仓库

**对 Agent 说：**
> 帮我把 claude-code-toolkit 安装到我的 Claude Code 里

Agent 会自己运行 `install.py`，把规则写入你的 `CLAUDE.md`。

### 场景 2：你已经在用，想检查效果

**对 Agent 说：**
> 跑一下 sync_check.py，看看有没有不一致的地方

Agent 会运行一致性检查，报告任何磁盘和文件声明之间的差异。

### 场景 3：你想给新项目也装上

**对 Agent 说：**
> 在当前项目安装 token 效率规则

Agent 会运行 `python scripts/install.py --project`。

### 场景 4：分享给同事

**对同事说：**
> 克隆这个仓库，然后告诉 Claude "帮我安装这个 toolkit"

同事不需要看任何文档。Agent 自己知道怎么装。

### Agent 可执行的关键指令

| 指令 | 效果 |
|------|------|
| `安装 claude-code-toolkit` | 运行 install.py |
| `检查项目一致性` | 运行 sync_check.py |
| `更新 toolkit 规则` | git pull + 重新安装 |
| `卸载 toolkit` | 删除 CLAUDE.md 中对应区块 |

---

## 常见问题

### Q: 这个工具集会不会和我的现有规则冲突？

不会。安装脚本会把规则块用标记（`<!-- <<< claude-code-toolkit -->>`）包裹起来，独立于你的其他规则。如果冲突，删除这个区块即可恢复。

### Q: 我需要用特定的模型吗？

不需要。这些规则适用于任何模型（Claude Opus/Sonnet/Haiku、DeepSeek 等）。规则是针对 Agent 的执行行为，不是针对特定模型的 prompt。

### Q: sync_check.py 是什么？

一个轻量验证脚本，检查项目中的数字声明是否与磁盘实际情况一致。比如你的文档写"已出 21 张图"但磁盘只有 18 张，它就会报警。

### Q: 怎么知道规则生效了？

下次启动 Claude Code 会话时，Agent 会在初始上下文中读取这些规则。你也可以问 Agent："你加载了哪些效率规则？"

### Q: 能只安装部分规则吗？

可以。不用 install.py，手动从 `rules/` 目录选择你需要的规则文件，复制到 CLAUDE.md 即可。

### Q: 支持 Windows 吗？

完全支持。install.py 纯 Python，shell 脚本也可以用 Git Bash 或 WSL 运行。

---

## 进阶定制

### 添加你自己的规则

1. 在 `rules/` 目录新建 `.md` 文件
2. 遵循模板格式：问题 → 检测 → 纠正
3. 重新运行 `install.py`
4. 新规则自动合并到 CLAUDE.md

### 规则模板

```markdown
# Rule XX: [规则名称]

> **Savings: ~XX%** | [一句话描述]

## The Problem
[具体描述什么问题，用什么方式检测]

## The Rules
[具体的规则内容，可操作、可验证]

## Measured Impact
[有数据就放数据，没有就放典型案例]
```

### 调整严格程度

如果你觉得某些规则太严格（比如"2 轮放弃原则"），可以在 CLAUDE.md 中修改对应区块的文字，把硬性规则改成建议性指导。

### 团队共享

将 `claude-code-toolkit/claude.md` 提交到团队仓库的根目录作为 `CLAUDE.md`，整个团队自动使用同一套效率规则。

---

## 项目信息

- **GitHub:** [github.com/qingfengyu153781-star/claude-code-toolkit](https://github.com/qingfengyu153781-star/claude-code-toolkit)
- **License:** MIT
- **作者:** 孙绍析
- **问题反馈:** [GitHub Issues](https://github.com/qingfengyu153781-star/claude-code-toolkit/issues)

---

*如果你觉得有用，请给仓库点个 Star ⭐，让更多人看到。*
