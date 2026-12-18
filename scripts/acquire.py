"""Verify the archive before reading both worksheets. Raw files stay out of version control."""
from pathlib import Path
import hashlib, urllib.request, zipfile, io
import pandas as pd
raw=Path('raw')
raw.mkdir(exist_ok=True)
z=raw/'online+retail+ii.zip'
url='https://archive.ics.uci.edu/static/public/502/online+retail+ii.zip'
if not z.exists(): urllib.request.urlretrieve(url,z)
assert hashlib.sha256(z.read_bytes()).hexdigest()=='572e36277c2390fbfde10664750731e0a86f55e33470d91919085f0408e67bfb'
with zipfile.ZipFile(z) as archive:
    book=io.BytesIO(archive.read('online_retail_II.xlsx'))
    with pd.ExcelFile(book,engine='openpyxl') as xls:
        for i,sheet in enumerate(xls.sheet_names):
            d=xls.parse(sheet,dtype={'Invoice':str,'StockCode':str,'Customer ID':str},keep_default_na=False,na_values=[''])
            print(sheet,d.shape,d.InvoiceDate.min(),d.InvoiceDate.max(),d.dtypes,flush=True)
            d.to_pickle(raw/f'sheet{i}.pkl')
