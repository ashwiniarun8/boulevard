"""Rebuild aggregate exhibits from the verified Kaggle release."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent/'src'))
from matter_of_time.analysis import (read, prepare, analyse, TIME, AGE, ER, NODES, GRADE)
import matplotlib.pyplot as plt
import numpy as np
from lifelines.plotting import add_at_risk_counts

HASH = '6d5778b4199d285652bdb288f832e510fea93abb1ffaa7b0fc0b6a9ccafba37e'
ink, wine, teal = '#242331','#892744','#146963'
plt.rcParams.update({'axes.spines.top':False,'axes.spines.right':False,
                     'axes.titleweight':'bold','axes.titlecolor':ink,'font.size':10})


def save(fig, name):
    fig.savefig('figures/'+name+'.png',dpi=165,bbox_inches='tight')
    plt.close(fig)


def run(path):
    raw,digest=read(path)
    if digest != HASH:
        raise ValueError('Different CSV release. Verify schema and endpoint before reuse.')
    d=prepare(raw)
    curves,test,x,model,ph=analyse(d)
    for folder in ['exports','figures']:
        Path(folder).mkdir(exist_ok=True)
    schema=['# Field inventory','', 'Counts before exclusions. Types are pandas storage types.','',
            '| Field | Type | Missing | Distinct observed |','|---|---|---:|---:|']
    for k,s in raw.items():
        schema.append(f'| {k} | {s.dtype} | {s.isna().sum()} | {s.nunique()} |')
    Path('exports/schema.md').write_text('\n'.join(schema))
    fig,ax=plt.subplots(2,2,figsize=(11,7),layout='constrained')
    for a,col,title,label in [(ax[0,0],TIME,'Recorded duration','Months to death or last contact'),
                              (ax[0,1],AGE,'Age at diagnosis','Years')]:
        a.hist(d[col],bins=24,color=teal,edgecolor='white')
        a.set(title=title,xlabel=label,ylabel='People')
    a=ax[1,0]
    for code,label,color in [(0,'Censored',teal),(1,'Death',wine)]:
        counts=d[d.event==code].groupby(ER).size()
        a.bar(np.arange(2)+.36*code,counts.values,width=.36,label=label,color=color)
    a.set(xticks=[.18,1.18],xticklabels=counts.index,title='Endpoint by receptor group',
          xlabel='ER status',ylabel='People')
    a.legend()
    a=ax[1,1]
    missing=raw.isna().sum().nlargest(5).sort_values()
    a.barh(missing.index,missing,color=wine)
    a.set(title='Most incomplete fields',xlabel='Missing records (all 2,509)',ylabel='Field')
    save(fig,'cohort')
    for name,keys in [('overall',['Overall']),('groups',['Negative','Positive'])]:
        fig,a=plt.subplots(figsize=(8,5))
        for k,color in zip(keys,[wine,teal]):
            curves[k].plot_survival_function(ax=a,color=color,ci_alpha=.13)
        a.set(xlim=(0,360),ylim=(0,1.02),xticks=range(0,361,60),xlabel='Overall survival time (months)',
              ylabel='Estimated survival probability',title='Overall survival  /  '+('ER groups' if name=='groups' else 'full cohort'))
        add_at_risk_counts(*(curves[k] for k in keys),ax=a,rows_to_show=['At risk'])
        save(fig,name)
    summary=model.summary[['coef','exp(coef)','exp(coef) lower 95%','exp(coef) upper 95%','p']].copy()
    summary['PH p']=ph.p
    summary['max abs delta / SE']=model.compute_residuals(x,'delta_beta').abs().max()/model.standard_errors_
    summary.to_csv('exports/coefficients.csv')
    hr,low,high=summary.iloc[:,1:4].values.T
    fig,a=plt.subplots(figsize=(8,3.6),layout='constrained')
    a.errorbar(hr,np.arange(5),xerr=[hr-low,high-hr],fmt='o',capsize=4,color=wine)
    a.axvline(1,ls='--',color=ink)
    a.set(yticks=range(5),yticklabels=['Age +10 years','ER positive vs negative','Grade 2 vs 1','Grade 3 vs 1','Doubling (1 + nodes)'],
          xlabel='Adjusted hazard ratio (log scale)',xscale='log',title='Cox associations  /  95% confidence intervals')
    a.set_xticks([.6,.8,1,1.3,1.7],labels=['0.6','0.8','1','1.3','1.7'])
    a.minorticks_off()
    save(fig,'forest')
    residual=model.compute_residuals(x,'scaled_schoenfeld')
    fig,axes=plt.subplots(1,3,figsize=(11,3.6),layout='constrained')
    for a,col in zip(axes,['ER_positive','decade','log_nodes']):
        ordered=residual[col].loc[x.loc[residual.index,'months'].sort_values().index]
        means=[v.mean() for v in np.array_split(ordered.to_numpy(),10)]
        a.plot(range(1,11),means,'o-',color=teal)
        a.axhline(0,color=ink,ls=':')
        a.set(title=col,xlabel='Event-time decile (early to late)',ylabel='Mean scaled residual')
    save(fig,'diagnostics')
    lines=[f'CSV SHA256 {digest}',f'KM n={len(d)}, deaths={d.event.sum():.0f}',
           f'Cox n={len(x)}, deaths={x.death.sum()}',f'Log-rank chi2={test.test_statistic:.6f}, p={test.p_value:.6g}']
    for name,km in curves.items():
        lines.append(f'{name} median months {km.median_survival_time_:.2f}')
        for month in [60,120,180]:
            lo,hi=km.confidence_interval_.loc[:month].iloc[-1]
            lines.append(f'{month} months {km.predict(month):.4f} ({lo:.4f}, {hi:.4f})')
    report='\n'.join(lines)
    Path('exports/results.txt').write_text(report+'\n')
    print(report)
    return summary


if __name__=='__main__':
    print(run(sys.argv[1] if len(sys.argv)>1 else 'data/raw/source.zip'))
