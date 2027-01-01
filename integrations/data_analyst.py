"""Read-only demo: SQLGlot AST allowlist, SQLite authorizer, Pandas/Plotly."""
from pathlib import Path
import sqlite3,time
import pandas as pd
import plotly.express as px
import sqlglot
from sqlglot import exp

SCHEMA={'sales':{'day','amount','category'}}
def validate_sql(sql):
    if not isinstance(sql,str) or len(sql)>3000:raise ValueError('invalid query')
    trees=sqlglot.parse(sql,read='sqlite')
    if len(trees)!=1 or not isinstance(trees[0],exp.Select):raise ValueError('only one SELECT allowed')
    q=trees[0]
    if q.find(exp.Subquery) or q.find(exp.CTE) or q.find(exp.Join) or q.find(exp.Star):raise ValueError('demo excludes subquery, CTE, join, star')
    tables=list(q.find_all(exp.Table))
    if len(tables)!=1 or tables[0].name.casefold()!='sales' or tables[0].db or tables[0].catalog:raise ValueError('table not allowed')
    aliases={a.alias.casefold() for a in q.find_all(exp.Alias)}
    if any(c.name.casefold() not in SCHEMA['sales']|aliases for c in q.find_all(exp.Column)):raise ValueError('unknown column')
    return q.sql(dialect='sqlite')

def execute(path,sql):
    sql=validate_sql(sql);conn=sqlite3.connect(Path(path).resolve().as_uri()+'?mode=ro',uri=True)
    allowed={sqlite3.SQLITE_SELECT,sqlite3.SQLITE_READ,sqlite3.SQLITE_FUNCTION}
    def auth(action,a,b,db,trigger):
        if action==sqlite3.SQLITE_READ and ((a or '').lower()!='sales' or (b or '').lower() not in SCHEMA['sales']):return sqlite3.SQLITE_DENY
        if action==sqlite3.SQLITE_FUNCTION and (b or '').lower() not in {'sum','avg','count','min','max','round','lower','upper'}:return sqlite3.SQLITE_DENY
        return sqlite3.SQLITE_OK if action in allowed else sqlite3.SQLITE_DENY
    conn.set_authorizer(auth);start=time.monotonic();conn.set_progress_handler(lambda:int(time.monotonic()-start>1),500)
    try:
        cur=conn.execute(sql);return pd.DataFrame(cur.fetchmany(100),columns=[x[0] for x in cur.description])
    finally:conn.close()

def chart(frame,x,y):
    if x not in frame or y not in frame or not pd.api.types.is_numeric_dtype(frame[y]):raise ValueError('invalid chart data')
    return px.bar(frame,x=x,y=y,title='Demo sales summary')
