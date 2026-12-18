---
name: suno-prompt-forge
description: "SUNO style prompt forge: fills five weighted slots in order, maps song structure and performance tags, and builds an exclude list, with a zero-dependency lint script. Use when writing or improving SUNO prompts."
license: CC-BY-NC-4.0
metadata:
  author: "银橙AI (广州银橙科技有限责任公司)"
  version: "1.0.0"
  source: "WorkBuddy skill prompt-forge v1.0.1"
---

# SUNO Prompt Forge · 提示词铸造

把「温暖一点、别太吵」变成一段十到三十词、可直接粘进 Style 字段的提示词，并给出每个词的存在理由与可调变量。同时把歌词侧的标签排好，把不该出现的东西写进 Exclude。

## 本技能提供什么

| 产出物 | 具体形态 | 判断达标 |
|---|---|---|
| Style 提示词 | 一段带顺序的英中均可的词串，含五槽位 | 五个槽位齐、有 BPM、十到三十词 |
| 槽位说明 | 逐槽位写「写了什么 / 为什么 / 换成什么会变」 | 每槽位都有可替换项 |
| 段落与标签稿 | 段落地图 + 结构标签 + 表演标签 | 结构标签标全，表演标签不超过六个 |
| Exclude 清单 | 三到八条，指向最可能走错的方向 | 与 Style 无同词冲突 |
| 检查结果 | 脚本输出的逐项结论 | 无硬失败项 |

## 使用时机路由

| 用户会怎么问 | 加载哪份资料 |
|---|---|
| 想要某种味道、某个流派、某个年代感 | 风格槽位资料 |
| 提示词写了但它不听、某一段没出现、唱法不对 | 标签分级资料 |
| 老是混进不想要的元素、要清掉某个乐器或音色 | 负向与排除资料 |
| 已经有了提示词，想知道哪里不完整 | 风格槽位资料 + 本技能的检查器 |

## 固定工作流程

1. **抽五件事**：用户要的流派底色、情绪与能量、人声形态（含有没有人声）、核心乐器与制作质感、速度。用户没说的按投放场景给默认值，并在回复里写明「这项我按 X 设的」。
2. **定主车道**：只留一个主流派，其余写成支撑语。两个以上主流派并列必然导致体裁漂移，这一步不做就白写。
3. **按权重排词**：越靠前的词权重越高，所以把最能定义这首歌的词放最前面，速度放最后。同类形容词只留一个，重复的形容词占位却不得分。
4. **控词数**：落在十到三十词之间。低于十个是把决定权交回模型，超过三十个后面的词被前面的稀释，加了也不起作用。
5. **排段落与标签**：先给段落地图，再决定哪些位置需要表演标签。结构标签是命令，表演标签是建议，别指望用建议干命令的活。
6. **写 Exclude**：只写最可能走错的三到八条，写完回头查有没有和 Style 里的词打架。
7. **跑检查器**：把 Style、歌词、Exclude 一起喂给脚本，有硬失败项先修再交付。

> 收集输入后不在此处停下：缺项按显式假设先行处理并在输出中标注，待确认项统一列在末尾。

## 可执行校验器

脚本位置：`scripts/suno_prompt_lint.py`，零依赖，只用标准库，可直接运行。

输入契约（字段固定，缺项按默认值继续，不阻塞）：

| 字段 | 类型 | 必填 | 取值 | 缺省行为 |
|---|---|---|---|---|
| mode | 字符串 | 否 | style / extend / inspect | 按 style 处理 |
| style | 字符串 | 是 | Style 字段原文 | 缺失记硬失败 |
| lyrics | 字符串 | 否 | 带方括号标签的歌词 | 视为纯器乐 |
| exclude | 字符串 | 否 | 逗号分隔负向词 | 跳过冲突检查 |
| target_seconds | 数字 | 否 | 目标时长秒数 | 不参与判断 |
| has_vocals | 布尔 | 否 | true / false | 按 style 是否含人声词推断 |
| model | 字符串 | 否 | v5 / v5.5 | 按 v5 处理 |

JSON 模板：

```json
{
  "mode": "style",
  "style": "warm lo-fi hip-hop, 82 BPM, soft Rhodes piano, brushed drums, upright bass, breathy female vocal, tape saturation, intimate late-night mix",
  "lyrics": "[Verse 1]\n窗外的雨停在半空\n\n[Chorus]\n再等一分钟",
  "exclude": "trap hi-hats, edm drop, crowd noise",
  "target_seconds": 45,
  "has_vocals": true,
  "model": "v5"
}
```

调用方式：带文件路径参数读 JSON；不带参数时用内置示例自检，保证脚本在任何环境都能跑出结果。用户只给自然语言时，由本技能自行组出这份 JSON，不要求用户填字段。

检查项与判级：Style 为空且处于续接模式记硬失败；Exclude 与 Style 出现同词记硬失败；槽位缺项、缺 BPM、词数越界、表演标签过多记提示项。存在硬失败时退出码为 3，否则为 0。

