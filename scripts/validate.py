"""Penjaminan kualitas: kelengkapan, validitas, konsistensi, keunikan, kemutakhiran, lonjakan."""
import csv, datetime as dt, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]
rows = list(csv.DictReader(open(ROOT / "docs/data/sipsn_berau.csv", encoding="utf-8")))
last = rows[-1]
hasil = []
def cek(dimensi, aturan, lolos, ket="", kritis=True):
    hasil.append((dimensi, aturan, "LOLOS" if lolos else ("GAGAL" if kritis else "PERINGATAN"), ket))

wajib = ["jenis_tpa", "timbulan_ton_hari", "persen_terkelola", "persen_belum_terkelola", "bsu_aktif"]
kosong = [k for k in wajib if last[k] == ""]
cek("Kelengkapan", "Kolom wajib terisi", not kosong, ", ".join(kosong))
if not kosong:
    a, b, t = float(last["persen_terkelola"]), float(last["persen_belum_terkelola"]), float(last["timbulan_ton_hari"])
    cek("Validitas", "Persentase 0-100 dan timbulan > 0", 0 <= a <= 100 and 0 <= b <= 100 and t > 0)
    cek("Konsistensi", "Terkelola + belum terkelola = 100 (toleransi 0,1)", abs(a + b - 100) <= 0.1, f"{a+b:.2f}")
    if len(rows) > 1 and rows[-2]["persen_terkelola"]:
        d = a - float(rows[-2]["persen_terkelola"])
        cek("Kewajaran", "Perubahan persen terkelola <= 10 poin", abs(d) <= 10, f"{d:+.2f} poin", kritis=False)
kunci = [(r["tanggal_ambil"], r["kabupaten"]) for r in rows]
cek("Keunikan", "Tidak ada snapshot ganda", len(kunci) == len(set(kunci)))
umur = (dt.date.today() - dt.date.fromisoformat(last["tanggal_ambil"])).days
cek("Kemutakhiran", "Data diambil <= 8 hari lalu", umur <= 8, f"{umur} hari", kritis=False)

out = [f"# Laporan QA otomatis - {dt.date.today()}", "", "| Dimensi | Aturan | Hasil | Keterangan |", "|---|---|---|---|"]
out += ["| " + " | ".join(h) + " |" for h in hasil]
(ROOT / "reports/qa_terbaru.md").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
sys.exit(1 if any(h[2] == "GAGAL" for h in hasil) else 0)
