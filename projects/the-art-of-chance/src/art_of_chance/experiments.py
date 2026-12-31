"""Independent experiments with local random generators."""
import math
import random
import numpy as np


def birthday(n):
    """Exact probability under independent uniform birthdays, expressed as a float."""
    if not isinstance(n,(int,np.integer)) or n<1:
        raise ValueError('Group size must be a positive integer')
    if n>365:
        return 1.0
    return 1-math.prod((365-k)/365 for k in range(n))


def running(values):
    if not len(values):
        raise ValueError('At least one trial is required')
    return np.cumsum(values)/np.arange(1,len(values)+1)


def collisions(days):
    """A row first collides when a new day matches one of its predecessors."""
    seen=np.zeros((len(days),365),dtype=bool)
    rows=np.arange(len(days))
    repeated=[]
    for day in days.T:
        repeated.append(seen[rows,day])
        seen[rows,day]=True
    return np.logical_or.accumulate(repeated,axis=0)


def inside(points):
    return (points**2).sum(axis=1)<=1


def game(prize,choice,rng):
    """The host selects uniformly among eligible doors."""
    host=rng.choice([i for i in range(3) if i!=prize and i!=choice])
    switch=3-choice-host
    return host,choice==prize,switch==prize


def simulate(n=100000,groups=30000,seed=3112):
    if min(n,groups)<1:
        raise ValueError('Trial counts must be positive')
    coin,dates,plane=[np.random.default_rng(s) for s in np.random.SeedSequence(seed).spawn(3)]
    heads=running(coin.integers(0,2,n))
    shared=collisions(dates.integers(0,365,(groups,80),dtype=np.int16))
    points=plane.random((n,2))
    pi=4*running(inside(points))
    rng=random.Random(seed)
    wins=[game(rng.randrange(3),rng.randrange(3),rng)[1:] for _ in range(n)]
    stay,switch=np.array(wins).T
    return heads,shared.mean(axis=1),running(shared[22]),points,pi,running(stay),running(switch)


def precision(seed, repeats=2000):
    """Independent binomial head counts at each budget, without storing individual flips."""
    rng=np.random.default_rng(np.random.SeedSequence(seed).spawn(4)[3])
    for n in (100,1000,10000,100000):
        estimates=rng.binomial(n,.5,repeats)/n
        yield n,np.sqrt(np.mean((estimates-.5)**2)),.5/math.sqrt(n)
