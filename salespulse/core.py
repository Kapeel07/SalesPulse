import pandas as pd
from io import BytesIO
import hashlib

SUPPORTED = {"csv", "xlsx"}

def read_dataset(name: str, data: bytes, sheet_name=0) -> pd.DataFrame:
    suffix = name.rsplit(".", 1)[-1].lower() if "." in name else ""
    if suffix not in SUPPORTED:
        raise ValueError("Unsupported file type. Upload a CSV or XLSX file.")
    if not data:
        raise ValueError("The uploaded file is empty.")
    try:
        if suffix == "xlsx":
            return pd.read_excel(BytesIO(data), sheet_name=sheet_name)
        for encoding in ("utf-8-sig", "utf-8", "cp1252", "latin-1"):
            try:
                return pd.read_csv(BytesIO(data), encoding=encoding)
            except UnicodeDecodeError:
                continue
        raise ValueError("Could not decode this CSV. Save it as UTF-8 and retry.")
    except pd.errors.EmptyDataError as exc:
        raise ValueError("The CSV contains no data or header row.") from exc

def quality_report(df):
    missing = df.isna().sum()
    report = pd.DataFrame({"Column": df.columns, "Data type": [str(t) for t in df.dtypes],
        "Missing": missing.values, "Missing %": (df.isna().mean()*100).round(2).values,
        "Unique": df.nunique(dropna=True).values})
    report["Completeness %"] = (100 - report["Missing %"]).round(2)
    report["Duplicate rows"] = int(df.duplicated().sum())
    report["Warnings"] = ["High missingness" if pct >= 50 else "Constant column" if unique <= 1 and len(df) > 1 else "" for pct, unique in zip(report["Missing %"], report["Unique"])]
    return report

def excel_sheets(data: bytes):
    if not data: raise ValueError("The uploaded file is empty.")
    try:
        return pd.ExcelFile(BytesIO(data)).sheet_names
    except Exception as exc:
        raise ValueError("Could not read this Excel workbook.") from exc

def clean(df, operation, column=None, strategy=None, value=None):
    result = df.copy()
    if operation == "drop_duplicates": return result.drop_duplicates()
    if operation == "drop_missing": return result.dropna()
    if operation == "fill_missing":
        if column not in result: raise ValueError("Select a valid column.")
        if strategy in ("mean", "median"):
            numeric=pd.to_numeric(result[column], errors="coerce")
            if numeric.notna().sum() == 0:
                raise ValueError(f"Cannot calculate {strategy}: column {column!r} has no valid numeric values.")
            fill = numeric.mean() if strategy == "mean" else numeric.median()
        elif strategy == "mode":
            modes = result[column].mode(dropna=True)
            if modes.empty: raise ValueError("No non-missing mode is available.")
            fill = modes.iloc[0]
        elif strategy == "constant":
            fill = value
            if fill is None or (isinstance(fill,str) and not fill.strip()):
                raise ValueError("Enter a non-empty constant value.")
        else: raise ValueError("Choose mean, median, mode, or constant.")
        return result.assign(**{column: result[column].fillna(fill)})
    if operation == "convert_type":
        if column not in result: raise ValueError("Select a valid column.")
        target = str(value)
        try:
            if target == "number": result[column] = pd.to_numeric(result[column], errors="raise")
            elif target == "text": result[column] = result[column].astype("string")
            elif target == "date": result[column] = pd.to_datetime(result[column], errors="raise")
            else: raise ValueError("Choose number, text, or date.")
        except (TypeError, ValueError) as exc:
            raise ValueError(f"Values in {column!r} cannot all be converted to {target}.") from exc
        return result
    if operation == "rename":
        if column not in result: raise ValueError("Select a valid column.")
        new_name = str(value).strip()
        if not new_name or (new_name != column and new_name in result.columns): raise ValueError("Enter a non-empty, unused column name.")
        return result.rename(columns={column:new_name})
    raise ValueError("Unknown cleaning operation.")


def dataset_state_key(name: str, data: bytes, worksheet=0) -> str:
    """Stable session key that distinguishes changed files and workbook sheets."""
    digest=hashlib.sha256(data).hexdigest()[:20]
    return f"{name}:{worksheet}:{digest}"


def export_dataset(df: pd.DataFrame, file_format: str) -> bytes:
    """Serialize a DataFrame without changing it."""
    if file_format == "csv":
        return df.to_csv(index=False).encode("utf-8-sig")
    if file_format == "xlsx":
        output=BytesIO()
        df.to_excel(output,index=False,engine="openpyxl")
        return output.getvalue()
    raise ValueError("Export format must be csv or xlsx.")
