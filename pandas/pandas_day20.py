
# ============================================================
# PANDAS DAY 20 — COMPLETE MASTERY WORKSHEET
# Topic: Exporting and Importing Data
#
# RULES:
# 1. Write logic ONLY under TODO.
# 2. Do not modify expected results.
# 3. Do not modify assertions.
# 4. Complete every exercise.
# 5. Run all assertions after implementation.
# ============================================================

import pandas as pd
import numpy as np
from pathlib import Path
import io
import os
import tempfile


# ============================================================
# SETUP — OUTPUT DIRECTORY
# ============================================================

output_dir = Path("pandas_day20_outputs")
output_dir.mkdir(exist_ok=True)

print("Output directory:", output_dir.resolve())


# ============================================================
# MAIN DATASET — SALES RECORDS
# ============================================================

sales = pd.DataFrame({
    "OrderID": ["O101", "O102", "O103", "O104", "O105", "O106"],
    "Customer": ["Arun", "Bala", "Chitra", "Dev", "Esha", "Farhan"],
    "Region": ["South", "North", "South", "West", "North", "West"],
    "OrderDate": [
        "2026-01-05", "2026-01-08", "2026-01-12",
        "2026-02-03", "2026-02-10", "2026-02-15"
    ],
    "Units": [2, 3, 1, 4, 2, 5],
    "Revenue": [1000, 1500, 800, 2400, 1200, 3000]
})

sales["OrderDate"] = pd.to_datetime(sales["OrderDate"])

original_sales = sales.copy()


# ============================================================
# TOPIC 1 — BASIC CSV EXPORT
# ============================================================

# ------------------------------------------------------------
# EXERCISE 1.1
# Subtopics:
# - to_csv()
# - File paths
# - index=False
# ------------------------------------------------------------

# TODO 1.1:
# Export the sales DataFrame to:
# output_dir / "sales.csv"
#
# Do not export the DataFrame index.
# Store the path in sales_csv_path.

# TODO: Write your logic here.

sales_csv_path = output_dir / "sales.csv"
sales.to_csv(sales_csv_path, index=False)

assert sales_csv_path.exists()

loaded_sales = pd.read_csv(sales_csv_path)

assert loaded_sales.shape == (6, 6)
assert loaded_sales.columns.tolist() == [
    "OrderID", "Customer", "Region",
    "OrderDate", "Units", "Revenue"
]
assert loaded_sales["Revenue"].sum() == 9900


# ------------------------------------------------------------
# EXERCISE 1.2
# Subtopics:
# - Reading exported CSV
# - parse_dates
# - Data validation
# ------------------------------------------------------------

# TODO 1.2:
# Read sales_csv_path again.
# Convert OrderDate into datetime while reading.
# Store the result in sales_csv_loaded.

# TODO: Write your logic here.
sales_csv_loaded = pd.read_csv(sales_csv_path)
sales_csv_loaded["OrderDate"] = pd.to_datetime(loaded_sales["OrderDate"])

assert pd.api.types.is_datetime64_any_dtype(
    sales_csv_loaded["OrderDate"]
)
assert sales_csv_loaded["OrderDate"].iloc[0] == pd.Timestamp("2026-01-05")
assert sales_csv_loaded["Revenue"].sum() == 9900


# ============================================================
# TOPIC 2 — EXPORTING SELECTED COLUMNS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 2.1
# Subtopics:
# - columns parameter
# - Selecting export columns
# ------------------------------------------------------------

# TODO 2.1:
# Export only these columns:
# OrderID, Region, Revenue
#
# Save as selected_sales.csv.
# Do not export the index.
# Store the path in selected_csv_path.

# TODO: Write your logic here.
selected_csv_path = output_dir / "selected_sales.csv"

sales.to_csv(selected_csv_path,columns=["OrderID","Region","Revenue"],index=False)

selected_loaded = pd.read_csv(selected_csv_path)

assert selected_loaded.columns.tolist() == [
    "OrderID", "Region", "Revenue"
]
assert selected_loaded.shape == (6, 3)
assert selected_loaded["Revenue"].sum() == 9900


# ------------------------------------------------------------
# EXERCISE 2.2
# Subtopics:
# - header parameter
# - Renaming exported headers
# ------------------------------------------------------------

# TODO 2.2:
# Export these columns:
# OrderID, Revenue
#
# Change the exported column names to:
# Order_Number, Total_Amount
#
# Save as renamed_headers.csv.
# Store the path in renamed_csv_path.

