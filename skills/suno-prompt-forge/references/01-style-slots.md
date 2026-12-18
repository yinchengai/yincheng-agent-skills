# 01 · 风格提示词的五个槽位

## 要看什么

Style 字段不是许愿池，是一份**按权重排序的规格书**。模型对靠前的词更敏感，所以顺序本身就是信息。

| 顺序 | 槽位 | 要回答的问题 | 典型写法 |
|---|---|---|---|
| 1 | 流派与子流派 | 这是什么歌 | warm lo-fi hip-hop、modern roots reggae |
| 2 | 情绪与能量 | 听起来什么感觉、多大劲 | melancholic and unhurried、uplifting chorus |
| 3 | 人声特质 | 谁在唱、怎么唱、有没有人声 | breathy female vocal、weathered baritone、instrumental |
| 4 | 核心乐器与制作质感 | 靠什么撑起来、混音什么质感 | soft Rhodes piano、brushed drums、tape saturation |
| 5 | 速度 | 多快 | 82 BPM、mid-tempo、half-time |

## 怎么做

### 第 1 步：先锁定主车道

一个主流派 + 两三个支撑语。支撑语的作用是修饰主车道，不是并联第二个流派。

| 写法 | 结果 |
|---|---|
| reggae, pop, trap, gospel, cinematic, epic, catchy | 六个方向并列，模型任选，体裁必然漂移 |
| modern roots reggae with hip-hop drums and gospel backing vocals | 主车道明确，支撑语各归其位 |

判断标准：如果说不清「这首歌主要是哪一种」，说明还没定主车道，先定再写。

### 第 2 步：按顺序填五个槽位

- **流派**放第一位，它决定了后面所有词的解释框架。
- **情绪**用一到两个词，不要用同义词串。melancholic、sad、sorrowful、downbeat 是同一个指令说四遍，占位不得分。
- **人声**必须明确写有人声还是器乐。器乐要写 instrumental，因为不写时模型默认可能加人声。
- **乐器**给两到四个具名乐器或音色，具名比抽象有效：brushed drums 优于 soft percussion，pedal steel 优于 country flavor。
- **速度**放最后，给数字比给感觉稳，BPM 数字是最强约束之一。

### 第 3 步：控制词数

| 词数 | 结果 | 处置 |
|---|---|---|
| 少于 8 | 大部分决定交回模型，每次结果差异大 | 补槽位，尤其是速度与乐器 |
| 10 到 30 | 约束足够又不过度稀释 | 目标区间 |
| 超过 30 | 后段词被前段稀释，加了也不生效 | 砍掉重复形容词与装饰性行话 |

### 第 4 步：删三类词

| 类型 | 例子 | 为什么删 |
|---|---|---|
| 同义堆叠 | sad, sorrowful, downbeat | 一个指令重复三遍，白占权重 |
| 装饰性行话 | professional、high quality、masterpiece | 无法映射到可听特征 |
| 与主车道冲突的形容词 | sparse minimal 混 dense wall of sound | 模型会任选一边，结果随机 |

### 第 5 步：按投放场景选默认值

用户说不清时，用这张表补默认，并在回复里写明用了哪个默认。

| 场景 | 流派偏向 | 速度 | 人声 | 制作质感 |
|---|---|---|---|---|
| 口播垫乐 | lo-fi、ambient pop | 70 到 90 BPM | instrumental | 中频留白、人声不抢 |
| 情绪短片 | cinematic、post-rock | 60 到 80 BPM | instrumental 或哼唱 | 宽混响、渐进层次 |
| 带货卡点 | funk、city pop、disco | 100 到 120 BPM | 可有短句人声 | 干净、鼓组突出 |
| 品牌片头 | cinematic、orchestral hybrid | 不限，前四秒要有钩子 | instrumental | 强低频、短促收尾 |

## 强弱的差别长什么样

同一诉求的两种写法：

| 版本 | 原文 | 问题 |
|---|---|---|
| 弱 | a warm song with guitar, not too loud | 六项决定全交回模型，warm 与 not too loud 也无法映射 |
| 强 | warm lo-fi folk, intimate and unhurried, soft fingerpicked guitar, brushed shaker, close-mic female vocal, tape hiss, 76 BPM | 五槽齐、有具名乐器、有速度、有一个明确主车道 |

## 硬约束

1. 五个槽位缺一项就算欠约束，缺速度与缺乐器的影响最大。
2. 段落结构与制作指令不写进 Style 字段，两边职责必须分开。
3. 同义形容词只留一个，重复视为占用权重的错误。
4. BPM 用数字表达，不用「快一点」「慢一点」。
5. 器乐作品必须显式写 instrumental，避免默认加人声。

## 自检清单

- 只有一条主车道，其余词都在修饰它
- 五个槽位无缺项
- 词数落在十到三十
- 没有同义堆叠、装饰性行话、互相打架的形容词
- 有 BPM 数字
- 有人声或 instrumental 的明确表态
