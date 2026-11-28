import numpy as np, pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder,StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score,precision_score,recall_score,f1_score,roc_auc_score,confusion_matrix,classification_report
from sklearn.preprocessing import LabelEncoder

def train_models(df,target,features,test_size=.2):
    data=df[features+[target]].dropna(subset=[target]).copy()
    if len(data)<10: raise ValueError('At least 10 labeled rows are recommended for a train/test evaluation.')
    X=data[features]; y=data[target].astype(str)
    if y.nunique()<2: raise ValueError('Target must contain at least two classes.')
    num=list(X.select_dtypes(include=np.number).columns); cat=[c for c in X.columns if c not in num]
    transformers=[]
    if num: transformers.append(('num',Pipeline([('imp',SimpleImputer(strategy='median')),('scale',StandardScaler())]),num))
    if cat: transformers.append(('cat',Pipeline([('imp',SimpleImputer(strategy='most_frequent')),('ohe',OneHotEncoder(handle_unknown='ignore'))]),cat))
    prep=ColumnTransformer(transformers)
    counts=y.value_counts(); strat=y if counts.min()>=2 else None
    Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=test_size,random_state=42,stratify=strat)
    models={'Decision Tree':DecisionTreeClassifier(random_state=42,class_weight='balanced'),'Naive Bayes':GaussianNB(),'Random Forest':RandomForestClassifier(n_estimators=100,random_state=42,class_weight='balanced')}
    results=[]
    for name,est in models.items():
        pipe=Pipeline([('prep',prep),('model',est)])
        pipe.fit(Xtr,ytr); pred=pipe.predict(Xte)
        row={'Model':name,'Accuracy':accuracy_score(yte,pred),'Precision':precision_score(yte,pred,average='weighted',zero_division=0),'Recall':recall_score(yte,pred,average='weighted',zero_division=0),'F1-score':f1_score(yte,pred,average='weighted',zero_division=0),'ROC-AUC':np.nan,'Confusion Matrix':confusion_matrix(yte,pred).tolist(),'Report':classification_report(yte,pred,output_dict=True,zero_division=0),'y_test':yte.tolist(),'predictions':pred.tolist(),'pipeline':pipe}
        try:
            if len(pipe.classes_)==2: row['ROC-AUC']=roc_auc_score(yte,pipe.predict_proba(Xte)[:,1],labels=pipe.classes_)
            elif len(pipe.classes_)>2: row['ROC-AUC']=roc_auc_score(yte,pipe.predict_proba(Xte),multi_class='ovr',average='weighted',labels=pipe.classes_)
        except Exception: pass
        results.append(row)
    return results
