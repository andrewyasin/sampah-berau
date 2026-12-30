"""Impor arsip Excel KLH terfilter Berau. Parameter folder dan tanggal unduh ISO."""
from pathlib import Path
import sys,openpyxl,csv,datetime,hashlib,json
from collections import Counter
from build import match,geo,D
folder=Path(sys.argv[1])
date=datetime.date.fromisoformat(sys.argv[2])
routes={'BSU':'bank-sampah','BSI':'bank-sampah','KOMPOSTING':'komposting','RK':'komposting','TPA':'tpa-tpst','TPS3R':'tps3r-pdu-itf','SEKTOR-INFORMAL':'sektor-informal'}
rows=[];private=[];flog=[];points=[];seen=set()
for f in sorted(folder.glob('Data_Fasilitas_*_KLHK_????.xlsx')):
 cat=f.stem.split('_')[2]
 if cat not in routes: continue
 url='https://sampahnasional.kemenlh.go.id/portal-indikatif/fasilitas/'+routes[cat]
 it=iter(openpyxl.load_workbook(f,read_only=True,data_only=True).active.values)
 head=next(it);items=[dict(zip(head,r)) for r in it if any(r)]
 assert all(r['nama_propinsi']=='Kalimantan Timur' and r['nama_dati2']=='Kab. Berau' and str(r['tahun'])==f.stem[-4:] for r in items),f
 flog.append([f.name,len(items),hashlib.sha256(f.read_bytes()).hexdigest(),url,date])
 if cat=='SEKTOR-INFORMAL':
  private.append([f.stem[-4:],len(items),url,date]);continue
 for r in items:
  x,y=r['lng'],r['lat']
  area=[a['properties']['kecamatan'] for a in geo['features'] if match(x,y,a['geometry'])] if x and y else []
  ok=len(area)==1
  tag=(r['tahun'],cat,r['nama'],x,y)
  assert tag not in seen,tag
  seen.add(tag)
  if not ok:print('Tinjau',tag)
  rec=dict(tahun=r['tahun'],kategori=cat,nama=r['nama'],status=r['status'],masuk=r['sampah_diterima_tahun'],terkelola=r['jml_kelola_tahun'],satuan='kg/tahun' if cat=='BSU' else 'ton/tahun',kecamatan_spasial=area[0] if ok else 'perlu verifikasi',lat=y if ok else '',lng=x if ok else '',sumber=url,tanggal_ambil=str(date))
  rows.append(rec)
  if ok:points.append(dict(type='Feature',properties=rec,geometry=dict(type='Point',coordinates=[x,y])))
assert rows and private
print(len(rows),len(points),Counter(r['tahun'] for r in rows))
for path,header,vals in [('data/fasilitas.csv',list(rows[0]),[list(r.values()) for r in rows]),('data/informal.csv','tahun jumlah sumber tanggal_ambil'.split(),private),('../reports/ekspor.csv','berkas baris sha256 sumber tanggal_ambil'.split(),flog)]:
 with (D/path).open('w',encoding='utf8',newline='') as f:
  w=csv.writer(f);w.writerow(header);w.writerows(vals)
(D/'geo/fasilitas.geojson').write_text(json.dumps(dict(type='FeatureCollection',features=points),ensure_ascii=False),encoding='utf8')
