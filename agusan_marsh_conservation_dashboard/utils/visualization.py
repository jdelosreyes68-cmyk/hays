import plotly.express as px
from config import COLORS

def bar(df,x,y,title): return px.bar(df,x=x,y=y,title=title,color_discrete_sequence=[COLORS['marsh']])
def pie(df,names,values,title): return px.pie(df,names=names,values=values,title=title,hole=.42)
