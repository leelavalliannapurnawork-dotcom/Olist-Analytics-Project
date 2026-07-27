import sqlite3
import pandas as pd
from pathlib import Path
project_root = Path(__file__).resolve().parent.parent
data_folder = project_root/"data"
database_folder = project_root/"database"
database_path = database_folder/"olist.db"
# print(project_root)
# print(data_folder)
# print(database_folder)
# print(database_path)
conn = sqlite3.connect(database_path)
csv_files = list(data_folder.glob("*.csv"))
# print(csv_files)
# for csv_file in csv_files:
#     print(csv_file.name)
# for csv_file in csv_files:
#     print(f"Name   : {csv_file.name}")
#     print(f"Stem   : {csv_file.stem}")
#     print(f"Suffix : {csv_file.suffix}")
#     print("-" * 40)
for csv_file in csv_files:
    # print(f"Importing{csv_file.name}...")
    df = pd.read_csv(csv_file)
    table_name = csv_file.stem
    df.to_sql(table_name,
              conn,
              if_exists = 'replace',
              index =False)
    print(f"Imported{table_name} into Sqliite database")
