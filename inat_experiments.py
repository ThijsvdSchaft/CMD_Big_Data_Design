# %% E1 — Kleine iNaturalist-dataset ophalen (±200 regels)
import requests, pandas as pd, datetime as dt

def mini_fetch(place_id=6753, days=30, per_page=200):
    """
    Haal een klein setje iNaturalist-observaties op.
    place_id=6753 is Nederland. Pas aan naar wens.
    """
    BASE = "https://api.inaturalist.org/v1/observations"
    params = {
        "place_id": place_id,
        "verifiable": "true",
        "d1": (dt.date.today() - dt.timedelta(days=days)).isoformat(),
        "d2": dt.date.today().isoformat(),
        "per_page": per_page,
        "order_by": "created_at",
        "order": "desc",
    }
    res = requests.get(BASE, params=params, timeout=30).json().get("results", [])
    rows = []
    for o in res:
        rows.append({
            "id": o.get("id"),
            "created_at": o.get("created_at"),
            "quality_grade": o.get("quality_grade"),
            "taxon_name": (o.get("taxon") or {}).get("preferred_common_name") or "Onbekend",
            "lat": (o.get("geojson") or {}).get("coordinates", [None, None])[1] if o.get("geojson") else None,
            "lon": (o.get("geojson") or {}).get("coordinates", [None, None])[0] if o.get("geojson") else None,
        })
    df = pd.DataFrame(rows)
    if "created_at" in df:
        df["created_at"] = pd.to_datetime(df["created_at"], errors="coerce")
    return df

df = mini_fetch(place_id=6753, days=30, per_page=200)  # Nederland, laatste 30 dagen
print("Rijen opgehaald:", len(df))
display(df.head())

# %% E2 — Eén grafiek (Top 10 soortnamen)
import matplotlib.pyplot as plt

top = df["taxon_name"].fillna("Onbekend").value_counts().head(10)
ax = top.plot(kind="bar", title="Top 10 taxa (laatste ~200 observaties)")
ax.set_xlabel("Taxon")
ax.set_ylabel("Aantal")
plt.tight_layout()
plt.show()

# %% E3 — Simpele UX-metrics
import numpy as np
now = pd.Timestamp.utcnow()

pct_rg = (df["quality_grade"] == "research").mean() * 100
df["days_since"] = (now - df["created_at"]).dt.days

median_days_all = float(np.nanmedian(df["days_since"])) if len(df) else float("nan")
median_rg  = float(np.nanmedian(df.loc[df["quality_grade"]=="research","days_since"])) if (df["quality_grade"]=="research").any() else float("nan")
median_non = float(np.nanmedian(df.loc[df["quality_grade"]!="research","days_since"])) if (df["quality_grade"]!="research").any() else float("nan")

print(f"Research Grade: {pct_rg:.1f}%")
print(f"Mediane dagen sinds upload (alle observaties): {median_days_all:.1f}")
print(f"Mediane dagen RG: {median_rg:.1f} | Mediane dagen niet-RG: {median_non:.1f}")
