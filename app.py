import streamlit as st
import pandas as pd
import altair as alt
from datetime import date
import html
from storage import Store
from analytics import Analytics
st.set_page_config(page_title='ExpenseFlow | Personal Finance',page_icon=str(__import__('pathlib').Path(__file__).parent/'assets'/'icon.png'),layout='wide')
themes = {'Royal Purple':('#eeeaff','#141b46','#8250df'), 'Ocean Blue':('#e4f3ff','#102c50','#168be5'), 'Emerald Green':('#e3f8ef','#103c35','#10b981'), 'Midnight Dark':('#151c32','#090e20','#818cf8'), 'Luxury Gold':('#f5ecd9','#211d19','#a77b29'), 'Rose Premium':('#fce8f2','#48213e','#db6499')}
theme=st.session_state.get('selected_theme','Royal Purple')
def change_theme(): st.session_state.selected_theme=st.session_state.appearance
bg,sidebar,accent=themes[theme]
light=theme!='Midnight Dark'
ink='#17243b' if light else '#edf2ff'
muted='#475569' if light else '#cbd5e1'
panel='#ffffffdf' if light else '#202b45'
section_colors={'Add Income':'#059669','Add Expense':'#be3455','Transactions':'#2563eb','Budgets':'#b45309','Reports':'#7c3aed','Savings Goals':'#0f766e','Insights':'#9333ea'}
from pathlib import Path
import base64
logo_path=Path(__file__).parent/'assets'/'brand.jpg'
logo='data:image/jpeg;base64,'+base64.b64encode(logo_path.read_bytes()).decode()
st.markdown(f"""<style>
.stApp {{background:radial-gradient(ellipse at 85% 0%,{accent}25,transparent 48%),radial-gradient(ellipse at 0% 100%,{accent}28,transparent 50%),linear-gradient(140deg,{bg},{'#f7f8ff' if light else '#101629'},{bg});color:{ink}}}
[data-testid="stHeader"] {{background:transparent}}
.block-container {{padding-top:2rem;max-width:1600px;padding-left:1.4rem;padding-right:1.4rem}}
[data-testid="stSidebar"] [role="radiogroup"] label {{min-height:44px}}
[data-testid="stSidebar"] [role="radiogroup"] label > div:first-child {{display:none}}
.hero {{min-height:150px}}
[data-testid="stHorizontalBlock"] {{gap:1rem}}
[data-testid="stSidebar"] {{background:linear-gradient(155deg,{sidebar},#10162e);border-right:1px solid #ffffff20}}
[data-testid="stSidebar"] label,[data-testid="stSidebar"] p,[data-testid="stSidebar"] h1,[data-testid="stSidebar"] h2,[data-testid="stSidebar"] h3 {{color:#f5f3ff!important}}
[data-testid="stSidebar"] [role="radiogroup"] label {{padding:9px 12px;border-radius:12px}}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {{background:linear-gradient(100deg,{accent},#7045d5)}}
.stApp h1,.stApp h2,.stApp h3,.stApp label {{color:{ink}}}
.hero {{display:flex;align-items:center;gap:24px;padding:30px;border-radius:24px;background:linear-gradient(115deg,{accent}35,{accent}15,{accent}55);border:1px solid {accent}35;box-shadow:0 12px 30px #20204012;margin-bottom:12px;overflow:hidden}}
.hero h1 {{margin:0;font-size:clamp(22px,2.4vw,36px);color:{ink}}}.hero p {{margin:8px 0;color:{muted}}}
.eyebrow,.section-label {{font-size:11px;letter-spacing:2px;font-weight:800;color:{accent}}}
.brand {{display:flex;align-items:center;gap:10px;color:inherit;font-size:22px;font-weight:800;white-space:nowrap}}.brand img {{width:240px;max-width:100%;height:auto;border-radius:12px;display:block}}
[data-testid="stSidebar"] .brand {{color:white;flex-direction:column;text-align:center;margin:12px 0}}.brand small {{display:block;font-size:11px;font-weight:400;opacity:.8}}
[data-testid="stMetric"],.kpi {{background:{panel};border:1px solid {accent}25;border-radius:18px;padding:18px;box-shadow:0 8px 22px #20204014;min-height:110px}}
.kpi {{display:flex;gap:12px;align-items:center;transition:transform .2s}}.kpi:hover {{transform:translateY(-3px)}}.kpi strong {{font-size:clamp(16px,1.65vw,27px);display:block;color:{ink}}}.kpi small {{color:{muted}}}.kpi i {{font-style:normal;font-size:23px;border-radius:50%;padding:10px}}
[data-testid="stVegaLiteChart"],[data-testid="stForm"],[data-testid="stVerticalBlockBorderWrapper"] {{background:{panel};border:1px solid {accent}25;border-radius:18px;padding:16px;box-shadow:0 8px 22px #20204014}}
[data-testid="stMetricValue"] {{font-size:clamp(17px,2vw,29px)}}
div.stButton > button,div.stFormSubmitButton > button,div.stDownloadButton > button {{background:linear-gradient(100deg,{accent},#7045d5);color:white;border:0;border-radius:12px;font-weight:700;min-height:44px}}
[data-baseweb="input"],[data-baseweb="select"] > div {{background:{'#f8fafc' if light else '#26334f'};color:{ink}}}
[data-baseweb="input"] input,[data-baseweb="select"] span {{color:{ink}}}
[data-testid="stSidebar"] [data-baseweb="select"] span {{color:{ink}!important}}
.recent {{display:flex;justify-content:space-between;gap:8px;border-bottom:1px solid {accent}22;padding:12px 0;color:{ink}}}.recent small {{color:{muted}}}
.reference-hero {{padding:14px 22px;min-height:145px;background:radial-gradient(ellipse at 75% 125%,{accent}88,transparent 48%),linear-gradient(120deg,{accent}30,{panel},{accent}35)}}
.wallet-art {{width:160px;max-width:20%;border-radius:12px}} .banner-art {{width:220px;max-width:24%;border-radius:12px}}
.spark {{margin-left:auto;align-self:flex-end;font-size:20px;letter-spacing:-2px}}
[data-testid="stSidebar"] .brand img {{width:205px}}
[data-testid="stSidebar"] [role="radiogroup"] label {{margin:3px 0}}
[data-testid="stVegaLiteChart"] {{padding:6px}}
[data-testid="stMetric"],.kpi {{min-height:105px;padding:12px}}
.block-container {{padding-top:1.4rem}}
@media(max-width:800px) {{.hero {{flex-wrap:wrap}}}}

/* Sidebar contrast: isolate navigation from light content panels. */
[data-testid="stSidebar"] [role="radiogroup"] label {{background:transparent!important;color:#f5f3ff!important;cursor:pointer}}
[data-testid="stSidebar"] [role="radiogroup"] label * {{color:#f5f3ff!important;opacity:1!important}}
[data-testid="stSidebar"] [role="radiogroup"] label:hover {{background:#ffffff18!important}}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {{background:linear-gradient(100deg,#5141b8,#6241a9)!important;color:#ffffff!important}}
[data-testid="stSidebar"] [data-testid="stVerticalBlockBorderWrapper"] {{background:transparent!important;box-shadow:none!important;border-color:#ffffff20!important}}
[data-testid="stSidebar"] [data-testid="stExpander"] details,[data-testid="stSidebar"] [data-testid="stExpander"] summary {{background:#ffffff0c!important;color:#f5f3ff!important}}
[data-testid="stSidebar"] [data-testid="stExpander"] summary * {{color:#f5f3ff!important}}
[data-testid="stSidebar"] button p {{color:#ffffff!important}}
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] * {{color:#e2e8f0!important}}
</style>""",unsafe_allow_html=True)
def asset(name):
    return 'data:image/png;base64,'+base64.b64encode((Path(__file__).parent/'assets'/name).read_bytes()).decode()
