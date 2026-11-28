import pandas as pd
LIKERT={'strongly disagree':1,'disagree':2,'neutral':3,'neither agree nor disagree':3,'agree':4,'strongly agree':5,'very unlikely':1,'unlikely':2,'likely':4,'very likely':5,'never':1,'rarely':2,'sometimes':3,'often':4,'always':5}
def convert_likert(series):
    if pd.api.types.is_numeric_dtype(series): return pd.to_numeric(series,errors='coerce')
    vals=series.astype(str).str.strip().str.lower()
    mapped=vals.map(LIKERT)
    return mapped if mapped.notna().mean()>=.5 else None

def infer_columns(columns, terms):
    out=[]
    for c in columns:
        if any(t in str(c).lower().replace('_',' ') for t in terms): out.append(c)
    return out
