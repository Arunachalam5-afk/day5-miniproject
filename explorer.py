import pandas as pd

# Step 4 - Load Data
def load_data():
    try:
        df = pd.read_excel(
            r"C:\Users\dell\OneDrive\Desktop\day5_project\titanic_150.csv"
        )

        print("\nFile loaded successfully")
        return df

    except FileNotFoundError:
        print("File not found.")
        return None

    except Exception as e:
        print("Error:", e)
        return None


# Step 5 - Inspect Shape & Columns
def inspect_data(df):
    print("\nShape:", df.shape)

    print("\nColumns & Data Types:")
    print(df.dtypes)

    print("\nFirst 5 Rows:")
    print(df.head())


# Step 6 - Check Missing Values
def check_missing(df):
    print("\nMissing Values:")

    missing = df.isnull().sum()
    pct = (missing / len(df) * 100).round(2)

    summary = pd.DataFrame({
        "Count": missing,
        "Percent (%)": pct
    })

    print(summary[summary["Count"] > 0])


# Step 7 - Summary Statistics
def summary_stats(df):
    print("\nSummary Statistics (Numeric Columns):")

    print(
        df.describe().T[
            ['mean', '50%', 'std', 'min', 'max']
        ].rename(columns={'50%': 'median'})
    )


# Step 8 - Detect Outliers
def detect_outliers(df):
    print("\nOutlier Detection (IQR Method):")

    numeric_cols = df.select_dtypes(include='number').columns

    for col in numeric_cols:
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)

        IQR = Q3 - Q1

        outliers = df[
            (df[col] < Q1 - 1.5 * IQR) |
            (df[col] > Q3 + 1.5 * IQR)
        ]

        print(f"{col}: {len(outliers)} outlier(s)")


# Step 9 - Main
if __name__ == "__main__":

    df = load_data()

    if df is not None:
        inspect_data(df)
        check_missing(df)
        summary_stats(df)
        detect_outliers(df)