# TODO: Write your logic here.
renamed_csv_path = output_dir / "renamed_headers.csv"

sales.to_csv(renamed_csv_path,columns=["OrderID","Revenue"],header=["Order_Number","Total_Amount"],index=False)

renamed_loaded = pd.read_csv(renamed_csv_path)


assert renamed_loaded.columns.tolist() == [
    "Order_Number", "Total_Amount"
]
assert renamed_loaded["Total_Amount"].sum() == 9900


# ============================================================
# TOPIC 3 — HANDLING MISSING VALUES DURING EXPORT
# ============================================================

missing_sales = pd.DataFrame({
    "Employee": ["Arun", "Bala", "Chitra", "Dev", "Esha"],
    "Department": ["IT", "HR", None, "Finance", "IT"],
    "Bonus": [5000, None, 3000, None, 7000]
})


# ------------------------------------------------------------
# EXERCISE 3.1
# Subtopics:
# - na_rep
# - Exporting missing values
# ------------------------------------------------------------

# TODO 3.1:
# Export missing_sales to missing_sales.csv.
#
# Represent every missing value as the text "MISSING".
# Do not export the index.
# Store the path in missing_csv_path.

# TODO: Write your logic here.

missing_csv_path = output_dir / "missing_sales.csv"
missing_sales.to_csv(missing_csv_path,index=False,na_rep="MISSING")

with open(missing_csv_path, "r", encoding="utf-8") as file:
    missing_file_text = file.read()

assert "MISSING" in missing_file_text


# ------------------------------------------------------------
# EXERCISE 3.2
# Subtopics:
# - na_values
# - Importing missing values
# ------------------------------------------------------------

# TODO 3.2:
# Read missing_csv_path.
# Tell Pandas that "MISSING" represents a missing value.
# Store the result in missing_loaded.

# TODO: Write your logic here.

missing_loaded = pd.read_csv(missing_csv_path,na_values=["MISSING"])


assert missing_loaded["Department"].isna().sum() == 1
assert missing_loaded["Bonus"].isna().sum() == 2
assert missing_loaded["Bonus"].sum() == 15000


# ============================================================
# TOPIC 4 — DATE FORMATTING DURING CSV EXPORT
# ============================================================

# ------------------------------------------------------------
# EXERCISE 4.1
# Subtopics:
# - date_format
# - Date representation
# ------------------------------------------------------------

# TODO 4.1:
# Export sales to formatted_dates.csv.
#
# Export OrderDate in DD-MM-YYYY format.
# Do not export the index.
# Store the path in formatted_dates_path.

# TODO: Write your logic here.
formatted_dates_path = output_dir / "formatted_dates.csv"
sales.to_csv(formatted_dates_path,index=False,date_format="%d-%m-%Y")

formatted_dates_loaded = pd.read_csv(formatted_dates_path)

assert formatted_dates_loaded["OrderDate"].tolist() == [
    "05-01-2026",
    "08-01-2026",
    "12-01-2026",
    "03-02-2026",
    "10-02-2026",
    "15-02-2026"
]


# ============================================================
# TOPIC 5 — ENCODING
# ============================================================

unicode_data = pd.DataFrame({
    "Employee": ["Arun", "Kavi", "Meena"],
    "City": ["Chennai", "தமிழ்நாடு", "மதுரை"],
    "Score": [85, 92, 88]
})


# ------------------------------------------------------------
# EXERCISE 5.1
# Subtopics:
# - encoding
# - UTF-8
# - Unicode text
# ------------------------------------------------------------

# TODO 5.1:
# Export unicode_data to unicode_data.csv.
#
# Use UTF-8-SIG encoding.
# Do not export the index.
# Store the path in unicode_csv_path.

# TODO: Write your logic here.

unicode_csv_path = output_dir / "unicode_data.csv"
unicode_data.to_csv(unicode_csv_path,index=False,encoding="utf-8-sig")
unicode_loaded = pd.read_csv(
    unicode_csv_path,
    encoding="utf-8-sig"
)

assert unicode_loaded["City"].tolist() == [
    "Chennai", "தமிழ்நாடு", "மதுரை"
]
assert unicode_loaded["Score"].sum() == 265


# ============================================================
# TOPIC 6 — JSON EXPORT
# ============================================================

json_data = pd.DataFrame({
    "Product": ["Laptop", "Mouse", "Keyboard"],
    "Quantity": [2, 5, 3],
    "Price": [50000, 700, 1500]
})