def brand():
    return f"""<div class="brand"><img src="{asset('sidebar_logo.png')}" alt="ExpenseFlow - Personal Expense Tracker"></div>""" 
st.sidebar.markdown(brand(),unsafe_allow_html=True)
s=Store(); money=lambda n:f'Rs. {n:,.2f}'
def hero(title,sub):
    st.markdown(f'<div class="hero"><div style="flex:1"><div class="eyebrow">EXPENSEFLOW / FINANCE STUDIO</div><h1>{html.escape(str(title))}</h1><p>{html.escape(str(sub))}</p></div>{brand()}</div>',unsafe_allow_html=True)
if 'user' not in st.session_state:
    hero('ExpenseFlow','PERSONAL FINANCE STUDIO  /  Take control of your money')
    left,mid,right=st.columns([1,2,1])
    with mid:
        mode=st.radio('Account',['Sign in','Create account'],horizontal=True)
        with st.form('auth'):
            u=st.text_input('Username'); p=st.text_input('Password',type='password'); go=st.form_submit_button(mode,use_container_width=True)
        if go:
            if mode=='Create account':
                if s.register(u,p): st.success('Account created. Select Sign in.')
                else: st.error('Use a unique username and at least 8 password characters.')
            elif s.login(u,p): st.session_state.user=u.strip().lower(); st.rerun()
            else: st.error('Invalid credentials.')
    if st.button('Explore demo dashboard',use_container_width=True):
        import secrets
        demo=Store(Path(__file__).parent/'data'/'demo.json')
        name='salman zahoor'
        if name not in demo.data['users']:
            demo.register(name,secrets.token_hex(16))
            for n in range(6):
                d=(pd.Timestamp.today().to_period('M')-n).start_time.date()
                for kind,amount,category,note in [('Income',105000-n*8000,'Salary','Salary'),('Expense',18000-n*900,'Food','Grocery Shopping'),('Expense',12000,'Transport','Transport'),('Expense',15000,'Bills','Electricity Bill'),('Expense',8000,'Shopping','Shopping'),('Expense',6000,'Health','Health')]:
                    demo.put(name,kind,amount,category,d,note)
            demo.budget(name,date.today().strftime('%Y-%m'),85000)
            demo.goal(name,'Emergency fund',100000,25000)
        st.session_state.user=name; st.session_state.demo=True; st.rerun()
    st.stop()
