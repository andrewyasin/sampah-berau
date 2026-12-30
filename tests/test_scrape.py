"""Uji parser dengan HTML tiruan (bukan halaman asli)."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
from scrape_sipsn import parse
H = ["No","Provinsi","Kota/Kabupaten","Jenis TPA","BSU Aktif","BSU Tidak Aktif","Sampah Terkelola BSU","BSI Aktif","BSI Tidak Aktif","Sampah Terkelola BSI","Status RIPS","Verifikasi Lapangan","Timbulan","% S. Terkelola","% S. Belum Terkelola"]
V = ["245","Kalimantan Timur","Kabupaten Berau","Open Dumping","12","10","1,46","1","0","0,04","Draft","Sudah","150 tpd","10,86","89,14"]
html = "<table><thead><tr>" + "".join(f"<th>{h}</th>" for h in H) + "</tr></thead><tbody><tr>" + "".join(f"<td>{v}</td>" for v in V) + "</tr></tbody></table>"
r = parse(html)[0]
assert (r["persen_terkelola"], r["timbulan_ton_hari"], r["sampah_terkelola_bsu"], r["bsu_aktif"]) == (10.86, 150, 1.46, 12), r
print("parser OK")
