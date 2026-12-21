"""Plot reconstructed mean CORT and print relative peak-to-trough changes."""
import json
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

data = json.loads(Path(__file__).with_name('population.json').read_text())
routes = [('iv', 'IV bolus', '#006f77'), ('fast', 'Fast oral', '#3b59ac'),
          ('slow', 'Slow oral', '#bb4834')]
clock = np.arange(240)/10
fig, axes = plt.subplots(2, 2, figsize=(10, 6.3), sharex=True,
                         sharey='row', layout='constrained')
for row, sex in enumerate(('male', 'female')):
    for col, hour in enumerate((8, 20)):
        ax = axes[row, col]
        ax.plot(clock, data['iv_'+sex]['baseline'], '--', color='#313944',
                label='Untreated', lw=2)
        for route, label, color in routes:
            group = data[route+'_'+sex]
            y = group[str(hour)]
            change = 100*(np.ptp(y)/np.ptp(group['baseline'])-1)
            print(sex, route, hour, f'{change:+.2f}')
            ax.plot(clock, y, color=color, label=label)
        ax.axvline(hour, lw=1, color='#586472', linestyle=':')
        ax.set_title(f'{sex.title()} · daily dosing at {hour:02d}:00', loc='left')
        ax.set(xticks=range(0,25,4), xlim=(0,24), ylim=(0,None))
        ax.grid(alpha=.16)
        if not col:
            ax.set_ylabel('Mean CORT (model units)')
        if row:
            ax.set_xlabel('Clock hour')
fig.legend(*axes[0,0].get_legend_handles_labels(), loc='outside upper center',
           ncol=4, frameon=False)
fig.savefig('simulation_fig4b.png', dpi=145)
