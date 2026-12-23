"""Simulation panels for the indirect response model. No original artwork is used."""
import numpy as np
from matplotlib import pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import MaxNLocator

LABELS = dict(LPS='Endotoxin  ·  LPS', mRNA_R='TLR4 transcript', R='Free TLR4  ·  R',
              LPSR='Bound TLR4  ·  LPSR', DRstar='Active signal  ·  DR*',
              P='Pro-inflammatory  ·  P', A='Anti-inflammatory  ·  A', E='Energetic profile  ·  1/E')
FIGURES = {
    7: ('Reference response', ['dose1'], ['Unit initial input']),
    8: ('Initial input comparison', ['dose1', 'dose2', 'dose3', 'dose4'], ['1', '2', '3', '4']),
    9: ('Reduced endotoxin clearance', ['half_lps_clearance'], ['Half clearance']),
    10: ('Reduced signal turnover', ['half_signal_loss'], ['Half signal loss']),
    11: ('Rapid tolerance', ['rapid', 'rapid_control'], ['First input present', 'No first input']),
    12: ('Protective tolerance', ['protective', 'protective_control'], ['First input present', 'No first input']),
    13: ('Potentiation', ['potentiation', 'potentiation_control'], ['First input present', 'No first input'])}
TEAL, GOLD, SLATE, RED = '#006c72', '#b75b00', '#4a548e', '#be304c'


def render(t, trajectories, display, out):
    for f, (title, cases, legend) in FIGURES.items():
        states = list(LABELS) if f in (7, 9, 10) else list(LABELS)[4:]
        nrows = len(states)//2
        fig, axes = plt.subplots(nrows, 2, figsize=(7.35, nrows*1.86+1.12))
        height = fig.get_figheight()
        top = 1 - (.96 if len(cases) > 1 or f == 7 else .72)/height
        fig.subplots_adjust(left=.095, right=.95, bottom=.51/height, top=top, wspace=.31, hspace=.61)
        fig.text(.04, 1-.12/height, title, size=15, weight='bold', color='#173341', va='top')
        if len(cases) > 1:
            colors, styles = [TEAL, GOLD, SLATE, RED], ['-', '--', '-.', '--']
            handles = [Line2D([0], [0], color=colors[j], ls=styles[j], lw=2.1, label=l)
                       for j, l in enumerate(legend)]
            fig.legend(handles=handles, loc='upper left', bbox_to_anchor=(.031, 1-.404/height),
                       frameon=False, ncol=len(cases), fontsize=9.6, borderaxespad=0,
                       title='Initial LPS' if f == 8 else None, alignment='left')
            if f == 8:
                fig.subplots_adjust(top=1-1.215/height)
        else:
            colors, styles = [TEAL], ['-']
        if f == 7:
            handles = [Line2D([0], [0], color=TEAL, lw=2.1, label='Three-minute samples'),
                       Line2D([0], [0], color=GOLD, lw=1.5, ls='--', label='Hourly samples')]
            fig.legend(handles=handles, loc='upper left', bbox_to_anchor=(.031, 1-.404/height),
                       frameon=False, ncol=2, fontsize=9.6, borderaxespad=0)
        for j, (state, ax) in enumerate(zip(states, axes.flat)):
            ax.set_title(LABELS[state], fontsize=10.6, loc='left', pad=5, color='#183342', weight='bold')
            ax.set_xlim(0, 24)
            ax.set_xticks(np.arange(0, 25, 6))
            ax.yaxis.set_major_locator(MaxNLocator(nbins=4, min_n_ticks=3))
            ax.tick_params(length=2, labelsize=9, colors='#354850')
            ax.grid(axis='y', color='#d9e3e7', linewidth=.65)
            ax.set_axisbelow(True)
            ax.spines[['top','right']].set_visible(False)
            ax.spines[['left','bottom']].set_color('#9dabb2')
            if f > 10:
                event = 4 if f < 13 else .5
                ax.axvline(event, color='#8796a1', lw=.95, ls=':')
            for k, case in enumerate(cases):
                curve = display(trajectories[case], state)
                ax.plot(t, curve, color=colors[k], ls=styles[k], lw=1.9, solid_capstyle='round')
                if f == 7:
                    ax.plot(t[::20], curve[::20], ls='--', color=GOLD, lw=1.25)
            if ax.get_ylim()[0] < 0:
                ax.set_ylim(bottom=0)
        fig.supxlabel('Time (hours)', fontsize=10, y=.045/height)
        fig.savefig(out/f'simulation_fig{f}.png', dpi=148)
        plt.close(fig)
