import pandas as pd

def load_uploaded_file(uploaded):
    name=uploaded.name.lower()
    if name.endswith('.csv'):
        try: return pd.read_csv(uploaded)
        except UnicodeDecodeError:
            uploaded.seek(0); return pd.read_csv(uploaded, encoding='latin-1')
    if name.endswith(('.xlsx','.xls')): return pd.read_excel(uploaded)
    raise ValueError('Unsupported file. Upload CSV, XLSX, or XLS.')

def file_bytes_csv(df): return df.to_csv(index=False).encode('utf-8-sig')
