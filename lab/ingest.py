from zipfile import ZipFile
import pandas as pd
from .frequency import exposure
from . import DATA

def prepare(path):
    with ZipFile(path) as z:
        def read(table):
            return pd.read_csv(z.open(table+'.txt'), dtype={'trip_id':str,'stop_id':str})
        f,st,t,s,tr = map(read,['frequencies','stop_times','trips','stops','translations'])
    links = st.drop_duplicates(['trip_id','stop_id']).merge(t,on='trip_id',validate='m:1')
    for name,a,b in [('morning',6,10),('midday',10,15),('evening',15,19)]:
        links[name] = links.trip_id.map(exposure(f,a,b)).fillna(0)
    w = links.groupby('stop_id').agg(routes=('route_id','nunique'), **{k:(k,'sum') for k in ['morning','midday','evening']})
    labels = tr.query("language=='ar' and table_name=='stops'").drop_duplicates('field_value').set_index('field_value').translation
    s.stop_name = s.stop_name.map(labels).fillna(s.stop_name)
    return s.join(w,on='stop_id',how='inner').round(6)

if __name__ == '__main__':
    import sys
    prepare(sys.argv[1]).to_csv(DATA/'stops.csv',index=False)
