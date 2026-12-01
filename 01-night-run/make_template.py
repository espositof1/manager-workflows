"""Writes template/Daily_report_template.xlsx: a daily report layout for anyone who follows a list of accounts
against a monthly target (area, regional or district manager, key account manager). Invented names and numbers.
One row per account, six blocks. The blue cells are typed by hand and are never overwritten by a rebuild.
  .venv/bin/python make_template.py"""
import random
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter as L

random.seed(7)
ACCOUNTS = ["North Harbour", "Lakeside", "Old Mill", "Riverbend", "Stonegate", "Westfield", "Pine Hill", "Eastport"]
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
NOW = 10                                    # the month the sample is in: November (0 = Jan); quarter = Oct-Dec
head1 = ["Account", "Performance", "", "", "", "Pipeline", "", "My input (typed by hand)", "", "", "", "Targets", "", "", "", "", "This year"] + [""] * 12 + ["Last year"] + [""] * 11
head2 = ["", "Month to date", "Same month last year", "Same month 2 years ago", "Same month 3 years ago", "Orders with a customer name", "Orders open",
         "Forecast 1", "Forecast 2", "Forecast 3", "Note", "Month target (assigned)", "Oct target", "Nov target", "Dec target", "Missing to quarter target"] + MONTHS + ["Year to date"] + MONTHS
wb = Workbook(); ws = wb.active; ws.title = "Forecast"
ws.append(["DAILY REPORT · SoVi (invented data)"]); ws.append(["Analysis date: 2026-11-18"]); ws.append([None]); ws.append(head1); ws.append(head2)
first = 6
for i, a in enumerate(ACCOUNTS):
    r = first + i; base = random.randint(3, 9)
    this = [max(0, base + random.randint(-3, 4)) for _ in range(NOW)]; last = [max(0, base + random.randint(-3, 3)) for _ in range(12)]
    mtd = random.randint(0, base); tq = [base + random.randint(-1, 2) for _ in range(3)]
    ws.append([a, mtd, last[NOW], max(0, last[NOW] + random.randint(-2, 2)), max(0, last[NOW] + random.randint(-2, 2)), random.randint(0, 4), random.randint(2, 12),
               mtd + random.randint(1, 4), None, None, None, tq[1], *tq,
               f"=SUM(M{r}:O{r})-SUM({L(17 + 9)}{r}:{L(17 + 11)}{r})",          # quarter target minus what the quarter has sold
               *this, f"=B{r}", None, f"=SUM(Q{r}:AB{r})", *last])               # the current month points at "Month to date"
end = first + len(ACCOUNTS) - 1; tot = end + 1
ws.append(["Total"] + [f"=SUM({L(c)}{first}:{L(c)}{end})" if c != 11 else None for c in range(2, 42)])
ws.append([None]); ws.append(["Blue cells = typed by hand. A rebuild carries them over from the report before and saves a copy of that report first."])
blue, grey, bold = PatternFill("solid", fgColor="DCE6FF"), PatternFill("solid", fgColor="EFECE6"), Font(bold=True)
for row in (4, 5):
    for c in ws[row]: c.font = bold; c.fill = grey; c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
for r in range(first, tot):
    for col in "HIJK": ws[f"{col}{r}"].fill = blue
for c in ws[tot]: c.font = bold
ws["A1"].font = Font(bold=True, size=14); ws.column_dimensions["A"].width = 20; ws.column_dimensions["K"].width = 26; ws.row_dimensions[5].height = 48
for c in range(2, 42):
    if c != 11: ws.column_dimensions[L(c)].width = 11
ws.freeze_panes = "B6"
out = Path(__file__).parent / "template"; out.mkdir(exist_ok=True); wb.save(out / "Daily_report_template.xlsx"); print("written:", out / "Daily_report_template.xlsx")
