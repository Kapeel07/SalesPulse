"""Validated analysis helpers shared by the SalesPulse interface."""
import pandas as pd


def recommend_chart(df: pd.DataFrame) -> str:
    numeric = list(df.select_dtypes(include="number").columns)
    categorical = list(df.select_dtypes(exclude="number").columns)
    if len(numeric) >= 2:
        return "scatter"
    if numeric and categorical:
        return "bar"
    if numeric:
        return "histogram"
    return "bar-count"


def discover_insights(df: pd.DataFrame) -> list[dict]:
    """Return evidence-based dataset observations, not causal explanations."""
    findings = []
    if df.empty:
        return findings
    missing = df.isna().sum()
    for col, count in missing.items():
        if count:
            findings.append({"kind":"quality", "title":f"{col} has missing values",
                "evidence":f"{int(count)} of {len(df)} rows ({count/len(df):.1%}) are missing.",
                "columns":[str(col)], "method":"Counted null cells."})
    duplicate_count = int(df.duplicated().sum())
    if duplicate_count:
        findings.append({"kind":"quality", "title":"Duplicate rows found",
            "evidence":f"{duplicate_count} rows duplicate an earlier row.", "columns":list(map(str,df.columns)),
            "method":"Pandas full-row duplicate check."})
    for col in df.select_dtypes(include="number"):
        values = df[col].dropna()
        if len(values) >= 4:
            q1, q3 = values.quantile([.25,.75]); iqr=q3-q1
            outliers=int(((values < q1-1.5*iqr) | (values > q3+1.5*iqr)).sum()) if iqr else 0
            if outliers:
                findings.append({"kind":"distribution", "title":f"Potential outliers in {col}",
                    "evidence":f"{outliers} values fall outside the 1.5×IQR fences.", "columns":[str(col)],
                    "method":"Tukey IQR rule; flags require human review."})
    numeric=df.select_dtypes(include="number")
    if numeric.shape[1] >= 2:
        corr=numeric.corr().abs()
        for i,left in enumerate(corr.columns):
            for right in corr.columns[i+1:]:
                value=corr.loc[left,right]
                if pd.notna(value) and value >= .8:
                    findings.append({"kind":"relationship", "title":f"Strong association: {left} and {right}",
                        "evidence":f"Absolute Pearson correlation is {value:.2f}.", "columns":[str(left),str(right)],
                        "method":"Pairwise Pearson correlation; association does not imply causation."})
    return findings


def business_metrics(df: pd.DataFrame) -> dict:
    """Compute only numeric totals with distinct field meanings."""
    aliases={"revenue":("revenue","sales"),"profit":("profit",),"expense":("expense","expenses"),"cost":("cost","cogs"),"quantity":("quantity","qty")}
    out={}
    for metric, hints in aliases.items():
        col=next((c for c in df.columns if any(h in str(c).lower() for h in hints)),None)
        if col is not None and pd.api.types.is_numeric_dtype(df[col]):
            out[metric]={"column":col,"total":float(df[col].sum(skipna=True)),"assumption":"Summed numeric column based on its name; confirm meaning and units."}
    return out


def answer_question(df: pd.DataFrame, question: str) -> str:
    q=question.casefold()
    if "missing" in q:
        return f"There are {int(df.isna().sum().sum())} missing cells across {len(df)} rows."
    if "duplicate" in q:
        return f"There are {int(df.duplicated().sum())} duplicate rows."
    if "summar" in q:
        return f"The dataset has {len(df)} rows and {len(df.columns)} columns: {', '.join(map(str,df.columns))}."
    numeric=list(df.select_dtypes(include="number").columns)
    chosen=next((c for c in numeric if str(c).casefold() in q),None)
    if chosen is None and any(token in q for token in ("average","mean")) and len(numeric)==1:
        chosen=numeric[0]
    if chosen is not None and any(token in q for token in ("average","mean")):
        return f"Mean {chosen} is {df[chosen].mean():,.4g} ({df[chosen].notna().sum()} non-missing values)."
    return "I cannot answer that reliably. Ask about missing values, duplicates, a summary, or the average of a numeric column by its exact name."


def compare_datasets(before: pd.DataFrame, after: pd.DataFrame, key: str) -> dict:
    """Compare rows using a validated unique identifier column."""
    if key not in before.columns or key not in after.columns:
        raise ValueError("The selected key must exist in both datasets.")
    if before[key].isna().any() or after[key].isna().any():
        raise ValueError("The key column contains missing values; comparison is ambiguous.")
    if before[key].duplicated().any() or after[key].duplicated().any():
        raise ValueError("The key column must be unique in both datasets.")
    left=before.set_index(key, drop=False); right=after.set_index(key, drop=False)
    old_ids=set(left.index); new_ids=set(right.index)
    common=old_ids & new_ids
    shared=[c for c in before.columns if c in after.columns and c != key]
    changed=[]
    for row_id in common:
        for col in shared:
            a,b=left.at[row_id,col],right.at[row_id,col]
            equal=(pd.isna(a) and pd.isna(b)) or a==b
            if not equal:
                changed.append({key:row_id,"column":col,"before":a,"after":b})
    return {"new":right.loc[list(new_ids-old_ids)].reset_index(drop=True),
            "removed":left.loc[list(old_ids-new_ids)].reset_index(drop=True),
            "changed":pd.DataFrame(changed,columns=[key,"column","before","after"]),
            "counts":{"new":len(new_ids-old_ids),"removed":len(old_ids-new_ids),"changed_cells":len(changed)}}

def simulate_change(value: float, percent: float) -> dict:
    """Simple hypothetical proportional scenario; not a forecast."""
    if not pd.notna(value) or not pd.notna(percent):
        raise ValueError("Enter finite numeric values.")
    if abs(percent) > 10000:
        raise ValueError("Scenario percentage is outside the supported range.")
    return {"baseline":float(value),"percent_change":float(percent),
            "scenario":float(value)*(1+float(percent)/100),"label":"Hypothetical scenario; not a prediction."}
