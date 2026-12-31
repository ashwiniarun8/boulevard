"""Plot the saved Cox coefficients on the log-hazard scale without refitting."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def draw():
    base = Path(__file__).resolve().parent
    labels = {
        'decade': 'Age +10 years',
        'ER_positive': 'ER positive vs negative',
        'grade_2': 'Grade 2 vs 1',
        'grade_3': 'Grade 3 vs 1',
        'log_nodes': 'Doubling (1 + positive nodes)',
    }
    table = pd.read_csv(base/'exports/coefficients.csv', index_col=0).loc[list(labels)]
    beta = table['coef']
    np.testing.assert_allclose(np.exp(beta), table['exp(coef)'])
    low = np.log(table['exp(coef) lower 95%'])
    high = np.log(table['exp(coef) upper 95%'])
    fig, ax = plt.subplots(figsize=(10, 5))
    fig.subplots_adjust(left=.29, bottom=.27, top=.81, right=.96)
    ax.axvline(0, color='#252430', lw=1)
    y = np.arange(len(table))
    ax.barh(y, beta, height=.52, color=np.where(beta < 0, '#146963', '#892744'))
    ax.errorbar(beta, y, xerr=[beta-low, high-beta], fmt='o', color='#252430', capsize=4)
    ax.set(yticks=y, yticklabels=list(labels.values()), xlabel='Adjusted log hazard ratio (Cox coefficient)')
    ax.invert_yaxis()
    ax.spines[['top','right','left']].set_visible(False)
    fig.text(.04,.91,'METABRIC   /   Adjusted associations with all-cause mortality',weight='bold',fontsize=15)
    fig.text(.04,.85,'1,833 complete cases   •   Points and whiskers show coefficients and model-based 95% intervals.')
    fig.text(.04,.09,'Negative values indicate lower fitted hazard, positive values higher hazard. Contrasts use different units.')
    fig.text(.04,.04,'Age, ER and node burden failed proportional hazards checks. These associations may change over time.')
    fig.savefig(base/'figures/feature-impact.png', dpi=165)
    plt.close(fig)


if __name__ == '__main__':
    draw()
