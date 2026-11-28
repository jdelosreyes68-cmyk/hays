import pandas as pd, numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier

def rf_importance(df,target,features):
    data=df[features+[target]].dropna(subset=[target]); X=data[features]; y=data[target].astype(str)
    if len(data)<8 or y.nunique()<2: raise ValueError('Feature analysis needs at least 8 labeled rows and two target classes.')
    num=list(X.select_dtypes(include=np.number).columns); cat=[c for c in X.columns if c not in num]; trans=[]
    if num: trans.append(('num',SimpleImputer(strategy='median'),num))
    if cat: trans.append(('cat',Pipeline([('imp',SimpleImputer(strategy='most_frequent')),('ohe',OneHotEncoder(handle_unknown='ignore'))]),cat))
    prep=ColumnTransformer(trans); Xt=prep.fit_transform(X)
    model=RandomForestClassifier(n_estimators=300,random_state=42,class_weight='balanced').fit(Xt,y)
    names=prep.get_feature_names_out()
    return pd.DataFrame({'Feature':[n.split('__',1)[-1] for n in names],'Importance':model.feature_importances_}).sort_values('Importance',ascending=False),model
