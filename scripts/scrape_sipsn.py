"""Web scraping tabel publik beranda SIPSN. Menyimpan snapshot Berau dan pembanding Kaltim."""
import csv, datetime as dt, hashlib, io, pathlib, re, sys, time
import pandas as pd, requests

URL = "https://sampahnasional.kemenlh.go.id/"
ROOT = pathlib.Path(__file__).resolve().parents[1]
DATA = ROOT / "docs" / "data"
# kolom_keluaran: kata kunci header (huruf kecil, tanpa spasi/tanda baca)
KOLOM = {
    "jenis_tpa": "jenistpa", "bsu_aktif": "bsuaktif", "bsu_tidak_aktif": "bsutidakaktif",
    "sampah_terkelola_bsu": "sampahterkelolabsu", "bsi_aktif": "bsiaktif",
    "bsi_tidak_aktif": "bsitidakaktif", "sampah_terkelola_bsi": "sampahterkelolabsi",
    "status_rips": "statusrips", "verifikasi_lapangan": "verifikasilapangan",
    "timbulan_ton_hari": "timbulan", "persen_terkelola": "sterkelola",
    "persen_belum_terkelola": "sbelumterkelola",
}
ANGKA = [k for k in KOLOM if k not in ("jenis_tpa", "status_rips", "verifikasi_lapangan")]

def norm(x):
    return re.sub(r"[^a-z]", "", str(x).lower())

def angka(x):
    s = re.sub(r"[^0-9.,-]", "", str(x))
    if not s or s == "-": return ""
    if "," in s: s = s.replace(".", "").replace(",", ".")
    elif s.count(".") > 1: s = s.replace(".", "")
    return float(s)

def cari(cols, key):
    sama = [c for c in cols if norm(c) == key]
    if sama: return sama[0]
    mirip = [c for c in cols if norm(c).startswith(key)]
    if len(mirip) == 1: return mirip[0]
    raise SystemExit(f"Struktur sumber berubah: kolom '{key}' tidak ditemukan/ambigu. Header: {list(cols)}")

def parse(html):
    for t in pd.read_html(io.StringIO(html), thousands=None, decimal="#"):
        t.columns = [c[-1] if isinstance(c, tuple) else c for c in t.columns]
        if any(norm(c) == "kotakabupaten" for c in t.columns):
            break
    else:
        raise SystemExit("Tabel kabupaten/kota tidak ditemukan.")
    wil, prov = cari(t.columns, "kotakabupaten"), cari(t.columns, "provinsi")
    peta = {k: cari(t.columns, v) for k, v in KOLOM.items()}
    hasil = []
    for _, r in t[t[prov].astype(str).str.strip().str.lower() == "kalimantan timur"].iterrows():
        d = {"kabupaten": str(r[wil]).strip()}
        for k, c in peta.items():
            d[k] = angka(r[c]) if k in ANGKA else ("" if pd.isna(r[c]) else str(r[c]).strip())
        hasil.append(d)
    return hasil

def unduh():
    for i in range(3):
        try:
            r = requests.get(URL, timeout=90, headers={"User-Agent": "DiskominfoBerau-SatuData/1.0"})
            r.raise_for_status()
            return r.text
        except requests.RequestException as e:
            err = e; time.sleep(30 * (i + 1))
    raise SystemExit(f"Gagal mengakses sumber: {err}")

def simpan(path, rows):
    """Tambah snapshot; jalankan ulang di tanggal yang sama akan menimpa, bukan menggandakan."""
    lama = list(csv.DictReader(open(path, encoding="utf-8"))) if path.exists() else []
    kunci = {(r["tanggal_ambil"], r["kabupaten"]) for r in rows}
    semua = [r for r in lama if (r["tanggal_ambil"], r["kabupaten"]) not in kunci] + rows
    fields = ["tanggal_ambil", "kabupaten", *KOLOM, "sumber", "metode_ambil"]
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(semua)

def main():
    html = open(sys.argv[1], encoding="utf-8").read() if len(sys.argv) > 1 else unduh()
    import os
    now = dt.datetime.now(dt.timezone(dt.timedelta(hours=8)))
    hari = now.date().isoformat()
    if len(sys.argv)==1 and os.getenv('GITHUB_ENV'):
        with open(os.environ['GITHUB_ENV'],'a',encoding='utf8') as env:
            print('KLH_FETCHED='+now.isoformat(timespec='seconds'),file=env)
    rows = [{"tanggal_ambil": hari, **d, "sumber": URL, "metode_ambil": "web scraping otomatis"} for d in parse(html)]
    berau = [r for r in rows if "berau" in r["kabupaten"].lower()]
    if len(berau) != 1: raise SystemExit(f"Baris Berau ditemukan {len(berau)}, seharusnya 1.")
    simpan(DATA / "sipsn_berau.csv", berau)
    simpan(DATA / "sipsn_kaltim.csv", rows)
    with open(ROOT / "reports" / "log_pengambilan.csv", "a", encoding="utf-8") as f:
        f.write(f"{hari},{URL},{len(rows)},{hashlib.sha256(html.encode()).hexdigest()}\n")
    print(f"OK: {len(rows)} wilayah Kaltim disimpan.")

if __name__ == "__main__":
    main()

