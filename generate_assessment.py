"""Calculate and plot the sustainability of native layer-1 currencies."""
import csv
import itertools
import math
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib import font_manager, rcParams
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / 'data'
OUTPUT_DIR = ROOT / 'outputs'


def economic(r, weights=(1/3, 1/3, 1/3), gref=2):
    F = float(r['permanent_security_issuance'])
    K = float(r['capital_efficiency'])
    Q = 1 / (1 + float(r['gross_issuance_pct']) / gref)
    return 100 * sum(w * x for w, x in zip(weights, (F, K, Q))), F, K, Q


def decentralization(r, cash=500, dw=.5, gp=1, k=5, hidden=0):
    p = sorted((float(x)/100 for x in r['shares_pct'].split(';')), reverse=True)
    H = sum(x*x for x in p[:k]) + hidden**2
    C = 200 + 5*float(r['ram_gb']) + 100*float(r['storage_tb'])
    G = float(r['governance_factor'])
    D = 100 * (1-math.sqrt(H))**dw * (G**gp/(1+C/cash))**(1-dw)
    return D, H, C


def read_csv(name):
    with (DATA_DIR / name).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def write_csv(name, fields, rows):
    with (OUTPUT_DIR / name).open('w', encoding='utf-8-sig', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def calculate(rows):
    scores = []
    for r in rows:
        s = {key: r[key] for key in ('sample_rank', 'market_rank', 'chain', 'consensus', 'market_cap_usd')}
        E, F, K, Q = economic(r)
        D, H, C = decentralization(r)
        s.update(E=E, D=D, F=F, K=K, Q=Q, gross_issuance_pct=float(r['gross_issuance_pct']),
                 HHI_top5=H, hardware_proxy_USD=C, governance_factor=float(r['governance_factor']))
        scores.append(s)
    fields = ['sample_rank','market_rank','chain','consensus','market_cap_usd','E','D','F','K','Q',
              'gross_issuance_pct','HHI_top5','hardware_proxy_USD','governance_factor']
    write_csv('assessment_scores.csv', fields, scores)
    return scores


def sensitivity(rows):
    weights = [tuple(x/10 for x in w) for w in itertools.product(range(2,7), repeat=3) if sum(w)==10]
    egrid = list(itertools.product(weights, (1,2,4)))
    dgrid = list(itertools.product((300,500,1000), (.35,.5,.65), (.5,1,1.5), (3,5), (0,.05,.1)))
    output = []
    for label,grid,fn in [('E',egrid,economic),('D',dgrid,decentralization)]:
        values = {r['chain']:[fn(r,*args)[0] for args in grid] for r in rows}
        for a,b in itertools.permutations(values,2):
            diffs = [x-y for x,y in zip(values[a],values[b])]
            output.append(dict(dimension=label,chain_a=a,chain_b=b,scenarios=len(grid),
                a_gt_b_fraction=sum(x>1e-9 for x in diffs)/len(grid),
                a_eq_b_fraction=sum(abs(x)<=1e-9 for x in diffs)/len(grid)))
    write_csv('assessment_sensitivity.csv', ['dimension','chain_a','chain_b','scenarios','a_gt_b_fraction','a_eq_b_fraction'], output)


def marker_area(market_cap_usd):
    # Scatter area in points²; square-root scaling avoids hiding smaller chains.
    return 40 * math.sqrt(float(market_cap_usd) / 5e9)


def plot(scores, *, english=False):
    cjk = None
    if not english:
        families = {f.name for f in font_manager.fontManager.ttflist}
        cjk = next((x for x in ('Noto Sans CJK SC', 'Microsoft YaHei', 'PingFang SC',
                                'Noto Sans CJK JP', 'SimHei') if x in families), None)
    zh = cjk is not None
    rcParams.update({'font.family': cjk or 'DejaVu Sans', 'axes.unicode_minus': False,
                     'svg.fonttype': 'path', 'savefig.facecolor': 'white'})
    T = lambda cn, en: cn if zh else en
    ink, sub, line = '#25343b', '#687780', '#cbd5d8'
    fig, ax = plt.subplots(figsize=(8.6, 9.0), dpi=160)
    fig.subplots_adjust(left=.115, right=.964, bottom=.18, top=.875)
    fig.text(.115, .966, T('去中心化货币的长期可持续性', 'Long-run sustainability of decentralized money'),
             fontsize=21 if zh else 19, weight='bold', color=ink, ha='left', va='top')
    fig.text(.115, .918, T('PoW/PoS 独立公链原生币流通市值前 10 名',
                          'Independent PoW/PoS chains · Top 10 by circulating market cap'),
             fontsize=14, color=sub, ha='left', va='top')

    for x, y, c in [(0, 50, '#faf4e8'), (50, 50, '#edf6f0'),
                    (0, 0, '#faf0ef'), (50, 0, '#f0f3f6')]:
        ax.add_patch(Rectangle((x, y), 50, 50, facecolor=c, edgecolor='none', zorder=0))
    ax.set(xlim=(0, 100), ylim=(0, 100), xticks=[0, 25, 50, 75, 100], yticks=[0, 25, 50, 75, 100])
    for p in [25, 75]:
        ax.axvline(p, color=line, linewidth=.7, alpha=.65, zorder=1)
        ax.axhline(p, color=line, linewidth=.7, alpha=.65, zorder=1)
    ax.axvline(50, color='#95a5ad', linewidth=1, linestyle=(0, (4, 4)), zorder=1)
    ax.axhline(50, color='#95a5ad', linewidth=1, linestyle=(0, (4, 4)), zorder=1)
    for side in ('top', 'right'):
        ax.spines[side].set_visible(False)
    for side in ('left', 'bottom'):
        ax.spines[side].set_color('#7d8b91')
        ax.spines[side].set_linewidth(.8)
    ax.tick_params(axis='both', length=0, pad=8, labelsize=14, colors=sub)
    ax.set_xlabel(T('经济可持续性', 'Economic sustainability'), fontsize=16, labelpad=12, color=ink)
    ax.set_ylabel(T('去中心化程度', 'Decentralization'), fontsize=16, labelpad=12, color=ink)
    ax.text(3, 96, T('经济受限', 'Economic constraints'), va='top', color=sub, fontsize=14)
    ax.text(97, 96, T('双维度较优', 'Stronger on both axes'), ha='right', va='top',
            color=sub, fontsize=14)
    ax.text(3, 4, T('双重短板', 'Dual constraints'), va='bottom', color=sub, fontsize=14)
    ax.text(97, 4, T('去中心化受限', 'Decentralization constraints'), ha='right', va='bottom',
            color=sub, fontsize=14)

    offsets = {'BTC': (-17, -1), 'ETH': (-16, 12), 'BNB': (-10, 0),
               'SOL': (9, -7), 'TRX': (9, 7), 'HYPE': (9, 0),
               'ZEC': (-11, -1), 'DOGE': (-8, -10), 'XMR': (7, 8), 'ADA': (6, -12)}
    for s in scores:
        name, e, d = s['chain'], s['E'], s['D']
        area = marker_area(s['market_cap_usd'])
        color = '#168278' if e >= 50 and d >= 50 else '#b27b29' if d >= 50 else '#59768e' if e >= 50 else '#b06b5d'
        is_pos = s['consensus'] == 'PoS'
        ax.scatter(e, d, s=area, facecolors='none' if is_pos else color,
                   edgecolors=color if is_pos else 'white', linewidths=1.35 if is_pos else .9,
                   alpha=.94, zorder=4)
        dx, dy = offsets.get(name, (8, 8))
        ax.annotate(name, (e, d), xytext=(dx, dy), textcoords='offset points',
                    ha='left' if dx >= 0 else 'right', va='center', fontsize=15.5,
                    color=ink, weight='medium', zorder=5)

    handles = [
        Line2D([], [], marker='o', linestyle='none', markersize=8, markerfacecolor=ink,
               markeredgecolor=ink, label='PoW'),
        Line2D([], [], marker='o', linestyle='none', markersize=8, markerfacecolor='none',
               markeredgecolor=ink, markeredgewidth=1.35, label='PoS'),
    ]
    fig.legend(handles=handles, loc='lower left', bbox_to_anchor=(ax.get_position().x0, .041),
               ncol=2, frameon=False, fontsize=14, labelcolor=ink,
               handlelength=.6, handletextpad=.55, columnspacing=1.4,
               borderpad=0, borderaxespad=0, alignment='left',
               title=T(r'圆面积 $\propto \sqrt{\mathdefault{流通市值}}$',
                       r'Circle area $\propto \sqrt{\mathdefault{circulating\ market\ cap}}$'),
               title_fontsize=14)
    stem = 'sustainability_quadrant_en' if english else 'sustainability_quadrant'
    for ext in ('png', 'svg'):
        fig.savefig(OUTPUT_DIR / f'{stem}.{ext}', dpi=320)
    plt.close(fig)


if __name__ == '__main__':
    inputs = {r['chain']: r for r in read_csv('assessment_inputs.csv')}
    rows = [inputs[s['chain']] | s for s in read_csv('market_cap_top10.csv')]
    OUTPUT_DIR.mkdir(exist_ok=True)
    scores = calculate(rows)
    sensitivity(rows)
    plot(scores)
    plot(scores, english=True)
    for s in scores:
        print(f"{s['chain']:5s} E={s['E']:6.2f} D={s['D']:6.2f}")
