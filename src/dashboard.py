import os
import pandas as pd
import streamlit as st
import plotly.express as px
from sqlalchemy import create_engine

st.set_page_config(page_title="FakeStore – dbt & Postgres", layout="wide")

# 1) Connexion Postgres
PG_URI = os.getenv("PG_URI", "postgresql+psycopg2://airflow:airflow@postgres:5432/fakestore")
engine = create_engine(PG_URI)

# 2) Helper schéma
SCHEMA = os.getenv("DBT_SCHEMA", "_mart")
TABLE  = os.getenv("DBT_TABLE",  "fact_orders")

def fq(schema: str, table: str) -> str:
    # gère les schémas “classiques” et ceux à guillemets
    if schema.startswith('"') or schema.startswith("'"):
        return f'{schema}."{table}"'           # ex: "\"_mart\".\"fact_orders\""
    return f'"{schema}"."{table}"'             # ex: "marts"."fact_orders"

FACT = fq(SCHEMA, TABLE)


@st.cache_data(ttl=300)
def read_fact_orders(limit: int = None) -> pd.DataFrame:
    sql = f"SELECT * FROM {FACT}" + (f" LIMIT {limit}" if limit else "")
    return pd.read_sql(sql, engine)

df = read_fact_orders()

st.title("📊 Dashboard FakeStore")
st.caption(f"Source : {FACT}")

st.subheader("Aperçu du Dataset")
st.dataframe(df.head(50), use_container_width=True)

# ------ Filtres ------
cols = st.columns(3)

with cols[0]:
    sel_cat = st.multiselect("Catégorie", sorted(df["category"].dropna().unique())) if "category" in df.columns else []
with cols[1]:
    sel_city = st.multiselect("Ville", sorted(df["city"].dropna().unique())) if "city" in df.columns else []
with cols[2]:
    if "order_date" in df.columns:
        dmin, dmax = pd.to_datetime(df["order_date"]).min(), pd.to_datetime(df["order_date"]).max()
        date_range = st.date_input("Période", value=(dmin.date(), dmax.date()))
    else:
        date_range = None

df_f = df.copy()
if sel_cat and "category" in df_f.columns:
    df_f = df_f[df_f["category"].isin(sel_cat)]
if sel_city and "city" in df_f.columns:
    df_f = df_f[df_f["city"].isin(sel_city)]
if date_range and "order_date" in df_f.columns:
    d0, d1 = pd.to_datetime(date_range[0]), pd.to_datetime(date_range[1])
    df_f = df_f[(pd.to_datetime(df_f["order_date"]) >= d0) & (pd.to_datetime(df_f["order_date"]) <= d1)]

# ------ KPIs ------
def eur(x):
    try: return f"{float(x):,.2f} €".replace(",", " ").replace(".", ",")
    except: return "—"

total_rev  = df_f["total_spent"].sum() if "total_spent" in df_f.columns else 0.0
orders     = df_f["cart_id"].nunique() if "cart_id" in df_f.columns else len(df_f)
n_users    = df_f["user_id"].nunique() if "user_id" in df_f.columns else None
avg_basket = (total_rev / orders) if orders else 0.0

k1,k2,k3,k4 = st.columns(4)
k1.metric("💸 Revenu total", eur(total_rev))
k2.metric("🛒 # Commandes", f"{orders:,}")
k3.metric("👤 # Clients", f"{n_users:,}" if n_users is not None else "—")
k4.metric("🧾 Panier moyen", eur(avg_basket))

st.divider()

# ------ Charts ------
if {"order_date","total_spent"}.issubset(df_f.columns):
    ts = df_f.copy()
    ts["order_date"] = pd.to_datetime(ts["order_date"])
    daily = ts.groupby(ts["order_date"].dt.to_period("D"))["total_spent"].sum().reset_index()
    daily["order_date"] = daily["order_date"].dt.to_timestamp()
    st.plotly_chart(px.line(daily, x="order_date", y="total_spent", title="Revenu par jour"), use_container_width=True)

if {"title","quantity"}.issubset(df_f.columns):
    top = df_f.groupby("title")["quantity"].sum().sort_values(ascending=False).head(10).reset_index()
    st.plotly_chart(px.bar(top, x="title", y="quantity", title="Top 10 produits (quantités)"), use_container_width=True)

if {"category","total_spent"}.issubset(df_f.columns):
    cat_rev = df_f.groupby("category")["total_spent"].sum().sort_values(ascending=False).reset_index()
    st.plotly_chart(px.bar(cat_rev, x="category", y="total_spent", title="Revenu par catégorie"), use_container_width=True)

st.subheader("🔎 Détail")
st.dataframe(df_f.head(300), use_container_width=True)
