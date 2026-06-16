# Claude Code Toolkit

> 实战验证的 Claude Code 效率规则集。节省 50%+ Token，消灭重复调试，让 AI 编程更快。

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Stars](https://img.shields.io/github/stars/qingfengyu153781-star/claude-code-toolkit?style=social)](https://github.com/qingfengyu153781-star/claude-code-toolkit)

## 这是什么

200+ 小时 Claude Code 实战中总结的 **Token 效率规则**。每条规则都来自真实的错误——先踩坑，再写规则，靠规则避免重蹈覆辙。

**一句话：** 把这个装到你的 CLAUDE.md 里，Agent 自动变高效。

## 30 秒安装

```bash
# 方式 1：一键安装
curl -fsSL https://raw.githubusercontent.com/qingfengyu153781-star/claude-code-toolkit/main/scripts/install.sh | bash

# 方式 2：克隆安装
git clone https://github.com/qingfengyu153781-star/claude-code-toolkit.git
cd claude-code-toolkit
python scripts/install.py
```

## 效果

| 场景 | 之前 | 之后 |
|------|------|------|
| 批量改 10 个文件 | 12-15 轮对话 | 2-3 轮 |
| ML 训练启动 | 8 次重启 | 1 次 |
| 图片 prompt 生成 | 3-5 次迭代 | 1-2 次 |
| 会话断点续传 | 重新调查 | 直接继续 |

## 六条规则

| # | 规则 | 解决什么 |
|---|------|---------|
| 1 | Token 效率铁律 | 重复读文件、啰嗦输出 |
| 2 | 批量操作 | 一个一个改文件 |
| 3 | 会话管理 | 断点续传状态错乱 |
| 4 | Prompt 六要素 | 图片 prompt 缺信息反复迭代 |
| 5 | ML 训练启动 | 启动失败→修→重启→又失败 |
| 6 | 环境搭建 | 依赖地狱无限循环 |

## 怎么用

**不需要你学规则，告诉 Agent 一句话就行：**

> "帮我安装 claude-code-toolkit"

Agent 自己知道怎么装、怎么用。

## 完整文档

→ [操作手册（中文）](docs/operation-manual_zh.md)

## License

MIT — 随便用，随便改，保留 License 声明即可。

## Star 一下？

如果帮你省了 Token，点个 Star ⭐ 让更多人发现这个工具。
