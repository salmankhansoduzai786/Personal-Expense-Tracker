import pandas as pd
class Analytics:
    def __init__(self,rows):
        self.df=pd.DataFrame(rows,columns=['id','Type','Amount','Category','Date','Note']); self.df['Month']=self.df['Date'].str[:7] if len(self.df) else pd.Series(dtype=str)
    def totals(self,df=None):
        d=self.df if df is None else df; i=float(d.loc[d.Type=='Income','Amount'].sum()); e=float(d.loc[d.Type=='Expense','Amount'].sum()); return i,e,i-e
    def monthly(self):
        return self.df.groupby(['Month','Type']).Amount.sum().unstack(fill_value=0).reindex(columns=['Income','Expense'],fill_value=0).sort_index()
    def categories(self,df): return df[df.Type=='Expense'].groupby('Category').Amount.sum().reset_index()
    def periods(self, frequency):
        d=self.df.copy()
        if d.empty: return self.monthly()
        dates=pd.to_datetime(d['Date'])
        if frequency=='Daily': d['Month']=dates.dt.strftime('%Y-%m-%d')
        elif frequency=='Weekly': d['Month']=dates.dt.to_period('W').dt.start_time.dt.strftime('%Y-%m-%d')
        if frequency=='Yearly': d['Month']=dates.dt.strftime('%Y')
        return d.groupby(['Month','Type']).Amount.sum().unstack(fill_value=0).reindex(columns=['Income','Expense'],fill_value=0).sort_index()
