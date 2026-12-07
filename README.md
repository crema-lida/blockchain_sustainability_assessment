# 去中心化货币的长期可持续性

[English](./README.en.md)

![主流公链在经济可持续性与去中心化程度上的分布](./outputs/sustainability_quadrant.png)

## 评价方法

### 经济可持续性

经济可持续性考察低手续费下安全激励能否持续、共识如何使用资本，以及协议发行带来的稀释。三项等权计分。

```math
E = \frac{100}{3}
\left(
  \underbrace{F}_{\text{安全融资持续性}}
  + \underbrace{K}_{\text{安全资本效率}}
  + \underbrace{Q}_{\text{货币稀缺性}}
\right).
```

**安全融资持续性** $`F`$ 按现行协议的新增发行补贴能否长期持续赋值。

| $`F`$ | 补贴规则 |
| --- | --- |
| 1.00 | 现行规则设有无限期的新增发行补贴 |
| 0.00 | 新增发行补贴有限或为零 |

**安全资本效率** $`K`$ 按共识机制及其能否罚没质押本金赋值。

| $`K`$ | 共识机制 |
| --- | --- |
| 1.00 | 权益证明（PoS），协议可罚没质押本金 |
| 0.50 | 权益证明（PoS），协议未设置本金罚没 |
| 0.00 | 工作量证明（PoW） |

**货币稀缺性**按 $`Q=1/(1+g/2)`$ 计算。$`g`$ 为现行机制在当前基准规模下的长期毛发行率，有限补贴按耗尽后的 0% 计。代入时将 2% 写作 $`g=2`$，此时 $`Q=0.5`$。

### 去中心化程度

```math
D = 100 \sqrt{
  \underbrace{\left(1-\sqrt{H_5}\right)}_{\text{共识权力分散}}
  \,\cdot\,
  \underbrace{\frac{G}{1+C/500}}_{\text{治理与独立验证}}
}.
```

**共识权力分散**用集中度 $`H_5=\sum_{i=1}^{5}s_i^2`$ 计算。$`s_i`$ 为已识别的前五大控制主体各自的份额，以 0 到 1 的小数表示。同一运营方的节点归并。份额越集中，$`H_5`$ 越大，分散因子越小。

**治理与独立验证**取决于治理系数 $`G`$ 和节点硬件成本 $`C`$。治理系数按规则变更机制和核心验证软件的开放性赋值。

| $`G`$ | 治理结构 |
| --- | --- |
| 1.00 | 开源，协议变更通过社会共识形成 |
| 0.75 | 有正式的方向性币权表决、多方治理制衡，或依赖单一主要商业客户端 |
| 0.50 | 单一币权治理体系可直接修改发行或销毁规则 |
| 0.25 | 核心验证软件闭源 |

**节点硬件成本**采用 $`C=200+5R+100S`$，以美元计。其中 200 为基础成本，$`R`$ 为内存（GB），每 GB 按 5 美元折算。$`S`$ 为存储（TB），每 TB 按 100 美元折算。500 美元是硬件折减的参考值，$`C=500`$ 时，公式中的治理与独立验证因子为 $`G/2`$。

## 数据说明

样本为采用 PoW 或 PoS 的独立 L1 原生币，按 2026 年 12 月 6 日的流通市值取前 10 名。PoS 入选依据是质押参与决定现行的出块者选举或共识权重。PoW 用实心圆表示，PoS 用空心圆表示。圆面积与流通市值的平方根成正比，50 分为象限分界。[CoinMarketCap 历史快照](https://coinmarketcap.com/historical/20261206/) · [样本与市值](./data/market_cap_top10.csv)

集中度优先采用可归属的矿池出块份额、算力份额或共识权重。BNB 和 TRX 分别用活跃质押与选举票数衡量席位选举影响力。各链的观测窗口、归并依据和节点配置见输入表。[评分输入](./data/assessment_inputs.csv) · [控制主体份额](./data/control_group_shares.csv) · [评分结果](./outputs/assessment_scores.csv)

## 参考文献

- Budish, E. (2025). *Trust at Scale: The Economic Limits of Cryptocurrencies and Blockchains*. The Quarterly Journal of Economics, 140(1), 1–62. 讨论维持共识的持续成本，以及质押罚没提高攻击成本的条件。[DOI](https://doi.org/10.1093/qje/qjae033)
- John, K., Rivera, T. J., & Saleh, F. (2025). *Proof-of-Work versus Proof-of-Stake: A Comparative Economic Analysis*. The Review of Financial Studies, 38(7), 1955–2004. 在可比网络的均衡模型中，分析资本机会成本、硬件折旧和能源消耗如何影响共识安全。[DOI](https://doi.org/10.1093/rfs/hhaf013)
- Puell, D., Hadi, R., & CryptoVizArt. (2026). *The Decentralization Spectrum: Design Tradeoffs in Digital Assets*. ARK Invest 与 Glassnode 联合研究报告。以 BTC、ETH 和 SOL 为例，比较独立验证成本、共识权力分布和治理机制。[报告发布页](https://research.glassnode.com/ark-invest-glassnode-the-decentralization-spectrum/)
