from pathlib import Path
import json,csv,datetime,math
D=Path(__file__).resolve().parents[1]/'docs'
def load(n):return list(csv.DictReader((D/'data'/(n+'.csv')).open(encoding='utf-8-sig')))
names='sipsn_berau sipsn_kaltim timbulan-sampah capaian komposisi-sampah sumber-sampah rth nilai-ikps bsu tpa fasilitas informal'.split()
data={n:load(n) for n in names}
geo=json.loads((D/'geo/kecamatan_berau.geojson').read_text())
assert len(set(f['properties']['kode_kec'] for f in geo['features']))==13
def inside(x,y,ring):
 return sum((a[1]>y)!=(b[1]>y) and x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0] for a,b in zip(ring,ring[1:]))%2
def match(x,y,g):
 return any(inside(x,y,p[0]) and not any(inside(x,y,r) for r in p[1:]) for p in ([g['coordinates']] if g['type']=='Polygon' else g['coordinates']))
points=[]
for r in data['bsu']:
 x,y=float(r['lng']),float(r['lat'])
 area=[f['properties']['kecamatan'] for f in geo['features'] if match(x,y,f['geometry'])]
 r['kecamatan_spasial']=area[0] if len(area)==1 else 'perlu verifikasi'
 points.append(dict(type='Feature',geometry=dict(type='Point',coordinates=[x,y]),properties=r))
print([r['kecamatan_spasial'] for r in data['bsu']])
(D/'geo/bsu.geojson').write_text(json.dumps(dict(type='FeatureCollection',features=points)),encoding='utf8')
for name,rows in data.items():
 assert rows and all(r['sumber'].startswith('https://sampahnasional.kemenlh.go.id/') and datetime.date.fromisoformat(r['tanggal_ambil']) for r in rows)
 keys=[(r.get('tahun',r['tanggal_ambil']),r.get('kategori'),r.get('nama',r.get('kabupaten')),r.get('lat'),r.get('lng')) for r in rows]
 assert len(keys)==len(set(keys)),name
for r in data['capaian']:
 assert abs(float(r['terkelola'])-float(r['pengurangan'])-float(r['penanganan']))<.02
 assert abs(float(r['terkelola'])/float(r['timbulan'])*100-float(r['persen_terkelola']))<.02
for r in data['komposisi-sampah']:
 assert abs(sum(float(x) for x in list(r.values())[1:-2])-100)<.1
for r in data['sipsn_berau']:
 assert r['kabupaten'] in ('Kabupaten Berau','Kab. Berau') and 0<=float(r['persen_terkelola'])<=100
 assert all(math.isfinite(float(r[k])) and float(r[k])>=0 for k in ['timbulan_ton_hari','bsu_aktif','persen_belum_terkelola'])
features=json.loads((D/'geo/fasilitas.geojson').read_text(encoding='utf8'))['features']
assert len(features)==sum(bool(r['lat'] and r['lng']) for r in data['fasilitas'])
for ft in features:
 x,y=ft['geometry']['coordinates']
 assert sum(bool(match(x,y,g['geometry'])) for g in geo['features'])==1
data['dlhk']=load('dlhk')
assert len({(r['tahun'],r['indikator']) for r in data['dlhk']})==len(data['dlhk'])
assert all(r['sumber'].startswith('https://data.beraukab.go.id/dataset/') and r['tanggal_ambil'] for r in data['dlhk'])
for n in ('sipsn_berau','sipsn_kaltim','capaian','fasilitas','timbulan-sampah','rth','dlhk','informal'):
 for r in data[n]:
  for k,v in r.items():
   if k.startswith('persen_') or k=='recycling_rate':
    if v: assert 0<=float(v)<=100,(n,k)
   elif k in ('timbulan','pengurangan','penanganan','terkelola','bsu_aktif','bsi_aktif','timbulan_ton_hari','nilai','jumlah','masuk','ton_hari','ton_tahun','rth_km2'):
    if v: assert math.isfinite(float(v)) and float(v)>=0,(n,k)
  if n.startswith('sipsn') and r['persen_terkelola'] and r['persen_belum_terkelola']:
   assert abs(float(r['persen_terkelola'])+float(r['persen_belum_terkelola'])-100)<=.1
last=data['sipsn_berau'][-1]
assert last in data['sipsn_kaltim']
assert len(geo['features'])==13
data['geo']=geo['features']
import os
stamp=os.environ.get('KLH_FETCHED')
if stamp:
 assert datetime.datetime.fromisoformat(stamp).date().isoformat()==last['tanggal_ambil']
 data['waktu']=dict(ambil=stamp,lolos=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec='seconds'))
(D/'data.js').write_text('const data='+json.dumps(data,ensure_ascii=True,separators=(',',':'))+';',encoding='utf8')
print('Validasi lintas tabel selesai')

(D/'data/ringkasan.json').write_text(json.dumps({n:data[n] for n in ['sipsn_berau','sipsn_kaltim','waktu'] if n in data},ensure_ascii=True),encoding='utf8')

