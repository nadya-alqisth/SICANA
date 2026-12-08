import calendar
from datetime import date

from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.utils import timezone

BULAN = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli",
         "Agustus", "September", "Oktober", "November", "Desember"]
HARI = ["Sen", "Sel", "Rab", "Kam", "Jum", "Sab", "Min"]


@login_required
def kalender(request):
    today = timezone.localdate()
    try:
        y = int(request.GET.get("y", today.year))
        m = int(request.GET.get("m", today.month))
        date(y, m, 1)
    except (TypeError, ValueError):
        y, m = today.year, today.month

    by_day = {}
    for item in request.user.jadwal.filter(tanggal__year=y, tanggal__month=m):
        by_day.setdefault(item.tanggal.day, []).append(item)

    weeks = []
    for week in calendar.Calendar(firstweekday=0).monthdayscalendar(y, m):
        weeks.append([
            {"day": d, "items": by_day.get(d, []), "today": bool(d) and date(y, m, d) == today}
            for d in week
        ])

    prev_y, prev_m = (y - 1, 12) if m == 1 else (y, m - 1)
    next_y, next_m = (y + 1, 1) if m == 12 else (y, m + 1)

    return render(request, "kalender.html", {
        "judul_bulan": f"{BULAN[m - 1]} {y}",
        "hari": HARI,
        "weeks": weeks,
        "prev": {"y": prev_y, "m": prev_m},
        "next": {"y": next_y, "m": next_m},
        "now": {"y": today.year, "m": today.month},
        "jumlah": sum(len(v) for v in by_day.values()),
    })