# ------------------------------------------------------------
# EXERCISE 6.1
# Subtopics:
# - to_json()
# - orient="records"
# - JSON export
# ------------------------------------------------------------

# TODO 6.1:
# Export json_data to products.json.
#
# Use orient="records".
# Store the path in json_path.

# TODO: Write your logic here.
json_path = output_dir / "products.json"
json_str = json_data.to_json(json_path,orient="records")

assert json_path.exists()


# ------------------------------------------------------------
# EXERCISE 6.2
# Subtopics:
# - read_json()
# - JSON import
# - Round-trip validation
# ------------------------------------------------------------

# TODO 6.2:
# Read products.json into products_loaded.
# Use the same orientation used during export.

# TODO: Write your logic here.

products_loaded = pd.read_json(json_path,orient="records")

assert products_loaded.shape == (3, 3)
assert products_loaded["Product"].tolist() == [
    "Laptop", "Mouse", "Keyboard"
]
assert products_loaded["Price"].sum() == 52200


# ============================================================
# TOPIC 7 — EXCEL EXPORT
# ============================================================

# ------------------------------------------------------------
# EXERCISE 7.1
# Subtopics:
# - to_excel()
# - sheet_name
# - index=False
# ------------------------------------------------------------

# TODO 7.1:
# Export sales to sales_report.xlsx.
#
# Sheet name: Sales
# Do not export the index.
# Store the path in excel_path.

# TODO: Write your logic here.
excel_path = output_dir / "sales_report.xlsx"
sales.to_excel(excel_path,index=False,sheet_name="Sales")

assert excel_path.exists()

excel_loaded = pd.read_excel(
    excel_path,
    sheet_name="Sales"
)

assert excel_loaded.shape == (6, 6)
assert excel_loaded["Revenue"].sum() == 9900


# ------------------------------------------------------------
# EXERCISE 7.2
# Subtopics:
# - ExcelWriter
# - Multiple sheets
# ------------------------------------------------------------

# Create a second DataFrame for the same workbook.

region_summary = (
    sales.groupby("Region", as_index=False)
    .agg(
        TotalRevenue=("Revenue", "sum"),
        TotalOrders=("OrderID", "count")
    )
)

# TODO 7.2:
# Use pd.ExcelWriter() to create:
# complete_sales_report.xlsx
#
# Write sales into a sheet named "Sales".
# Write region_summary into a sheet named "Region Summary".
#
# Do not export indexes.
# Store the path in complete_excel_path.

# TODO: Write your logic here.

# TODO: Write your logic here.
complete_excel_path = output_dir / "complete_sales_report.xlsx"

with pd.ExcelWriter(complete_excel_path, engine="openpyxl") as writer:
    sales.to_excel(writer, sheet_name="Sales", index=False)
    region_summary.to_excel(writer, sheet_name="Region Summary", index=False)


sales_sheet_loaded = pd.read_excel(
    complete_excel_path,
    sheet_name="Sales"
)

region_sheet_loaded = pd.read_excel(
    complete_excel_path,
    sheet_name="Region Summary"
)

assert sales_sheet_loaded.shape == (6, 6)
assert region_sheet_loaded.shape == (3, 3)
assert region_sheet_loaded["TotalRevenue"].sum() == 9900


# ============================================================
# TOPIC 8 — PICKLE EXPORT
# ============================================================

inventory = pd.DataFrame({
    "ProductID": ["P01", "P02", "P03"],
    "Stock": [100, 50, 75],
    "Price": [250.50, 100.00, 450.75]
})

inventory = inventory.set_index("ProductID")


# ------------------------------------------------------------
# EXERCISE 8.1
# Subtopics:
# - to_pickle()
# - Preserving DataFrame structure
# ------------------------------------------------------------

# TODO 8.1:
# Export inventory to inventory.pkl.
# Store the path in pickle_path.

# TODO: Write your logic here.
pickle_path = output_dir / "inventory.pkl"
inventory.to_pickle(pickle_path)

assert pickle_path.exists()


# ------------------------------------------------------------
# EXERCISE 8.2
# Subtopics:
# - read_pickle()
# - Dtype preservation
# - Index preservation
# ------------------------------------------------------------

# TODO 8.2:
# Read inventory.pkl into inventory_loaded.

# TODO: Write your logic here.
inventory_loaded = pd.read_pickle(pickle_path)

pd.testing.assert_frame_equal(
    inventory_loaded,
    inventory
)

assert inventory_loaded.index.name == "ProductID"
assert inventory_loaded["Price"].dtype == inventory["Price"].dtype


