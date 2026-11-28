import numpy as np, pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler,OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.metrics import pairwise_distances

def _transform(df):
    num=list(df.select_dtypes(include=np.number).columns); cat=[c for c in df.columns if c not in num]
    parts=[]
    if num: parts.append(('num',Pipeline([('imp',SimpleImputer(strategy='median')),('scale',StandardScaler())]),num))
    if cat: parts.append(('cat',Pipeline([('imp',SimpleImputer(strategy='most_frequent')),('ohe',OneHotEncoder(handle_unknown='ignore'))]),cat))
    if not parts: raise ValueError('Select at least one usable variable.')
    return ColumnTransformer(parts).fit_transform(df)

def evaluate_k(df, ks=range(2,9)):
    X=_transform(df); rows=[]
    for k in ks:
        if k>=len(df): continue
        model=KMeans(n_clusters=k,init='k-means++',n_init=10,random_state=42).fit(X)
        rows.append({'k':k,'inertia':model.inertia_,'silhouette':silhouette_score(X,model.labels_) if len(set(model.labels_))>1 else np.nan})
    return pd.DataFrame(rows)

def fit_clusters(df,k=3):
    X=_transform(df)
    if len(df)<=k: raise ValueError(f'Need more than {k} complete rows to fit {k} clusters.')
    model=KMeans(n_clusters=k,init='k-means++',n_init=10,random_state=42).fit(X)
    score=silhouette_score(X,model.labels_) if len(set(model.labels_))>1 and len(df)>k else np.nan
    return model.labels_,score,model
