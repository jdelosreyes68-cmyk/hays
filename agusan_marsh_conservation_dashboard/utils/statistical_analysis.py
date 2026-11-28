import pandas as pd
from scipy.stats import f_oneway, spearmanr

def run_anova(df,group,value):
    groups=[g[value].dropna().values for _,g in df[[group,value]].groupby(group) if len(g[value].dropna())>=2]
    if len(groups)<2: raise ValueError('ANOVA requires at least two groups with two or more numeric observations each.')
    f,p=f_oneway(*groups)
    return {'F-statistic':float(f),'p-value':float(p),'Significant at 0.05':bool(p<.05),'Groups tested':len(groups)}

def run_spearman(df,cols):
    numeric=df[cols].apply(pd.to_numeric,errors='coerce')
    corr=numeric.corr(method='spearman'); pvals=pd.DataFrame(index=cols,columns=cols,dtype=float)
    for a in cols:
        for b in cols:
            valid=numeric[[a,b]].dropna()
            pvals.loc[a,b]=spearmanr(valid[a],valid[b]).pvalue if len(valid)>=3 else float('nan')
    return corr,pvals
