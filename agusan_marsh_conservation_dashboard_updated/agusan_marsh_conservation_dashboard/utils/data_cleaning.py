import pandas as pd

def quality_report(df):
    return pd.DataFrame({'Column':df.columns.astype(str),'Data type':[str(x) for x in df.dtypes], 'Missing':[int(x) for x in df.isna().sum()], 'Missing %':[round(float(x)*100/max(len(df),1),2) for x in df.isna().sum()], 'Unique':[int(df[c].nunique(dropna=True)) for c in df.columns], 'Constant':[df[c].nunique(dropna=True)<=1 for c in df.columns]})

def clean_data(df, trim=True, drop_duplicates=False, missing='Keep missing'):
    out=df.copy(); before=len(out)
    if trim:
        for c in out.select_dtypes(include=['object','string']).columns: out[c]=out[c].map(lambda x:x.strip() if isinstance(x,str) else x)
    if drop_duplicates: out=out.drop_duplicates()
    if missing=='Fill numeric median / categorical mode':
        for c in out.columns:
            if pd.api.types.is_numeric_dtype(out[c]):
                if out[c].notna().any(): out[c]=out[c].fillna(out[c].median())
            elif out[c].notna().any(): out[c]=out[c].fillna(out[c].mode(dropna=True).iloc[0])
    elif missing=='Drop rows with any missing value': out=out.dropna()
    return out, {'rows_before':before,'rows_after':len(out),'duplicates_before':int(df.duplicated().sum()),'duplicates_after':int(out.duplicated().sum())}
