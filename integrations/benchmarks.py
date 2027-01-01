"""Small deterministic benchmark scaffolding; metrics are not CV evidence."""
from collections import Counter
from sklearn.metrics import accuracy_score,f1_score,confusion_matrix
from ngay5 import recall_at_k

def classification(gold,pred,labels):
    if not gold or len(gold)!=len(pred):raise ValueError('bad paired data')
    return {'n':len(gold),'accuracy':accuracy_score(gold,pred),'macro_f1':f1_score(gold,pred,labels=labels,average='macro',zero_division=0),'confusion':confusion_matrix(gold,pred,labels=labels).tolist()}

def compare(baseline,multi):
    a={x['id']:x for x in baseline};b={x['id']:x for x in multi}
    if len(a)!=len(baseline) or len(b)!=len(multi) or a.keys()!=b.keys() or not a:raise ValueError('case IDs must match uniquely')
    if any(a[k]['expected']!=b[k]['expected'] for k in a):raise ValueError('gold mismatch')
    from ngay7 import metrics
    return {'baseline':metrics(list(a.values())),'multi':metrics(list(b.values()))}
