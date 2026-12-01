"""Invented reports for the SoVi demo company (nothing real). Writes three mornings of "email" into
sample_inbox/<date>/ (our stand-in for Outlook). Fixed seed: the same numbers every run.
  2026-11-18  all three reports arrive
  2026-11-19  new retail and deliveries; the stock report is re-sent unchanged
  2026-11-20  only a new stock report arrives (the other two are late: the case the morning check must catch)
  .venv/bin/python make_inputs.py"""
import datetime as dt, random, shutil, sys
from pathlib import Path
from openpyxl import Workbook

HERE = Path(__file__).parent
DAY = dt.date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else dt.date(2026, 11, 18)   # the report's "today"
YEST = DAY - dt.timedelta(days=1)
random.seed(1118)

AREAS = {"Area 1": 4, "Area 2": 3, "Area 3": 3, "Area 4": 2}          # stores per area
MODELS = ["V1", "V2", "V3", "V4", "V5"]
STORES, n = [], 1
for area, k in AREAS.items():
    for _ in range(k):
        STORES.append((f"Store {n:02d}", area)); n += 1
PACE = {"Area 1": 1.06, "Area 2": 0.84, "Area 3": 1.03, "Area 4": 0.78}  # who is ahead / behind this month
TARGET = {s: random.choice([10, 12, 14, 15]) for s, _ in STORES}       # monthly target per store

BOX = HERE / "sample_inbox"
def save(name, header, rows, day=None):
    wb = Workbook(); ws = wb.active; ws.title = "Data"; ws.append(header)
    for r in rows: ws.append(r)
    d = BOX / (day or DAY).isoformat(); d.mkdir(parents=True, exist_ok=True); wb.save(d / name)

# 1. Final deliveries, month to date: one row per unit delivered (day 1 .. yesterday)
deliveries = []
for store, area in STORES:
    expect = TARGET[store] * PACE[area] * (YEST.day / 30)
    units = max(0, round(random.gauss(expect, 0.8)))
    for _ in range(units):
        d = dt.date(DAY.year, DAY.month, random.randint(1, YEST.day))
        deliveries.append([d.isoformat(), area, store, random.choice(MODELS), 1])
# make sure yesterday has a few
for store, area in random.sample(STORES, 5):
    deliveries.append([YEST.isoformat(), area, store, random.choice(MODELS), 1])
deliveries.sort()
save("Final_deliveries.xlsx", ["Date", "Area", "Store", "Model", "Units"], deliveries)

# 2. Yesterday's retail: the same sales, yesterday only
save("Retail_yesterday.xlsx", ["Date", "Area", "Store", "Model", "Units"], [r for r in deliveries if r[0] == YEST.isoformat()])

# 3. Stock and orders: per store and model
stock = []
for store, area in STORES:
    for m in MODELS:
        s = random.randint(0, 4)
        aged = random.randint(0, s) if s and random.random() < 0.45 else 0
        stock.append([area, store, m, s, aged, random.randint(0, 3)])
save("Stock_and_orders.xlsx", ["Area", "Store", "Model", "In stock", "Older than 90 days", "On order"], stock)

# targets live in a small config file, the way a manager would keep them
wb = Workbook(); ws = wb.active; ws.title = "Targets"; ws.append(["Store", "Area", "Monthly target"])
for store, area in STORES: ws.append([store, area, TARGET[store]])
wb.save(HERE / "targets.xlsx")

# ---- the next two mornings ----
rng = random.Random(1119); D2, D3 = DAY + dt.timedelta(days=1), DAY + dt.timedelta(days=2)
new = [[DAY.isoformat(), area, store, rng.choice(MODELS), 1] for store, area in rng.sample(STORES, 6)]
HEAD = ["Date", "Area", "Store", "Model", "Units"]
save("Final_deliveries.xlsx", HEAD, sorted(deliveries + new), D2)
save("Retail_yesterday.xlsx", HEAD, new, D2)
shutil.copy(BOX / DAY.isoformat() / "Stock_and_orders.xlsx", BOX / D2.isoformat() / "Stock_and_orders.xlsx")   # re-sent, unchanged
stock3 = [[a, st, m, max(0, s - rng.randint(0, 1)), aged, o] for a, st, m, s, aged, o in stock]
save("Stock_and_orders.xlsx", ["Area", "Store", "Model", "In stock", "Older than 90 days", "On order"], stock3, D3)
print("three mornings written to sample_inbox/ ·", len(deliveries), "deliveries month to date on", DAY)