if st.session_state.get('demo'): s=Store(Path(__file__).parent/'data'/'demo.json')
u=st.session_state.user; a=Analytics(s.account(u)['rows']); df=a.df
st.sidebar.write('Signed in as',u)
page=st.sidebar.radio('WORKSPACE',key='workspace',options=['Dashboard','Add Income','Add Expense','Transactions','Budgets','Reports','Savings Goals','Insights','Settings'],format_func=lambda x: {'Dashboard':'◈','Add Income':'↗','Add Expense':'↘','Transactions':'≡','Budgets':'▤','Reports':'▥','Savings Goals':'◎','Insights':'✦','Settings':'⚙'}[x]+'  '+x)
with st.sidebar.expander('Demo data'):
    st.caption('Adds clearly labeled sample transactions to an empty account only.')
    if st.button('Load sample transactions',disabled=not df.empty):
        from datetime import timedelta
        for n in range(6):
            day=date.today()-timedelta(days=30*n)
            for kind,amount,category in [('Income',85000+n*2500,'Salary'),('Expense',12000+n*700,'Food'),('Expense',18000,'Bills'),('Expense',4500+n*400,'Transport'),('Expense',3500,'Shopping')]:
                s.put(u,kind,amount,category,day,'DEMO SAMPLE')
        st.rerun()
    if st.button('Remove sample transactions'):
        for row in list(s.account(u)['rows']):
            if row['Note']=='DEMO SAMPLE': s.delete(u,row['id'])
        st.rerun()
if st.sidebar.button('Sign out'): st.session_state.pop('user',None); st.session_state.pop('demo',None); st.rerun()
month=date.today().strftime('%Y-%m'); months=sorted(set(df.Month.tolist()+[month]+list(s.account(u)['budgets'])),reverse=True)
cats={'Income':['Salary','Freelance','Business','Gift','Other'],'Expense':['Food','Transport','Shopping','Bills','Education','Health','Entertainment','Other']}
def render(chart):
    chart=chart.configure_view(stroke=None).configure_axis(labelColor=muted,titleColor=ink,gridColor=('#d5deed' if light else '#34435d'),domain=False,ticks=False,gridDash=[3,5],labelFontSize=12,titleFontSize=13).configure_legend(labelColor=ink,titleColor=ink).configure(background='transparent',font='Arial')
    st.altair_chart(chart,use_container_width=True,theme=None)
