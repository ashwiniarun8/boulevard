"""METABRIC overall survival. No individual records are written to reports."""
from pathlib import Path
from zipfile import ZipFile
from hashlib import sha256
from io import BytesIO
import numpy as np
import pandas as pd
from lifelines import KaplanMeierFitter, CoxPHFitter
from lifelines.statistics import logrank_test, proportional_hazard_test

TIME, STATUS = 'Overall Survival (Months)', 'Overall Survival Status'
ER, AGE = 'ER Status', 'Age at Diagnosis'
NODES, GRADE = 'Lymph nodes examined positive', 'Neoplasm Histologic Grade'
VITAL = "Patient's Vital Status"


def read(path):
    """Hash uncompressed bytes so CSV and ZIP runs are comparable."""
    path = Path(path)
    if path.suffix.lower() == '.zip':
        with ZipFile(path) as z:
            data = z.read('Breast Cancer METABRIC.csv')
    else:
        data = path.read_bytes()
    return pd.read_csv(BytesIO(data)), sha256(data).hexdigest()


def prepare(raw):
    """Reject unexpected values before constructing the complete endpoint cohort."""
    ids = raw['Patient ID']
    if ids.isna().any() or not ids.is_unique or raw.duplicated().any():
        raise ValueError('Missing or duplicate identifier or duplicate record')
    codes = {'Deceased': 1, 'Living': 0}
    event = raw[STATUS].map(codes)
    if not event.isna().equals(raw[STATUS].isna()):
        raise ValueError('Unrecognised overall survival status')
    vital = raw[VITAL].map({'Died of Disease': 1, 'Died of Other Causes': 1, 'Living': 0})
    if (vital.notna() & event.notna() & (vital != event)).any():
        raise ValueError('Inconsistent vital status')
    if (raw[TIME].dropna() < 0).any() or not np.isfinite(raw[TIME].dropna()).all():
        raise ValueError('Invalid survival duration')
    d = raw.assign(event=event).loc[raw['Cancer Type'].eq('Breast Cancer')].copy()
    d = d.dropna(subset=[TIME, 'event'])
    d = d.loc[d[TIME] > 0].copy()
    if not d[ER].isin(['Positive','Negative']).all() or not d[AGE].between(0,120).all():
        raise ValueError('Review ER or age before analysis')
    if not d[GRADE].dropna().isin([1,2,3]).all() or (d[NODES].dropna()<0).any():
        raise ValueError('Review grade or node counts')
    return d


def design(d):
    """Preserve continuous age and compress the right tail of positive node count."""
    a = d.dropna(subset=[GRADE,NODES])
    return pd.DataFrame(dict(months=a[TIME], death=a.event.astype(int),
        decade=a[AGE]/10, ER_positive=a[ER].eq('Positive').astype(int),
        grade_2=a[GRADE].eq(2).astype(int), grade_3=a[GRADE].eq(3).astype(int),
        log_nodes=np.log2(1+a[NODES])))


def analyse(d):
    groups = {'Overall':d, **dict(tuple(d.groupby(ER)))}
    curves = {k:KaplanMeierFitter(label=k).fit(g[TIME],g.event) for k,g in groups.items()}
    a,b = groups['Negative'], groups['Positive']
    test = logrank_test(a[TIME], b[TIME], a.event, b.event)
    x = design(d)
    model = CoxPHFitter().fit(x,'months','death')
    ph = proportional_hazard_test(model,x,time_transform='rank').summary
    return curves,test,x,model,ph
