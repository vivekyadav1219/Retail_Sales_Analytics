from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'data' / 'retail_sales.csv'
DIMENSIONS = ['Category', 'Product', 'Region', 'City', 'Payment Mode', 'Month']

def load_data(path=DATA):
    df = pd.read_csv(path)
    required = {'Order ID','Order Date','Region','City','Category','Product','Quantity','Unit Price','Discount %','Sales','Payment Mode'}
    if not required.issubset(df.columns):
        raise ValueError(f'Missing columns: {required - set(df.columns)}')
    df['Order Date'] = pd.to_datetime(df['Order Date'], errors='raise')
    for c in ['Quantity','Unit Price','Discount %','Sales']:
        df[c] = pd.to_numeric(df[c], errors='raise')
    if df.empty or df.isna().any().any() or df.duplicated().any():
        raise ValueError('Empty data, missing values or duplicate rows detected')
    if (df[['Quantity','Unit Price','Sales']] < 0).any().any() or (df.Quantity % 1 != 0).any() or not df['Discount %'].between(0,100).all():
        raise ValueError('Invalid numeric values')
    df['Month'] = df['Order Date'].dt.to_period('M').astype(str)
    return df

def metrics(df):
    sales = float(df.Sales.sum()); orders = df['Order ID'].nunique()
    return {'Sales': sales, 'Orders': int(orders), 'Units': int(df.Quantity.sum()), 'Average order value': sales/orders if orders else 0.0}

def summarize(df, dimension):
    if dimension not in DIMENSIONS: raise ValueError('Unknown dimension')
    out = df.groupby(dimension, as_index=False).Sales.sum()
    out = out.sort_values(dimension if dimension=='Month' else 'Sales', ascending=dimension=='Month').reset_index(drop=True)
    out['Sales Share %'] = out.Sales / out.Sales.sum() * 100 if out.Sales.sum() else 0.0
    return out

def quality(df):
    expected = df.Quantity * df['Unit Price'] * (1-df['Discount %']/100)
    delta = (df.Sales-expected).abs()
    return {'Rows':len(df),'Source columns':len(df.columns)-1,'Missing values':int(df.isna().sum().sum()),'Duplicate rows':int(df.duplicated().sum()),'Repeated order IDs':int(df['Order ID'].duplicated().sum()),'Sales discrepancies > 0.50':int((delta>0.5000001).sum()),'Maximum rounding difference':round(float(delta.max()),6)}

def filter_data(df, start, end, selections):
    out = df[df['Order Date'].between(pd.Timestamp(start),pd.Timestamp(end))]
    for col, values in selections.items():
        if values: out = out[out[col].isin(values)]
    return out