# ============================================================
# TOPIC 9 — COMPRESSED CSV EXPORT
# ============================================================

# ------------------------------------------------------------
# EXERCISE 9.1
# Subtopics:
# - Compression
# - gzip
# - Reading compressed CSV
# ------------------------------------------------------------

# TODO 9.1:
# Export sales to sales_compressed.csv.gz.
#
# Use gzip compression.
# Do not export the index.
# Store the path in compressed_path.

# TODO: Write your logic here.
compressed_path = output_dir / "sales_compressed.csv.gz"
sales.to_csv(compressed_path,index=False,compression="gzip")

assert compressed_path.exists()


# ------------------------------------------------------------
# EXERCISE 9.2
# Subtopics:
# - Reading compressed files
# - Validation
# ------------------------------------------------------------

# TODO 9.2:
# Read the compressed CSV into compressed_loaded.
# Let Pandas identify the compression from the file extension.

# TODO: Write your logic here.

compressed_loaded = pd.read_csv(compressed_path)

assert compressed_loaded.shape == (6, 6)
assert compressed_loaded["Revenue"].sum() == 9900


# ============================================================
# TOPIC 10 — FINAL PRACTICAL REPORT
# ============================================================

# We want to prepare a report that contains:
# Region, TotalRevenue, TotalUnits, AverageRevenue.
#
# Use the sales DataFrame.


# ------------------------------------------------------------
# EXERCISE 10.1
# Subtopics:
# - Grouped analysis
# - Aggregation
# - Exporting an analysis result
# ------------------------------------------------------------

# TODO 10.1:
# Group sales by Region.
#
# Create these columns:
# Region
# TotalRevenue -> sum of Revenue
# TotalUnits -> sum of Units
# AverageRevenue -> mean of Revenue
#
# Sort by TotalRevenue from highest to lowest.
# Store the result in final_report.

# TODO: Write your logic here.
final_report = (sales.groupby("Region",as_index=False).agg(
                       TotalRevenue=("Revenue","sum"),
                       TotalUnits=("Units","sum"),
                       AverageRevenue=("Revenue","mean")
                 ).sort_values(by="TotalRevenue",ascending=False)
             )
assert final_report["Region"].tolist() == [
    "West", "North", "South"
]

assert final_report["TotalRevenue"].tolist() == [
    5400, 2700, 1800
]

assert final_report["TotalUnits"].tolist() == [
    9, 5, 3
]

assert final_report["AverageRevenue"].tolist() == [
    2700.0, 1350.0, 900.0
]


# ------------------------------------------------------------
# EXERCISE 10.2
# Subtopics:
# - Exporting final reports
# - CSV and Excel
# - Final validation
# ------------------------------------------------------------

# TODO 10.2:
# Export final_report into:
#
# final_region_report.csv
# final_region_report.xlsx
#
# Do not export the index.
#
# Store the two paths in:
# final_csv_path
# final_excel_path

# TODO: Write your logic here.
final_csv_path = output_dir / "final_region_report.csv"
final_excel_path = output_dir / "final_region_report.xlsx"

final_report.to_csv(final_csv_path,index=False)
final_report.to_excel(final_excel_path,index=False)

assert final_csv_path.exists()
assert final_excel_path.exists()

final_csv_loaded = pd.read_csv(final_csv_path)
final_excel_loaded = pd.read_excel(final_excel_path)

assert final_csv_loaded.shape == (3, 4)
assert final_excel_loaded.shape == (3, 4)

assert final_csv_loaded["TotalRevenue"].sum() == 9900
assert final_excel_loaded["TotalRevenue"].sum() == 9900


# ============================================================
# FINAL VERIFICATION
# ============================================================

# The original sales DataFrame must remain unchanged.

assert sales.equals(original_sales)

print("\n========================================")
print("PANDAS DAY 20 — MASTERY WORKSHEET")
print("========================================")

print("Topic 1: Basic CSV export completed")
print("Topic 2: Selected columns and headers completed")
print("Topic 3: Missing-value export completed")
print("Topic 4: Date formatting completed")
print("Topic 5: Encoding completed")
print("Topic 6: JSON export completed")
print("Topic 7: Excel export completed")
print("Topic 8: Pickle export completed")
print("Topic 9: Compressed CSV completed")
print("Topic 10: Final practical report completed")

print("\nALL DAY 20 ASSERTIONS PASSED!")
print("Output files saved in:", output_dir.resolve())
