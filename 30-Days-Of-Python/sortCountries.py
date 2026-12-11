# sorts countries
import requests
from pprint import pformat
import pandas as pd


url = "https://raw.githubusercontent.com/Asabeneh/30-Days-Of-Python/master/data/countries-data.py"

'''
sample data:
[
    {
        "name": "Afghanistan",
        "capital": "Kabul",
        "languages": [
            "Pashto",
            "Uzbek",
            "Turkmen"
        ],
        "population": 27657145,
        "flag": "https://restcountries.eu/data/afg.svg",
        "currency": "Afghan afghani"
    },
    {
        "name": "Åland Islands",
        "capital": "Mariehamn",
        "languages": [
            "Swedish"
        ],
        "population": 28875,
        "flag": "https://restcountries.eu/data/ala.svg",
        "currency": "Euro"
    }, ...
'''

response = requests.get(url)
response.raise_for_status()

countries = response.json()

pd.set_option("display.max_columns", None)
pd.set_option("display.max_rows", None)

df = pd.json_normalize(countries)

def printSample(lst):
    print(pformat(lst[:3], sort_dicts=False)[:-1]+ ", ...]")

RED = "\033[31m"
RESET = "\033[0m"

print("")
print('='*56)
print(f"{'Country Sorter':^50}")
print('='*56)
print("")
print('-'*56)
print("Source: github.com/Asabeneh/30-Days-Of-Python/blob/master/data/countries-data.py")
print(f"Length: {len(countries)}")
print("Sample data:")
printSample(countries)
print()
print('-'*56)

while True:
    print("Name(1), Capital(2), Population(3), Language(4), Quit(5)")
    sort_no = input("Sort by (1,2,3,4,5): ")
    
    if sort_no not in ("1", "2", "3", "4"):
        print('='*56)
        print()
        break
    else:
        print('-'*56)

    sort_dic = {
        "1": "name",
        "2": "capital",
        "3": "population",
        "4": "languages",
    }

    sort_key = sort_dic[sort_no]

    def language():
        df_lang = df[["languages"]].explode('languages')
        lang_df = (
            df_lang['languages']
            .value_counts()
            .reset_index()
            .rename(columns={'languages': 'language', 'count': 'official countries'})
        )
        return lang_df


    def sorting(key):
        k = "capital" if key == "name" else "official countries" if key == "languages" else key

        asc = False if key == "population" or key == "languages" else True
        nm = "language" if key == "languages" else "name"
        df_sort = df

        if key == "languages":
            df_sort = language()
            df_sort = df_sort.sort_values(
                by=k,
                ascending=asc,
                key=lambda col: col.replace("", pd.NA)
            )
        else:
            df_sort = df_sort.sort_values(
                by=key,
                ascending=asc,
                key=lambda col: col.replace("", pd.NA)
            )
            df_sort = df_sort[df_sort[key] != ""]

        df_subset = df_sort[[nm, k]]
        df_f5 = df_subset.head(5)
        df_l5 = df_subset.tail(5)

        combined_df = pd.concat([df_f5, df_l5])
        max_len_name = max(combined_df[nm].astype(str).str.len().max(), len(nm))
        max_len_key = max(combined_df[k].astype(str).str.len().max(), len(k))
        return combined_df, max_len_name, max_len_key

    sort_df, len_n, len_k = sorting(sort_key)

    print(f"{RED}{sort_df.head(1).to_string(index=False, col_space=[len_n, len_k]).splitlines()[0]}{RESET}")

    print(sort_df[:5].to_string(header=False, index=False, col_space=[len_n, len_k]))

    print(f"{'.':>{len_n}}{'.':>{len_k + 1}}\n" * 3, end="")

    print(sort_df[-5:].to_string(header=False, index=False, col_space=[len_n, len_k]))
    print('-'*56)