def charts(d):
    period=st.radio('Chart frequency',['Daily','Weekly','Monthly','Yearly'],index=2,horizontal=True)
    monthly=Analytics(d.to_dict('records')).periods(period)
    cat=a.categories(d)
    if monthly.empty:
        st.info('No transactions yet. Use the sidebar demo data option to explore all charts, or add your own records.')
        return
    st.markdown('<div class="section-label">01 / CASH MOVEMENT</div>',unsafe_allow_html=True)
    st.subheader('Income & expense performance')
    long=monthly.reset_index().melt('Month',var_name='Type',value_name='Amount')
    bars=alt.Chart(long).mark_bar(size=28,cornerRadiusTopLeft=8,cornerRadiusTopRight=8).encode(
        x=alt.X('Month:N',title='Period',axis=alt.Axis(labelAngle=-30,labelLimit=100)),
        xOffset='Type:N',y=alt.Y('Amount:Q',title='PKR',scale=alt.Scale(zero=True)),
        color=alt.Color('Type:N',scale=alt.Scale(domain=['Income','Expense'],range=['#34d399','#fb7185']),legend=alt.Legend(orient='top')),
        tooltip=['Month','Type',alt.Tooltip('Amount:Q',format=',.2f')])
    render((bars + bars.mark_text(dy=-9,fontSize=11,color=ink).encode(text=alt.Text('Amount:Q',format='~s'))).properties(height=330))
    st.markdown('<div class="section-label">02 / PORTFOLIO BREAKDOWN</div>',unsafe_allow_html=True)
    l,r=st.columns(2)
    with l:
        st.subheader('Spending breakdown')
        if len(cat):
            donut=alt.Chart(cat).mark_arc(innerRadius=75,outerRadius=125).encode(theta='Amount:Q',color=alt.Color('Category:N',scale=alt.Scale(range=['#635bff','#18a88b','#f59e0b','#ec4899','#38bdf8','#a855f7','#f97316','#64748b'])),tooltip=['Category',alt.Tooltip('Amount:Q',format=',.2f'),alt.Tooltip('Share:Q',format='.1%')]).transform_joinaggregate(Total='sum(Amount)').transform_calculate(Share='datum.Amount / datum.Total')
            center=alt.Chart(pd.DataFrame({'label':['Total spent'],'value':[money(cat.Amount.sum())]})).mark_text(fontSize=17,fontWeight='bold',color=ink).encode(text='value:N')
            render((donut+center).properties(height=310))
        else: st.info('No expenses yet.')
    with r:
        st.subheader('Cumulative savings')
        trend=(monthly.Income-monthly.Expense).cumsum().rename('Balance').reset_index()
        base=alt.Chart(trend).encode(x=alt.X('Month:N',axis=alt.Axis(labelAngle=0)),y=alt.Y('Balance:Q',title='PKR'),tooltip=['Month','Balance'])
        graph=base.mark_area(color=alt.Gradient(gradient='linear',stops=[alt.GradientStop(color='#0f766e',offset=0),alt.GradientStop(color='#5eead4',offset=1)],x1=0,x2=0,y1=1,y2=0),opacity=.45)+base.mark_line(color='#5eead4',strokeWidth=3)+base.mark_point(filled=True,size=120,color='#5eead4')
        render(graph.properties(height=310))
    if len(cat):
        st.subheader('Expenses by category')
        render(alt.Chart(cat).mark_bar(cornerRadiusEnd=6).encode(y=alt.Y('Category:N',sort='-x'),x=alt.X('Amount:Q',title='PKR'),color=alt.Color('Category:N',legend=None,scale=alt.Scale(scheme='tableau10')),tooltip=['Category','Amount']).properties(height=max(180,35*len(cat))))
    st.markdown('<div class="section-label">03 / CASH FLOW INTELLIGENCE</div>',unsafe_allow_html=True)
    st.subheader('Net cash flow by period')
    flow=monthly.assign(Net=monthly.Income-monthly.Expense).reset_index()
    render(alt.Chart(flow).mark_bar(size=24,cornerRadiusEnd=5).encode(x=alt.X('Month:N',title='Period'),y=alt.Y('Net:Q',title='PKR'),color=alt.condition(alt.datum.Net>=0,alt.value('#0d9488'),alt.value('#e11d48')),tooltip=['Month',alt.Tooltip('Net:Q',format=',.2f')]).properties(height=250))
    expenses=d[d.Type=='Expense'].copy()
    if not expenses.empty:
        st.subheader('Spending rhythm')
        expenses['Day']=pd.to_datetime(expenses.Date).dt.day_name()
        expenses['Week']=pd.to_datetime(expenses.Date).dt.strftime('%Y-W%W')
        heat=expenses.groupby(['Day','Week'],as_index=False).Amount.sum()
        render(alt.Chart(heat).mark_rect(cornerRadius=5).encode(x=alt.X('Week:N',title='Week'),y=alt.Y('Day:N',sort=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'],title=None),color=alt.Color('Amount:Q',scale=alt.Scale(scheme='tealblues')),tooltip=['Week','Day',alt.Tooltip('Amount:Q',format=',.2f')]).properties(height=230))
def entry(kind,row=None):
    with st.form('entry_'+(row['id'] if row else kind)):
        l,r=st.columns(2)
        with l: amount=st.number_input('Amount (PKR)',min_value=0.0,value=float(row['Amount']) if row else 0.0,step=100.0)
        with r: day=st.date_input('Date',value=date.fromisoformat(row['Date']) if row else date.today())
        options=cats[kind]; category=st.selectbox('Category',options,index=options.index(row['Category']) if row and row['Category'] in options else 0)
        note=st.text_input('Description',value=row['Note'] if row else '')
        if st.form_submit_button('Save transaction',use_container_width=True):
            if amount<0.01: st.error('Enter a positive amount.')
            else: s.put(u,kind,amount,category,day,note,row['id'] if row else None); st.success('Transaction saved.'); st.rerun()
if page=='Dashboard':
    top,search,appearance,profile=st.columns([2.2,1.5,1,1]); appearance.selectbox('Choose theme',list(themes),key='appearance',index=list(themes).index(theme),on_change=change_theme,label_visibility='collapsed'); top.title('Dashboard'); top.caption('Overview of your income, expenses and financial health'); query=search.text_input('Search recent transactions',placeholder='Search transactions...',label_visibility='collapsed'); profile.caption('SIGNED IN'); profile.write(u.title())
    if st.session_state.get('demo'): st.caption('DEMO ACCOUNT • Sample financial data')
    st.markdown(f"""<div class="hero reference-hero"><img class="wallet-art" src="{asset('wallet.png')}"><div style="flex:1"><h1>Welcome Back, {html.escape(u.title())}! 👋</h1><p>Track your income, manage expenses, and achieve your financial goals with ExpenseFlow.</p></div><img class="banner-art" src="{asset('banner_logo.png')}"></div>""",unsafe_allow_html=True)
    i,e,b=a.totals(); saved=sum(g['saved'] for g in s.account(u).get('goals',{}).values())
    for c,label,value,color,symbol in zip(st.columns(4),['Total income','Total expenses','Current balance','Total savings'],[i,e,b,saved],['#16a34a','#ef4444','#168be5','#8250df'],['↑','↓','▣','◎']):
        c.markdown(f'<div class="kpi" style="background:linear-gradient(135deg,{color}20,{panel})"><i style="color:{color};background:{color}20">{symbol}</i><div><small>{label}</small><strong>{money(value)}</strong><small>Recorded total</small></div><span class="spark" style="color:{color}">▂▃▅▇</span></div>',unsafe_allow_html=True)
    limit=s.account(u)['budgets'].get(month,0); spent=a.totals(df[df.Month==month])[1]
    st.sidebar.subheader('Monthly budget')
    if limit>0:
        st.sidebar.progress(float(min(1,spent/limit))); st.sidebar.caption(f'{money(spent)} of {money(limit)}')
    else: st.sidebar.caption('Set a monthly budget in Budgets.')
    left,center,right=st.columns([1.35,1,1])
    with left:
        st.markdown('**▥ Income vs Expense (Last 6 Months)**')
        periods=pd.period_range(end=pd.Timestamp.today().to_period('M'),periods=6,freq='M').astype(str)
        m=a.monthly().reindex(periods,fill_value=0).rename_axis('Month').reset_index().melt('Month',var_name='Type',value_name='Amount')
        render(alt.Chart(m).mark_bar(cornerRadiusTopLeft=6,cornerRadiusTopRight=6).encode(x=alt.X('Month:N',axis=alt.Axis(labelAngle=-45),title=None),xOffset='Type:N',y=alt.Y('Amount:Q',title='PKR'),color=alt.Color('Type:N',scale=alt.Scale(domain=['Income','Expense'],range=['#22c55e',accent]),legend=alt.Legend(orient='top')),tooltip=['Month','Type',alt.Tooltip('Amount:Q',format=',.2f')]).properties(height=280))
    with center:
        st.markdown('**◴ Expenses by Category**')
        cat=a.categories(df)
        if len(cat):
            pie=alt.Chart(cat).mark_arc(innerRadius=52,outerRadius=90,cornerRadius=4).encode(theta='Amount:Q',color=alt.Color('Category:N',scale=alt.Scale(scheme='tableau10'),legend=alt.Legend(orient='bottom',columns=2)),tooltip=['Category','Amount'])
            center_text=alt.Chart(pd.DataFrame({'total':[money(cat.Amount.sum())]})).mark_text(fontSize=13,fontWeight='bold',color=ink).encode(text='total:N')
            render((pie+center_text).properties(height=280))
        else: st.info('Add expenses to see your breakdown.')
    with right:
        st.markdown('**▤ Recent Transactions**')
        st.button('View All',on_click=lambda: st.session_state.update(workspace='Transactions'))
        if df.empty: st.info('No transactions yet.')
        recent=df[df[['Category','Note']].astype(str).apply(lambda col: col.str.contains(query,case=False,regex=False)).any(axis=1)] if query else df
        for row in recent.sort_values('Date',ascending=False).head(5).to_dict('records'):
            color='#16a34a' if row['Type']=='Income' else '#ef4444'; sign='+' if row['Type']=='Income' else '-'
            st.markdown(f'<div class="recent"><div><b>{html.escape(str(row["Note"] or row["Category"]))}</b><br><small>{html.escape(str(row["Date"]))}</small></div><b style="color:{color}">{sign}{money(row["Amount"])}</b></div>',unsafe_allow_html=True)
    st.subheader('Quick Actions')
    def navigate(target): st.session_state.workspace=target
    for c,label,target in zip(st.columns(4),['＋ Add Income','− Add Expense','↔ View Transactions','▥ Generate Report'],['Add Income','Add Expense','Transactions','Reports']):
        c.button(label,use_container_width=True,on_click=navigate,args=(target,))
    with st.expander('Advanced financial analytics'): charts(df)
elif page in ['Add Income','Add Expense']:
    hero(('↗ ' if page=='Add Income' else '↘ ')+page,'Record your financial activity'); entry(page.split()[1])
    st.subheader('Your financial performance')
    subset=df[df.Type==page.split()[1]]
    c1,c2=st.columns(2); c1.metric('Recorded total',money(subset.Amount.sum())); c2.metric('Transactions',len(subset))
    if len(subset):
        breakdown=subset.groupby('Category',as_index=False).Amount.sum()
        render(alt.Chart(breakdown).mark_bar(cornerRadiusEnd=8).encode(y=alt.Y('Category:N',sort='-x'),x=alt.X('Amount:Q',title='PKR'),color=alt.Color('Category:N',scale=alt.Scale(scheme='tableau10'),legend=None),tooltip=['Category','Amount']).properties(height=max(180,40*len(breakdown))))
    charts(df)
elif page=='Transactions':
    hero('Transactions','Search, review and manage your records')
    q=st.text_input('Search description or category'); kind=st.selectbox('Type',['All','Income','Expense']); d=df[df.Type==kind] if kind!='All' else df
    if q: d=d[d.Note.str.contains(q,case=False,regex=False)|d.Category.str.contains(q,case=False,regex=False)]
    start,end=st.columns(2)
    with start: from_day=st.date_input('From date',value=None)
    with end: to_day=st.date_input('To date',value=None)
    if from_day: d=d[d.Date>=str(from_day)]
    if to_day: d=d[d.Date<=str(to_day)]
    st.dataframe(d.drop(columns=['id','Month']),use_container_width=True,hide_index=True)
    st.download_button('Export filtered transactions',d.drop(columns=['id','Month']).to_csv(index=False),'transactions.csv','text/csv')
    if len(d):
        rows={r['id']:r for r in d.to_dict('records')}; ident=st.selectbox('Select record',list(rows),format_func=lambda x:f"{rows[x]['Date']} | {rows[x]['Category']} | {money(rows[x]['Amount'])} | {rows[x]['Note']}"); row=rows[ident]
        entry(row['Type'],row)
        if st.checkbox('Confirm deletion') and st.button('Delete selected transaction'): s.delete(u,ident); st.rerun()
    charts(d)
elif page=='Budgets':
    hero('Budget planner','Set a monthly spending limit and track progress'); m=st.selectbox('Month',months); current=s.account(u)['budgets'].get(m,0); limit=st.number_input('Monthly limit (PKR)',min_value=0.0,value=float(current),step=500.0)
    if st.button('Save budget',use_container_width=True): s.budget(u,m,limit); st.rerun()
    _,spent,_=a.totals(df[df.Month==m]); st.metric('Spent',money(spent)); st.metric('Remaining budget',money(current-spent))
    if current > 0:
        st.progress(float(max(0,min(spent/current,1.0))))
        if spent>current: st.warning('Budget exceeded!')
        else: st.success('Within budget')
    else: st.info('Set a positive budget to activate alerts.')
    st.subheader('Budget vs actual spending')
    budget_data=pd.DataFrame({'Metric':['Budget','Spent'],'Amount':[current,spent]})
    render(alt.Chart(budget_data).mark_bar(size=55,cornerRadiusEnd=6).encode(x='Metric:N',y='Amount:Q',color=alt.Color('Metric:N',scale=alt.Scale(range=['#2563eb','#f97316'])),tooltip=['Metric','Amount']).properties(height=300))
    charts(df[df.Month==m])
elif page=='Reports':
    hero('Monthly reports','Review performance and export your records'); m=st.selectbox('Reporting period',['All months']+months); d=df if m=='All months' else df[df.Month==m]; i,e,b=a.totals(d)
    for c,label,v in zip(st.columns(3),['Income','Expenses','Net savings'],[i,e,b]): c.metric(label,money(v))
    charts(d); st.dataframe(d.drop(columns=['id','Month']),use_container_width=True,hide_index=True); st.download_button('Download CSV',d.drop(columns=['id','Month']).to_csv(index=False).encode(),'expense-report.csv','text/csv')

elif page=='Savings Goals':
    hero('Savings goals','Plan your next milestone')
    goals=s.account(u).get('goals',{})
    with st.form('goal'):
        name=st.text_input('Goal name')
        target=st.number_input('Target (PKR)',min_value=1.0,step=500.0)
        saved=st.number_input('Amount allocated (PKR)',min_value=0.0,step=500.0)
        if st.form_submit_button('Save goal'):
            if name.strip(): s.goal(u,name.strip(),target,saved); st.rerun()
            else: st.error('Enter a goal name.')
    if goals:
        total_target=sum(g['target'] for g in goals.values()); total_saved=sum(g['saved'] for g in goals.values())
        c1,c2,c3=st.columns(3); c1.metric('Total target',money(total_target)); c2.metric('Allocated',money(total_saved)); c3.metric('Remaining',money(max(0,total_target-total_saved)))
    if goals:
        goal_data=pd.DataFrame([{'Goal':name,'Allocated':g['saved'],'Remaining':max(0,g['target']-g['saved'])} for name,g in goals.items()]).melt('Goal',var_name='Status',value_name='Amount')
        render(alt.Chart(goal_data).mark_bar(cornerRadiusEnd=5).encode(y='Goal:N',x=alt.X('Amount:Q',title='PKR'),color=alt.Color('Status:N',scale=alt.Scale(domain=['Allocated','Remaining'],range=['#34d399','#64748b'])),tooltip=['Goal','Status','Amount']).properties(height=max(180,45*len(goals))))
    for name,g in goals.items():
        st.subheader(name)
        st.metric('Allocated / target',f"{money(g['saved'])} / {money(g['target'])}")
        st.progress(float(min(g['saved']/g['target'],1)))
        if st.button('Remove goal',key='goal_'+name): s.remove_goal(u,name); st.rerun()
    st.caption('Goal allocations are manual planning records, not additional transactions.')
    charts(df)
elif page=='Insights':
    hero('Financial insights','Understand your spending habits')
    i,e,b=a.totals()
    c1,c2,c3=st.columns(3)
    c1.metric('Transactions',len(df)); c2.metric('Average expense',money(df.loc[df.Type=='Expense','Amount'].mean() if e else 0)); c3.metric('Expense ratio',f'{e/i:.1%}' if i else 'N/A')
    if b<0: st.warning('Expenses exceed income.')
    elif i: st.success('Income covers recorded expenses.')
    if e: st.info('Largest spending category: '+str(a.categories(df).sort_values('Amount',ascending=False).iloc[0]['Category']))
    charts(df)

elif page=='Settings':
    hero('Settings','Customize your ExpenseFlow workspace')
    st.selectbox('Choose theme',list(themes),key='appearance',index=list(themes).index(theme),on_change=change_theme)
    st.caption('Theme changes apply across all sections.')
