import pandas as pd
import streamlit as st
import plotly.express as px
from salespulse.theme import CSS, BRAND, heading
from salespulse.welcome import WELCOME_CSS, WELCOME
from salespulse.sample import sample_file
from html import escape
from salespulse.core import read_dataset, quality_report, clean, excel_sheets, dataset_state_key, export_dataset
from salespulse.analytics import answer_question, discover_insights, recommend_chart, business_metrics, compare_datasets, simulate_change

from salespulse.studio import STUDIO_CSS, STUDIO

st.set_page_config(page_title="SalesPulse | Analytics Workspace", page_icon="📊", layout="wide", initial_sidebar_state="collapsed")
st.markdown(CSS + STUDIO_CSS, unsafe_allow_html=True)
st.markdown(f'<div class="sp-top">{BRAND}<div class="sp-signature">KKM</div></div>', unsafe_allow_html=True)

# The illustration is shown only while the workspace is empty.
landing = st.empty()
files = st.file_uploader("Upload CSV or Excel files", type=["csv", "xlsx"], accept_multiple_files=True, help="Choose one or more CSV or Excel files.", key="uploads")
if not files:
    with landing.container():
        st.markdown(STUDIO, unsafe_allow_html=True)
if files:
    selected_file = st.selectbox("Active dataset", files, format_func=lambda f: f.name)
    nav_labels=["Overview","My datasets","Data quality","Clean data","Explore & visualize","Business intelligence","Ask your data","Compare datasets","Scenario planning","Export & reports"]
    nav_to_page=dict(zip(nav_labels,["Overview","My datasets","Data quality","Clean","Explore","Business","Ask","Compare","Scenario","Export"]))
    page=nav_to_page[st.radio("Workspace",nav_labels,horizontal=True,key="main_navigation")]
    file = selected_file
    try:
            raw=file.getvalue()
            sheet=0
            if file.name.lower().endswith(".xlsx"):
                sheet_names=excel_sheets(raw)
                sheet=st.selectbox("Worksheet",sheet_names,key="sheet_"+file.name)
            df = read_dataset(file.name, raw, sheet_name=sheet)
    except Exception as exc:
        st.error(f"{file.name}: {exc}"); st.stop()
    if df.empty and len(df.columns) == 0:
        st.warning(f"{file.name} has no tabular data."); st.stop()
    key = dataset_state_key(file.name, raw, sheet)
    page_descriptions={"Overview":"A clear snapshot of your dataset and its quality.","My datasets":"Switch between datasets loaded in this session.","Data quality":"Find missing values, duplicates and column-level warnings.","Clean":"Preview safe changes before applying them.","Explore":"Explore distributions, relationships and charts.","Business":"Review relevant business metrics and targets.","Ask":"Ask a supported question about this dataset.","Compare":"Compare records between uploaded datasets.","Scenario":"Explore a hypothetical change to a numeric metric.","Export":"Download cleaned data and an analysis summary."}
    st.markdown(heading(page, page_descriptions[page], f"{file.name} · {len(df):,} rows · {len(df.columns):,} columns"), unsafe_allow_html=True)
    state_key="cleaned_"+key
    history_key="history_"+key
    if state_key not in st.session_state: st.session_state[state_key]=df.copy()
    if history_key not in st.session_state: st.session_state[history_key]=[]
    cleaned = st.session_state[state_key]
    if page == "Overview":
        filtered=cleaned.copy()
        with st.expander("Filters",expanded=False):
            date_cols=[c for c in filtered.columns if pd.api.types.is_datetime64_any_dtype(filtered[c])]
            category_cols=list(filtered.select_dtypes(exclude="number").columns)
            fcols=st.columns(2)
            if date_cols:
                date_col= fcols[0].selectbox("Date field",date_cols,key="overview_date_"+key)
                valid_dates=filtered[date_col].dropna()
                if not valid_dates.empty:
                    lo,hi=valid_dates.min().date(),valid_dates.max().date()
                    chosen=fcols[1].date_input("Date range",value=(lo,hi),key="overview_range_"+key)
                    if isinstance(chosen,tuple) and len(chosen)==2:
                        filtered=filtered[filtered[date_col].dt.date.between(chosen[0],chosen[1])]
            if category_cols:
                category=fcols[0].selectbox("Category field",category_cols,key="overview_cat_"+key)
                values=filtered[category].dropna().astype(str).unique().tolist()
                selected=fcols[1].multiselect("Values",values,default=values,key="overview_values_"+key)
                filtered=filtered[filtered[category].astype(str).isin(selected)]
        a,b,c,d=st.columns(4); a.metric("Rows in view",f"{len(filtered):,}",help=f"Filtered from {len(cleaned):,} total rows"); b.metric("Columns",f"{len(filtered.columns):,}"); c.metric("Missing cells in view",f"{int(filtered.isna().sum().sum()):,}"); d.metric("Duplicate rows in view",f"{int(filtered.duplicated().sum()):,}")
        actual_metrics=business_metrics(filtered)
        if actual_metrics:
            metric_cols=st.columns(min(4,len(actual_metrics)))
            for metric_col,(metric_name,details) in zip(metric_cols,actual_metrics.items()): metric_col.metric(f"Total {metric_name.title()}",f"{details['total']:,.2f}",help=details['assumption'])
        main_col,quality_col=st.columns([1.35,1],gap="large")
        nums=list(filtered.select_dtypes(include="number").columns)
        with main_col:
            st.markdown("#### Dataset at a glance")
            if nums and cleaned[nums[0]].notna().any():
                fig=px.histogram(filtered.dropna(subset=[nums[0]]),x=nums[0],title=f"Distribution of {nums[0]}",template="plotly_white",color_discrete_sequence=["#0D9488"])
                fig.update_layout(height=300,margin=dict(l=12,r=12,t=55,b=20),font=dict(family="Arial, Segoe UI, sans-serif",color="#172033"),paper_bgcolor="white",plot_bgcolor="white")
                fig.update_xaxes(showgrid=False,zeroline=False); fig.update_yaxes(gridcolor="#E5EAF0",zeroline=False)
                st.plotly_chart(fig,use_container_width=True,config={"responsive":True,"displayModeBar":False})
            else: st.info("Add a numeric column to see a distribution chart.")
        with quality_col:
            st.markdown("#### Data completeness")
            quality=quality_report(filtered).sort_values("Completeness %")
            if not quality.empty:
                fig=px.bar(quality,x="Completeness %",y="Column",orientation="h",range_x=[0,100],template="plotly_white",color_discrete_sequence=["#6366F1"],text="Completeness %")
                fig.update_layout(height=min(420,max(270,32*len(quality))),margin=dict(l=12,r=18,t=30,b=20),font=dict(family="Arial, Segoe UI, sans-serif",color="#172033"),paper_bgcolor="white",plot_bgcolor="white",showlegend=False)
                fig.update_traces(texttemplate="%{text:.0f}%",textposition="outside",cliponaxis=False)
                fig.update_xaxes(showgrid=True,gridcolor="#E5EAF0",ticksuffix="%",zeroline=False); fig.update_yaxes(showgrid=False,automargin=True)
                st.plotly_chart(fig,use_container_width=True,config={"responsive":True,"displayModeBar":False})
            else: st.info("This dataset has no columns to assess.")
        st.markdown("#### Automatic observations")
        insights=discover_insights(filtered)
        if insights:
            for finding in insights[:8]: st.info(f"**{finding['title']}** — {finding['evidence']} Method: {finding['method']}")
        else: st.success("No missingness, duplicates, or strong numeric relationships were flagged by the current checks.")
        st.caption(f"Suggested chart: {recommend_chart(filtered)}")
        st.markdown("#### Dataset preview")
        preview_rows=st.slider("Preview rows",min_value=5,max_value=100, value=20,step=5)
        st.caption(f"Showing {min(preview_rows,len(filtered)):,} of {len(filtered):,} total rows.")
        st.dataframe(filtered.head(preview_rows),use_container_width=True,hide_index=True)
    elif page == "My datasets":
        st.dataframe(pd.DataFrame([{"Dataset":item.name,"Size (KB)":round(len(item.getvalue())/1024,1)} for item in files]),use_container_width=True,hide_index=True)
    elif page == "Data quality":
        st.dataframe(quality_report(cleaned),use_container_width=True)
        if cleaned.isna().any().any(): st.warning("Missing values exist. Review before cleaning.")
    elif page == "Clean":
        op=st.selectbox("Operation",["Remove duplicate rows","Remove rows with missing values","Fill missing values","Rename column","Change data type"],key="op"+key)
        col=st.selectbox("Column",list(cleaned.columns),key="col"+key) if len(cleaned.columns) else None
        strategy="mean"; value=None
        if op=="Fill missing values":
            strategy=st.selectbox("Fill strategy",["mean","median","mode","constant"],key="strat"+key)
            if strategy=="constant": value=st.text_input("Fill value",key="val"+key)
        if op=="Rename column": value=st.text_input("New column name",key="rename"+key)
        if op=="Change data type": value=st.selectbox("Convert to",["number","text","date"],key="dtype"+key)
        mapping={"Remove duplicate rows":"drop_duplicates","Remove rows with missing values":"drop_missing","Fill missing values":"fill_missing","Rename column":"rename","Change data type":"convert_type"}
        try: preview=clean(cleaned,mapping[op],col,strategy,value)
        except Exception as exc: st.error(str(exc)); preview=cleaned
        st.write(f"Preview: {len(cleaned)-len(preview):,} rows removed; {int((cleaned!=preview).fillna(False).sum().sum()) if cleaned.shape==preview.shape else 'shape changed'} cell values changed")
        st.dataframe(preview.head(100),use_container_width=True)
        x,y=st.columns(2)
        if x.button("Apply operation",key="apply"+key):
            st.session_state[history_key].append(cleaned.copy())
            st.session_state[state_key]=preview
            st.success("Applied to session copy.")
            st.rerun()
        undo_col, reset_col = st.columns(2)
        if undo_col.button("Undo last change",key="undo"+key,disabled=not st.session_state[history_key]):
            st.session_state[state_key]=st.session_state[history_key].pop()
            st.rerun()
        if reset_col.button("Reset to original",key="reset"+key):
            st.session_state[history_key].clear()
            st.session_state[state_key]=df.copy()
            st.rerun()
    elif page == "Explore":
        nums=list(cleaned.select_dtypes(include="number").columns); cats=list(cleaned.select_dtypes(exclude="number").columns)
        if nums: st.dataframe(cleaned[nums].describe().T,use_container_width=True)
        if len(nums)>1: st.plotly_chart(px.imshow(cleaned[nums].corr(numeric_only=True),text_auto=True,title="Correlation"),use_container_width=True)
        if len(cleaned.columns):
            chart=st.selectbox("Chart",["Histogram","Bar","Scatter","Box","Line","Area","Donut"],key="chart"+key)
            xcol=st.selectbox("X / category",list(cleaned.columns),key="x"+key)
            ycol=st.selectbox("Y / value",nums,key="y"+key) if nums else None
            if chart=="Histogram": fig=px.histogram(cleaned,x=xcol)
            elif chart=="Bar": fig=px.bar(cleaned,x=xcol,y=ycol if ycol!=xcol else None)
            elif chart=="Scatter" and ycol: fig=px.scatter(cleaned,x=xcol,y=ycol)
            elif chart=="Box" and ycol: fig=px.box(cleaned,x=xcol,y=ycol)
            elif chart=="Line" and ycol: fig=px.line(cleaned,x=xcol,y=ycol)
            elif chart=="Area" and ycol: fig=px.area(cleaned,x=xcol,y=ycol)
            elif chart=="Donut": fig=px.pie(cleaned,names=xcol,hole=.58)
            else: fig=None
            if fig:
                fig.update_layout(template="plotly_white",font=dict(family="Arial, Segoe UI, sans-serif",color="#172033"),paper_bgcolor="white",plot_bgcolor="white",margin=dict(l=12,r=12,t=55,b=24))
                st.plotly_chart(fig,use_container_width=True,config={"responsive":True,"displayModeBar":False})
    elif page == "Business":
        lookup={str(c).lower():c for c in cleaned.columns}
        sales=next((v for k,v in lookup.items() if any(t in k for t in ["sales","revenue"])),None)
        profit=next((v for k,v in lookup.items() if "profit" in k),None)
        if sales and pd.api.types.is_numeric_dtype(cleaned[sales]): st.metric(f"Total {sales}",f"{cleaned[sales].sum():,.2f}")
        if profit and pd.api.types.is_numeric_dtype(cleaned[profit]): st.metric(f"Total {profit}",f"{cleaned[profit].sum():,.2f}")
        if not sales and not profit: st.info("No numeric sales/revenue or profit field detected; general analysis remains available.")
        metric_options=[c for c in cleaned.select_dtypes(include="number").columns]
        if metric_options:
            st.markdown("#### KPI target")
            metric=st.selectbox("Metric to track",metric_options,key="goal_metric_"+key)
            current=float(cleaned[metric].sum())
            goal_key="goal_"+key+"_"+str(metric)
            target=st.number_input("Target total",min_value=0.0,value=float(st.session_state.get(goal_key,max(current,1.0))),key="goal_input_"+key+"_"+str(metric))
            st.session_state[goal_key]=target
            st.progress(min(max(current/target,0.0),1.0) if target>0 else 0.0)
            st.caption(f"Current {metric} total: {current:,.2f} / target {target:,.2f}. This target is stored for this session only.")
        date_col=next((c for c in cleaned.columns if "date" in str(c).lower() and pd.api.types.is_datetime64_any_dtype(cleaned[c])),None)
        if sales and date_col and pd.api.types.is_numeric_dtype(cleaned[sales]):
            trend=cleaned.dropna(subset=[date_col]).groupby(cleaned[date_col].dt.to_period("M").astype(str))[sales].sum().reset_index(name=sales)
            trend=trend.rename(columns={trend.columns[0]:"Month"})
            st.plotly_chart(px.line(trend,x="Month",y=sales,title=f"Monthly {sales}"),use_container_width=True)
        category=next((c for c in cleaned.columns if any(t in str(c).lower() for t in ["product","category","region"])),None)
        if sales and category and pd.api.types.is_numeric_dtype(cleaned[sales]):
            ranking=cleaned.groupby(category,dropna=False)[sales].sum().sort_values(ascending=False).head(10).reset_index()
            st.subheader(f"Top {category} by {sales}"); st.dataframe(ranking,use_container_width=True)
    elif page == "Ask":
        q=st.text_input("Ask about missing values, average, maximum, or summarize",key="q"+key).strip().lower()
        st.caption("Try: How many missing values? Summarize this dataset. What is the average of [numeric column name]?")
        if q: st.write(answer_question(cleaned,q))
    elif page == "Compare":
        st.write("Compare this worksheet with another uploaded dataset using a unique identifier.")
        others=[candidate for candidate in files if candidate.name != file.name]
        if not others:
            st.info("Upload a second dataset to compare.")
        else:
            other=st.selectbox("Dataset to compare",others,format_func=lambda f:f.name)
            other_df=read_dataset(other.name,other.getvalue())
            common=[c for c in cleaned.columns if c in other_df.columns]
            if not common:
                st.warning("The datasets have no shared column names.")
            else:
                key_col=st.selectbox("Unique record identifier",common)
                try:
                    result=compare_datasets(cleaned,other_df,key_col)
                    st.json(result["counts"])
                    st.write("New records"); st.dataframe(result["new"],use_container_width=True)
                    st.write("Removed records"); st.dataframe(result["removed"],use_container_width=True)
                    st.write("Changed cells"); st.dataframe(result["changed"],use_container_width=True)
                except ValueError as exc: st.error(str(exc))
    elif page == "Scenario":
        st.write("Explore a proportional change to a numeric baseline. This is a hypothetical calculation, not a forecast.")
        numeric_cols=list(cleaned.select_dtypes(include="number").columns)
        if numeric_cols:
            metric_col=st.selectbox("Numeric metric",numeric_cols)
            baseline=float(cleaned[metric_col].sum())
            pct=st.number_input("Change (%)",value=5.0,min_value=-100.0,max_value=1000.0)
            outcome=simulate_change(baseline,pct)
            a,b=st.columns(2); a.metric("Current baseline",f"{outcome['baseline']:,.2f}"); b.metric("Scenario result",f"{outcome['scenario']:,.2f}")
            st.caption(outcome["label"]+" Assumes the selected aggregate changes uniformly.")
        else: st.info("No numeric metrics are available for a scenario.")
    elif page == "Export":
        report_lines=["SalesPulse Analysis Report",f"File: {file.name}",f"Rows: {len(cleaned)}",f"Columns: {len(cleaned.columns)}",f"Missing cells: {int(cleaned.isna().sum().sum())}",f"Duplicate rows: {int(cleaned.duplicated().sum())}","", "Column quality:",quality_report(cleaned).to_string(index=False),"", "Numeric summary:",cleaned.describe().to_string() if len(cleaned.select_dtypes(include="number").columns) else "No numeric columns."]
        st.download_button("Download analysis report", "\n".join(report_lines).encode("utf-8"), file_name=file.name.rsplit('.',1)[0]+"_report.txt", mime="text/plain")
        st.download_button("Download cleaned CSV",export_dataset(cleaned,"csv"),file_name=file.name.rsplit('.',1)[0]+"_cleaned.csv",mime="text/csv")
        excel_bytes=export_dataset(cleaned,"xlsx")
        st.download_button("Download cleaned Excel",excel_bytes,file_name=file.name.rsplit('.',1)[0]+"_cleaned.xlsx",mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")


else:
    st.info("Upload a CSV or Excel file above to begin. You can add multiple datasets and switch between them from the sidebar.")







