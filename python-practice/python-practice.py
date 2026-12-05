"""Python practice"""
from pathlib import Path
import kagglehub
import pandas as pd


def clean_dataframe(df: pd.DataFrame) -> pd.DataFrame:
   
    df.columns = (
        df.columns.astype(str)
        .str.strip()
        .str.lower()
        .str.replace(r"[^\w\s]", "", regex=True)
        .str.replace(r"\s+", "_", regex=True)
    )

    
    df = df.dropna(how="all").dropna(axis=1, how="all").drop_duplicates()

    
    for col in df.select_dtypes(include=["object", "string"]).columns:
        series = df[col].astype("string").str.strip()

       
        non_null = series.dropna()
        if len(non_null) > 0:
            numeric_candidate = non_null.str.replace(r"[$₹€£,%\s]", "", regex=True)
            converted = pd.to_numeric(numeric_candidate, errors="coerce")

           
            if converted.notna().mean() >= 0.8:
                df[col] = pd.to_numeric(
                    series.str.replace(r"[$₹€£,%\s]", "", regex=True),
                    errors="coerce",
                )
                continue

       
        df[col] = series.replace({"": pd.NA, "na": pd.NA, "n/a": pd.NA, "null": pd.NA, "?": pd.NA})

   
    for col in df.columns:
        if "date" in col or col.endswith("_dt") or col.endswith("_d"):
            parsed = pd.to_datetime(df[col], format="mixed", errors="coerce")
            if parsed.notna().mean() >= 0.5:
                df[col] = parsed

   
    id_cols = [c for c in df.columns if c == "id" or c.endswith("_id")]
    if id_cols:
        df = df.dropna(subset=[id_cols[0]]).drop_duplicates(subset=[id_cols[0]], keep="first")

   
    for col in df.select_dtypes(include="number").columns:
        if df[col].isna().any():
            df[col] = df[col].fillna(df[col].median())

    for col in df.select_dtypes(include=["object", "string"]).columns:
        if df[col].isna().any():
            mode = df[col].mode(dropna=True)
            if not mode.empty:
                df[col] = df[col].fillna(mode.iloc[0])

    return df


def main() -> None:
   
    dataset_dir = Path(kagglehub.dataset_download("santosh1974/loan-data-csv"))
    print("Dataset directory:", dataset_dir)

    csv_files = list(dataset_dir.rglob("*.csv"))
    if not csv_files:
        raise FileNotFoundError(f"No CSV files found in {dataset_dir}")

    for csv_path in csv_files:
        print(f"\nProcessing: {csv_path.name}")
        raw_df = pd.read_csv(
            csv_path,
            na_values=["", "NA", "N/A", "null", "NULL", "None", "?", "-"],
            skipinitialspace=True,
            low_memory=False,
        )
        print(f"Raw shape: {raw_df.shape}")

        cleaned_df = clean_dataframe(raw_df)
        print(f"Cleaned shape: {cleaned_df.shape}")
        print("Columns & dtypes:\n", cleaned_df.dtypes)

        output_path = Path(f"cleaned_{csv_path.name}")
        cleaned_df.to_csv(output_path, index=False)
        print(f"Saved cleaned file to: {output_path.resolve()}")


if __name__ == "__main__":
    main()