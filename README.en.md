# Long-run sustainability of decentralized money

[中文](./README.md)

![Economic sustainability and decentralization of the top 10 independent PoW and PoS chains](./outputs/sustainability_quadrant_en.png)

## Methodology

### Economic sustainability

Economic sustainability measures whether security incentives can persist when transaction fees are low, how consensus uses capital, and how much dilution comes from protocol issuance. The three components carry equal weight.

```math
E = \frac{100}{3}
\left(
  \underbrace{F}_{\text{Security funding durability}}
  + \underbrace{K}_{\text{Security capital efficiency}}
  + \underbrace{Q}_{\text{Monetary scarcity}}
\right).
```

**Security funding durability** $`F`$ reflects whether the current protocol can fund security indefinitely through new issuance.

| $`F`$ | Subsidy rule |
| --- | --- |
| 1.00 | The current protocol provides an indefinite subsidy funded by new issuance |
| 0.00 | The subsidy funded by new issuance is finite or zero |

**Security capital efficiency** $`K`$ depends on the consensus mechanism and whether the protocol can slash staked principal.

| $`K`$ | Consensus mechanism |
| --- | --- |
| 1.00 | Proof of stake (PoS) with protocol-level slashing of staked principal |
| 0.50 | Proof of stake (PoS) without slashing of staked principal |
| 0.00 | Proof of work (PoW) |

**Monetary scarcity** is calculated as $`Q=1/(1+g/2)`$. Here $`g`$ is the long-run gross issuance rate under the current protocol at the current baseline scale. A finite subsidy is assigned a 0% rate after it runs out. Enter the rate in percentage points. For example, 2% gives $`g=2`$ and $`Q=0.5`$.

### Decentralization

```math
D = 100 \sqrt{
  \underbrace{\left(1-\sqrt{H_5}\right)}_{\text{Distribution of consensus power}}
  \,\cdot\,
  \underbrace{\frac{G}{1+C/500}}_{\text{Governance and independent verification}}
}.
```

**Distribution of consensus power** is based on the concentration measure $`H_5=\sum_{i=1}^{5}s_i^2`$. Each $`s_i`$ is the share of one of the five largest identifiable controlling entities, expressed as a fraction between 0 and 1. Nodes run by the same operator are grouped together. Greater concentration raises $`H_5`$ and lowers the distribution factor.

**Governance and independent verification** depend on the governance factor $`G`$ and the hardware cost $`C`$ of running a node. The governance factor reflects how protocol rules change and whether core validation software is open source.

| $`G`$ | Governance structure |
| --- | --- |
| 1.00 | Open source, with protocol changes decided through social consensus |
| 0.75 | Formal token-weighted signaling, checks among multiple governing parties, or reliance on a single dominant commercial client |
| 0.50 | A single token-weighted governance system can directly change issuance or burn rules |
| 0.25 | Core validation software is closed source |

**Node hardware cost** is estimated in US dollars as $`C=200+5R+100S`$. The base cost is 200 USD. Memory $`R`$ is priced at 5 USD per GB and storage $`S`$ at 100 USD per TB. At the 500 USD hardware benchmark, the governance and independent verification factor is $`G/2`$.

## Data

The sample consists of the 10 largest native coins of independent layer-1 PoW or PoS blockchains by circulating market capitalization on December 6, 2026. A PoS chain qualifies if stake helps determine block producer selection or consensus weight under the current protocol. Filled circles indicate PoW and hollow circles indicate PoS. Circle area is proportional to the square root of circulating market capitalization. The quadrant boundaries are at 50 on both axes. [CoinMarketCap historical snapshot](https://coinmarketcap.com/historical/20261206/) · [Sample and market capitalization](./data/market_cap_top10.csv)

Concentration estimates use attributable mining pool shares of blocks or hash rate, or identifiable consensus weights, where available. For BNB and TRX, active stake and election votes, respectively, measure influence over validator seat elections. The input table gives the observation windows, grouping criteria, and node hardware requirements for each chain. [Scoring inputs](./data/assessment_inputs.csv) · [Shares by controlling entity](./data/control_group_shares.csv) · [Scores](./outputs/assessment_scores.csv)

## References

- Budish, E. (2025). *Trust at Scale: The Economic Limits of Cryptocurrencies and Blockchains*. The Quarterly Journal of Economics, 140(1), 1–62. Discusses the recurring cost of maintaining consensus and when slashing can raise the cost of an attack. [DOI](https://doi.org/10.1093/qje/qjae033)
- John, K., Rivera, T. J., & Saleh, F. (2025). *Proof-of-Work versus Proof-of-Stake: A Comparative Economic Analysis*. The Review of Financial Studies, 38(7), 1955–2004. Uses an equilibrium model of comparable networks to examine how the opportunity cost of capital, hardware depreciation, and energy consumption affect consensus security. [DOI](https://doi.org/10.1093/rfs/hhaf013)
- Puell, D., Hadi, R., & CryptoVizArt. (2026). *The Decentralization Spectrum: Design Tradeoffs in Digital Assets*. Joint research report by ARK Invest and Glassnode. Compares the cost of independent verification, the distribution of consensus power, and governance in BTC, ETH, and SOL. [Report](https://research.glassnode.com/ark-invest-glassnode-the-decentralization-spectrum/)
