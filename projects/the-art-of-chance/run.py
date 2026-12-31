"""Reproduce the figures and numeric exhibits from the project directory."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/'src'))
from art_of_chance.experiments import birthday,simulate,inside,precision
import numpy as np
import matplotlib.pyplot as plt

wine,teal,gold='#882540','#116666','#a56311'
plt.rcParams.update({'axes.spines.top':False,'axes.spines.right':False,'axes.titleweight':'bold'})


def save(fig,name):
    fig.savefig('figures/'+name+'.png',dpi=165,bbox_inches='tight')
    plt.close(fig)


def trace(a,path,target,title,xlabel,ylabel):
    a.plot(np.arange(1,len(path)+1),path,color=teal,label='Simulation')
    a.axhline(target,color=wine,ls='--',label=f'Theory {target:.4f}')
    a.set(title=title,xlabel=xlabel,xscale='log',ylabel=ylabel)
    a.legend()


def run(n=100000,groups=30000,seed=3112):
    for folder in ('figures','exports'):
        Path(folder).mkdir(exist_ok=True)
    heads,curve,fixed,points,pi,stay,switch=simulate(n,groups,seed)
    np.savetxt("exports/precision.csv",list(precision(seed)),delimiter=",",fmt=["%d","%.7f","%.7f"],header="flips,rmse,standard_error",comments="")
    trials=np.arange(1,n+1)
    fig,(a,b)=plt.subplots(1,2,figsize=(11,4),layout='constrained')
    trace(a,heads,.5,'Fair coin  /  running estimate','Flips','Proportion of heads')
    b.loglog(trials,abs(heads-.5),color=teal,label='Absolute error')
    b.loglog(trials,.5/np.sqrt(trials),'--',color=wine,label='Standard error')
    b.set(title='Precision with increasing sample size',xlabel='Flips',ylabel='Error in proportion')
    b.legend()
    save(fig,'coin')
    sizes=np.arange(1,81)
    theory=np.array([birthday(i) for i in sizes])
    fig,(a,b)=plt.subplots(1,2,figsize=(11,4),layout='constrained')
    a.plot(sizes,theory,color=wine,label='Theory')
    a.scatter(sizes,curve,s=10,color=teal,label='Simulation')
    a.axhline(.5,color=gold,ls=':')
    a.axvline(23,color=gold,ls=':',label='23 people')
    a.set(title='At least one shared birthday',xlabel='People per group',ylabel='Collision probability')
    a.legend()
    trace(b,fixed,birthday(23),'Fixed size  /  23 people','Independent groups','Collision proportion')
    save(fig,'birthdays')
    np.savetxt('exports/birthdays.csv',np.c_[sizes,theory,curve],delimiter=',',header='people,theory,simulation',comments='',fmt=['%d','%.10f','%.10f'])
    fig,(a,b)=plt.subplots(1,2,figsize=(11,4),layout='constrained')
    sample=points[:2000]
    mask=inside(sample)
    for keep,color,label in [(mask,teal,'Inside'),(~mask,wine,'Outside')]:
        a.scatter(*sample[keep].T,color=color,s=3,label=label)
    theta=np.linspace(0,np.pi/2,200)
    a.plot(np.cos(theta),np.sin(theta),color='black')
    a.set(xlim=(0,1),ylim=(0,1),aspect='equal',title=f'Unit square  /  first {len(sample):,} points',xlabel='x coordinate',ylabel='y coordinate')
    a.legend()
    b.loglog(trials,abs(pi-np.pi),color=teal,label='Absolute error')
    b.loglog(trials,np.sqrt(np.pi*(4-np.pi)/trials),'--',color=wine,label='Standard error')
    b.set(title='Monte Carlo precision',xlabel='Sampled points',ylabel='Error in π estimate')
    b.legend()
    save(fig,'pi')
    fig,(a,b)=plt.subplots(1,2,figsize=(11,4),layout='constrained')
    for path,target,axis,name in [(stay,1/3,a,'Stay'),(switch,2/3,b,'Switch')]:
        trace(axis,path,target,name,'Games','Cumulative win rate')
        axis.set_ylim(-.02,1.02)
    save(fig,'doors')
    threshold=next((i for i,p in enumerate(curve,1) if p>=.5),None)
    results=dict(seed=seed,trials=n,groups=groups,heads=heads[-1],birthday23=fixed[-1],
                 threshold=threshold,pi=pi[-1],absolute_error=abs(pi[-1]-np.pi),stay=stay[-1],switch=switch[-1])
    report='\n'.join(f'{k} = {v}' for k,v in results.items())
    Path('exports/results.txt').write_text(report+'\n')
    print(report)


if __name__=='__main__':
    run()
