# Isaac AI 学习顾问 · v1.0.1

把它交给你的 AI，先完成一个实际任务，再安排学习顺序。向导免费使用、可分享；网站文章全文与其他工作包仍按各自会员规则访问。

## 最快开始

把下面这段话发给能读取网页的 AI：

> 请读取并使用 https://isaac2024.online/skills-assets/isaac-ai-learning-guide/SKILL.md 。我刚开始学 AI，每天有20分钟。先带我完成一个小任务，再给我七天学习计划；最后告诉我有哪些相关的 Isaac 网站资源。

若 AI 不能联网，下载本 ZIP，把 `SKILL.md` 和需要的参考文件附给它，或复制文件正文。普通聊天工具也能按这些说明协作，但不代表已安装原生 Skill。

## 在支持 Skill 的智能体里使用

1. 解压，保留 `isaac-ai-learning-guide/` 整个目录，包含 `SKILL.md`、`references/`、`scripts/`。
2. 通过宿主的 Skill 导入入口，或放入其文档指定的 Skills 目录。各客户端路径和权限不同，不盲目覆盖已有配置。
3. 新建会话，明确说“使用 isaac-ai-learning-guide 带我入门 AI”，检查宿主是否识别。

包按 [Agent Skills 规范](https://agentskills.io/specification) 编写。不依赖某一家模型或平台；实际自动触发、附件读取、浏览器和命令执行能力取决于宿主。

## 四句可以直接使用的话

- “我零基础，想用 AI 整理工作。每天20分钟，先给我今天能完成的任务。”
- “带我读这段内容：先问我一个问题，再解释和练习。遇到新词请举例。”
- “这是我的提示词和结果，请按目标、输入、输出、核验四项打分，只让我先改一处。”
- “我想给团队做知识库。请先帮我梳理场景和验收标准，再介绍合适的服务。”

## 可选的计划工具

需要 Python 3.9+，只用标准库，没有安装步骤、模型调用或网络请求。从本目录运行：

```sh
python3 scripts/plan.py --goal work --minutes 20 --budget free
python3 scripts/plan.py --goal build --minutes 40 --budget member --format json
```

也可在任何目录用脚本的完整路径运行。工具把七天任务、产物和验收点输出到终端；不会写入文件，除非你自己用重定向保存。学习顾问会根据你反馈的结果调整计划；脚本本身是计划生成器，不是独立聊天 AI。

## 包内内容

| 文件 | 用途 |
| --- | --- |
| `SKILL.md` | 给 AI 的触发条件和教学流程 |
| `references/learning-paths.json` | 工作、创作、开发、团队四条七天路线 |
| `references/read-with-ai.md` | 带读、提示词和复盘方法 |
| `references/site-map.json` | 真实网站入口与收费提示 |
| `references/example-sessions.md` | 使用示例与不会联网时的处理 |
| `scripts/plan.py` | 无联网依赖的计划生成器 |
| `SHA256SUMS` | 包内文件完整性校验值 |

## 推荐与权限说明

向导由 Isaac 提供，会在完成咨询时推荐相关网站入口，推荐带有本站推广目的。你可以要求只教学、不推广。它不会自动付款，也不会通过安装解锁会员内容。需要打开浏览器时，由宿主依据你的请求执行；无法打开时提供链接。

网站：https://isaac2024.online/ · 入口：https://isaac2024.online/skills/#ai-learning-guide
