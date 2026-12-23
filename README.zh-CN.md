# 订阅商业化 Skill · Subscription Monetization

**给订阅产品创始人、增长和支付团队用的 Codex Skill。** 把脱敏的实验汇总数据交给 Codex，就能比较两组扣除退款和履约成本后各赚了多少、什么条件下能打平，以及下一轮值得测什么。

[**安装到 Codex**](#安装) · [Skill 介绍](https://xzz12234.github.io/subscription-monetization-skill/#zh) · [在线试算](https://xzz12234.github.io/subscription-monetization-skill/#zh/offer) · [English](README.md)

[![模拟实验中付费率上升，每千名入组者的净贡献却下降](docs/skill-preview-zh.png)](https://xzz12234.github.io/subscription-monetization-skill/#zh)

## 可以问它什么

| 你要做的决定 | Skill 会核对什么 |
| --- | --- |
| 下一个付费新客最多能花多少钱？ | 按同一批新客的[投放回收](skills/subscription-monetization/references/feedback.md)测算可承受的 CAC，再单独看增量成本。 |
| 哪个国家、哪类素材值得继续投？ | 对比[市场差异](skills/subscription-monetization/references/markets.md)和[素材主题](skills/subscription-monetization/references/creative.md)，去掉花费最高的一条再看结果。 |
| 首周优惠和加购真的增收了吗？ | 对比[价格与商品组合](skills/subscription-monetization/references/offers.md)，计算少卖的原价单和后续续费。 |
| 广告平台报告的购买数涨了，为什么实收没跟上？ | 用[五项联合分析](skills/subscription-monetization/references/joint.md)核对归因、真实曝光、重复事件、支付结果和数据缺口。 |

装好后，在项目根目录打开 Codex，用上图的[模拟实验数据](examples/cohorts.csv)试一次。两组人数不同，需要折算成每千名入组者的贡献。样例没有广告费，无法推算实际获客成本。

```text
$subscription-monetization
帮我分析 examples/cohorts.csv。付费率从 4% 涨到 5%，值得全量上线吗？
算一下每千名入组用户的成本差异，告诉我什么证据会让你改变判断。
```

下次复盘还想用，可以去[仓库首页](https://github.com/xzz12234/subscription-monetization-skill)点 **Star** 收藏。

## 安装

需要 Python 3.9 或以上版本，仅使用标准库。可以克隆项目，也可以[下载 ZIP](https://github.com/xzz12234/subscription-monetization-skill/archive/refs/heads/main.zip) 并在解压后的项目根目录执行最后两条命令。

```sh
git clone https://github.com/xzz12234/subscription-monetization-skill.git
cd subscription-monetization-skill
python3 install.py
python3 install.py --verify
```

默认安装在 `~/.codex/skills/subscription-monetization`。配置了 `CODEX_HOME` 时会使用相应目录。若发现已有不同版本，安装会停止。请先将原目录移到技能目录外备份，再更新。

新建 Codex 会话，直接用中文提问，也可以显式指定技能。

```text
$subscription-monetization
两组各 100 笔合格失败订单，对照组原价 50 元恢复 12 笔，
实验组半价恢复 20 笔。值得放量吗？什么条件下能打平？
```

**示例判断**　恢复率从 12% 提高到 20%，实收却从 600 元降至 500 元。半价至少要恢复 24 笔才能追平。保留对照，再核算手续费、退款和后续续费价值。

## 先试三个例子

|入口|适合回答的问题|
|---|---|
|[首周优惠](https://xzz12234.github.io/subscription-monetization-skill/#zh/offer)|把首周转四周放在主报价里，最多可以少卖几份标准套餐？|
|[支付重试](https://xzz12234.github.io/subscription-monetization-skill/#zh/retry)|补收成功率从 12% 提升到 20%，折扣是否值得？|
|[组合包](https://xzz12234.github.io/subscription-monetization-skill/#zh/bundle)|组合包卖得好，原来的单品少卖了多少？|

修改网页中的数字，复制自动生成的问题到 Codex。下载项目后也可直接打开 `docs/index.html`。

## 独立计算

```sh
python3 skills/subscription-monetization/scripts/economics.py switch 100 30 40 80
python3 skills/subscription-monetization/scripts/economics.py retry 12 50 20 25
python3 skills/subscription-monetization/scripts/economics.py compare examples/cohorts.csv
```

[示例 CSV](examples/cohorts.csv) 中，两组规模不同，付费率从 4% 升至 5%，每千名入组者的贡献却从 1,300 美元降至 1,200 美元。由于没有填入可归因广告费，实际 CAC 保持未知。完整定义见[计量口径](skills/subscription-monetization/references/measurement.md)。

## 从广告花费算到实际收款

举个模拟例子。花 1,200 美元带来 20 名首次付费用户，35 天内扣广告费前贡献 1,500 美元。目标回收 1.2 倍时，每位新客成本上限是 62.50 美元。当前平均成本 60 美元，满足目标。如果再花 300 美元只增加 4 名新客，新增部分每客成本就到了 75 美元。

```sh
python3 skills/subscription-monetization/scripts/growth.py feedback USD 35 1200 20 1500 --target 1.2
python3 skills/subscription-monetization/scripts/growth.py creative examples/assets.csv
python3 skills/subscription-monetization/scripts/joint.py loss 200 80 15 30 20 10 5
```

可以分别查[国家与市场](skills/subscription-monetization/references/markets.md)、[素材主题](skills/subscription-monetization/references/creative.md)、[商品报价](skills/subscription-monetization/references/offers.md)和[投放回收](skills/subscription-monetization/references/feedback.md)。[五项联合分析](skills/subscription-monetization/references/joint.md)覆盖埋点审计、收入流失诊断、实验埋点设计、数据可信度和增收机会估算。计算器和手工核验可独立使用。可选的自动审计需要 Node.js 和本地兼容的 QA 技能。

## 八类实验

- 首购阶段看首期报价位置和价格拒绝后的精简方案。
- 结账阶段看支付授权复用、加购顺序和组合包对原单品的影响。
- 续费阶段看失败恢复、临时权益和取消挽留。

[技能](skills/subscription-monetization/SKILL.md)区分授权、开通权益和真实收款。只提供分析，不执行扣款、改价或发版。所有案例均为模拟数据。请使用匿名汇总数据，避免在公开讨论中提交客户资料、订单、凭据或真实导出文件。

运行测试可使用 `python3 -B -m unittest discover -s tests`。
