from pathlib import Path
import io, sqlite3
import pandas as pd
import streamlit as st
from core import normalize
BASE=Path(__file__).resolve().parent; DATA=BASE/"data"; DATA.mkdir(exist_ok=True); DB=DATA/"contacts.sqlite3"
def connect():
 c=sqlite3.connect(DB)
 c.execute("""CREATE TABLE IF NOT EXISTS contacts(id INTEGER PRIMARY KEY,name TEXT NOT NULL DEFAULT '',email TEXT NOT NULL UNIQUE COLLATE NOCASE,company TEXT NOT NULL DEFAULT '',source TEXT NOT NULL DEFAULT '',consent_basis TEXT NOT NULL DEFAULT '',notes TEXT NOT NULL DEFAULT '',created_at TEXT DEFAULT CURRENT_TIMESTAMP)""")
 c.commit(); return c
def read_upload(f):
 raw=f.getvalue(); df=pd.read_excel(io.BytesIO(raw)) if f.name.lower().endswith(".xlsx") else pd.read_csv(io.BytesIO(raw))
 return normalize(df)
st.set_page_config(page_title="Data Scrapper | Private Contact Manager",page_icon="◈",layout="wide")
st.markdown("<style>.stApp{background:radial-gradient(900px 500px at 10% 0%,#172b48,transparent),linear-gradient(180deg,#070b16,#0b1224);color:#eaf2ff}[data-testid='stMetric']{background:#ffffff0b;border:1px solid #ffffff22;padding:18px;border-radius:16px}h1{color:#5ce7ff}</style>",unsafe_allow_html=True)
st.title("◈ Data Scrapper"); st.caption("Private contact-data workspace · process only records you are authorized to manage")
conn=connect()
with st.sidebar:
 st.header("Import records"); upload=st.file_uploader("CSV or XLSX",type=["csv","xlsx"])
 st.caption("Required: email. Optional: name, company, source, consent_basis, notes.")
 if upload and st.button("Validate and import",type="primary"):
  try:
   d=read_upload(upload); cur=conn.executemany("INSERT OR IGNORE INTO contacts(name,email,company,source,consent_basis,notes) VALUES(?,?,?,?,?,?)",d.to_records(index=False).tolist()); conn.commit()
   st.success(f"Valid rows: {len(d)}. New rows inserted: {cur.rowcount}.")
  except Exception as e: st.error(str(e))
 st.warning("No web crawler or automated personal-email extraction is included.")
df=pd.read_sql_query("SELECT id,name,email,company,source,consent_basis,notes,created_at FROM contacts ORDER BY id DESC",conn)
a,b,c=st.columns(3); a.metric("Stored contacts",len(df)); b.metric("Unique email domains",df.email.str.split("@").str[-1].nunique() if len(df) else 0); c.metric("Records with source",int((df.source.fillna("").str.len()>0).sum()) if len(df) else 0)
q=st.text_input("Search contacts",placeholder="Name, email, company, source…")
if q and len(df): df=df[df.astype(str).apply(lambda col:col.str.contains(q,case=False,regex=False)).any(axis=1)]
st.subheader("Records"); st.dataframe(df,use_container_width=True,hide_index=True)
if len(df):
 st.download_button("Export CSV",df.to_csv(index=False).encode("utf-8-sig"),"contacts.csv","text/csv")
 st.download_button("Export JSON",df.to_json(orient="records",indent=2).encode(),"contacts.json","application/json")
with st.expander("Local data management"):
 if st.button("Delete all locally stored records"):
  conn.execute("DELETE FROM contacts"); conn.commit(); st.success("Deleted."); st.rerun()
st.caption("SQLite is local and private. Never publish personal contact datasets to GitHub or Netlify."); conn.close()
