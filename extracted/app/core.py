import pandas as pd
def normalize(df):
    df=df.copy()
    df.columns=[str(x).strip().lower().replace(" ","_") for x in df.columns]
    df=df.rename(columns={"e-mail":"email","mail":"email","full_name":"name",
                          "organization":"company","org":"company",
                          "provenance":"source","lawful_basis":"consent_basis"})
    if "email" not in df.columns: raise ValueError("Required column missing: email")
    for col in ["name","email","company","source","consent_basis","notes"]:
        if col not in df.columns: df[col]=""
        df[col]=df[col].fillna("").astype(str).str.strip()
    df["email"]=df["email"].str.lower()
    df=df[df.email.str.match(r"^[^\s@]+@[^\s@]+\.[^\s@]+$",na=False)]
    return df.drop_duplicates(subset=["email"],keep="first")[["name","email","company","source","consent_basis","notes"]]