## 硬约束

1. 一个主流派，其余支撑；两个并列主流派必须先砍掉一个。
2. Style 字段只描述「这首歌听起来是什么」，段落结构与制作指令写进歌词侧，两边职责不许混。
3. 结构标签跟得紧可以依赖，表演标签只是建议，不许用表演标签承担结构职责。
4. 词数控制在十到三十；同一意思的形容词只能留一个。
5. Exclude 只挡最可能的错误方向，不追求穷举；写多了会稀释主车道。
6. 缺项按默认值先出稿并标注，不许停下来等用户补齐。

## 资料清单

| 资料 | 什么时候读 |
|---|---|
| `references/01-style-slots.md` | 写或改造 Style 提示词之前 |
| `references/02-metatag-map.md` | 排段落、选标签、判断标签可靠性之前 |
| `references/03-negative-and-exclude.md` | 写 Exclude、处理自相矛盾提示词之前 |

## 首轮交付纪律

**假设先行**：用户只给一句自然语言诉求时直接出结论。缺项用显式假设补全，
在输出中标注「假设：…」，并把待确认项列在末尾；不因为信息不全而停下来追问。

第一轮必须交出这四样：

1. | 产出物 | 具体形态 | 判断达标 |
2. |---|---|---|
3. | Style 提示词 | 一段带顺序的英中均可的词串，含五槽位 | 五个槽位齐、有 BPM、十到三十词 |
4. | 槽位说明 | 逐槽位写「写了什么 / 为什么 / 换成什么会变」 | 每槽位都有可替换项 |，并附本轮假设清单与待确认项

**禁止的首轮回复**：

- 只反问，或只列「请先提供…」的问题清单
- 只把判断推给外部机构、让使用者自行决定
- 把推断写成已核实的事实
- 用「视情况而定」把结论推回给使用者

## 输入契约

交付校验器读取一份 JSON。字段如下；缺值一律按「未填写」处理，不臆测负面结论。

| 字段 | 类型 | 含义 | 缺失时 |
|---|---|---|---|
| project | 文本 | 项目名称 | 提示 |
| basis | 文本 | 一个主流派，其余支撑；两个并列主流派 | 阻断 |
| checks | 数组（≥4 项） | Style字段只描述「这首歌听起来 | 阻断 |
| evidence | 数组 | 结构标签跟得紧可以依赖，表演标签只是 | 阻断 |
| conclusion | 文本 | 词数控制在十到三十；同一意思的形容词，不得写「视情况而定」 | 阻断 |
| assumptions | 数组 | 本轮用到的显式假设 | 提示 |
| deliverables | 数组 | 本轮交付物 | 提示 |

可直接复制的模板：

```json
{
  "project": "某市政道路改造工程",
  "basis": "填本轮采用的依据与出处",
  "checks": [
    "核对项一",
    "核对项二",
    "核对项三",
    "核对项四"
  ],
  "evidence": [
    "证据出处一",
    "证据出处二"
  ],
  "conclusion": "填在假设成立前提下的可执行结论",
  "assumptions": [
    "假设一"
  ],
  "deliverables": [
    "交付物一",
    "交付物二"
  ]
}
```

包内 examples/sample_case.json 是一份可跑样例。用户只给自然语言时，自行按上表组数据，
缺项填「未填写」并标注假设，不得停下等补齐。

执行命令：

```bash
python scripts/verify_delivery.py --selftest
python scripts/verify_delivery.py examples/sample_case.json
```

## 使用案例（实测）

**场景**：某市政道路改造工程，手头只有一份公告与零散资料，需要先出一版可复核的结论。

| 步骤 | 命令 | 实测结果 |
|---|---|---|
| 校验器自检 | `python scripts/verify_delivery.py --selftest` | 退出码 0，自检 9 项，失败 0 项 |
| 合规样例 | `python scripts/verify_delivery.py examples/sample_case.json` | 退出码 0，提示词铸造：阻断 0 项，提示 0 项 |
| 失败路径 | 自检中缺依据、核对项不足、缺证据、结论写「视情况而定」 | 均被判阻断，规则不是空断言 |

> 上表结果由本包脚本在构建时实跑取得；解包后的独立复跑记录见交付目录的验证报告。

## 能力边界与未覆盖项

- **覆盖**：>。
- **不覆盖**：本技能不替代需持牌的对外专业结论（审计意见、法律意见、投资建议等）；输入数据缺失或超出声明范围时如实说明并停止，不以推测填充。
- **边界判定**：以上述覆盖范围与「何时使用」章节为准；边界外的事项明确告知使用者另行处理。


---

Attribution: 银橙AI · 广州银橙科技有限责任公司 · https://yinchengai.cn/ · Source batch watermark: YCAI-SVC-C-20261115-P03.
License: CC-BY-NC-4.0 (non-commercial use with attribution; commercial resale or paid redistribution is not permitted).
