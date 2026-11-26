from pathlib import Path
import os,sys,json,subprocess,datetime,tempfile,base64,time,statistics,threading,urllib.request,shutil,math
from concurrent.futures import ThreadPoolExecutor
from socketserver import ThreadingMixIn
from wsgiref.simple_server import WSGIServer,WSGIRequestHandler,make_server
ROOT=Path(__file__).parents[2]
REPO=ROOT/'qa_work/fix_and_go_review_20261117/qa_work/qa_cierre_7'
OUT=ROOT/'outputs/QA_FIX_AND_GO_REVISION_20261125'
if not OUT.exists():shutil.copytree(ROOT/'outputs/QA_FIX_AND_GO_DOSSIER_COMPLETO_20261125',OUT)
EV=OUT/'11_EVIDENCIAS'
commit=subprocess.check_output(['git','rev-parse','--short','HEAD'],cwd=REPO,text=True).strip()
def run(args,name,cwd=REPO):
 start=datetime.datetime.now().astimezone().isoformat()
 r=subprocess.run(args,cwd=cwd,capture_output=True,text=True,encoding='utf-8',errors='replace')
 (EV/name).write_text(f'COMANDO: {subprocess.list2cmdline(args)}\nFECHA: {start}\nCOMMIT: {commit}\nCODIGO_SALIDA: {r.returncode}\nSTDOUT:\n{r.stdout}\nSTDERR:\n{r.stderr}',encoding='utf-8')
 print(name,r.returncode)
 return r
if len(sys.argv)==1:
 run(['git','log','--all','--format=%H|%aI|%s'],'git_historial_20261125.log')
 run(['git','status','--short'],'git_estado_20261125.log')
 run([sys.executable,str(Path(__file__).resolve()),'pdf'],'QA-005_validacion_archivos.log')
 run([sys.executable,str(Path(__file__).resolve()),'perf'],'RNF-07_busqueda_100_20261125.log')
 sys.exit(0)
with tempfile.TemporaryDirectory(prefix='fixgo_qa_isolated_') as tmp:
 os.environ.update(DJANGO_SETTINGS_MODULE='config.settings',DJANGO_SECRET_KEY='isolated-qa-only-not-production-20261125',DJANGO_DEBUG='false',DJANGO_ALLOWED_HOSTS='127.0.0.1,localhost,testserver',SQLITE_PATH=str(Path(tmp)/'isolated.sqlite3'),MEDIA_ROOT=str(Path(tmp)/'media'))
 sys.path.insert(0,str(REPO/'backend'))
 import django;django.setup()
 if sys.argv[1]=='pdf':
  from accounts.verification import VerificationInput
  from rest_framework.exceptions import ValidationError
  payload=b'%PDF-1.4'+b'A'*120+b'%%EOF'
  try:
   result=VerificationInput().validate_cv_base64(base64.b64encode(payload).decode())
   print('ESPERADO: rechazar contenido sin estructura PDF. OBTENIDO: aceptado; bytes=',len(result),'DEF-002 REPRODUCIDO')
   sys.exit(1)
  except ValidationError as exc:
   print('RECHAZADO',str(exc));sys.exit(0)
 from django.core.management import call_command
 call_command('migrate',verbosity=0,interactive=False)
 from accounts.models import User,ProviderProfile
 from rest_framework.authtoken.models import Token
 from django.db import connections
 from django.core.wsgi import get_wsgi_application
 client=User.objects.create_user(username='qa_client',email='client@example.test',password=None)
 token=Token.objects.create(user=client).key
 for i in range(100):
  u=User.objects.create_user(username=f'qa_provider_{i}',email=f'provider{i}@example.test',role='PROVIDER',password=None)
  ProviderProfile.objects.create(user=u,display_name=f'elect QA {i:03}',description='Electricidad ficticia QA',is_active=True,is_verified=True,verification_status='APPROVED',latitude=-33.4489,longitude=-70.6693,map_visible=True)
 count=ProviderProfile.objects.filter(is_active=True,verification_status='APPROVED',user__is_active=True).count()
 assert count==100
 connections.close_all()
 class Server(ThreadingMixIn,WSGIServer):daemon_threads=True
 class Quiet(WSGIRequestHandler):
  def log_message(self,*args):pass
 server=make_server('127.0.0.1',0,get_wsgi_application(),server_class=Server,handler_class=Quiet)
 thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
 url=f'http://127.0.0.1:{server.server_port}/api/v1/providers/?search=elect&latitude=-33.4489&longitude=-70.6693&radius_km=10'
 def one(_):
  start=time.perf_counter()
  try:
   opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
   with opener.open(urllib.request.Request(url,headers={'Authorization':'Token '+token}),timeout=30) as response:
    body=json.loads(response.read());status=response.status
    return {'ms':(time.perf_counter()-start)*1000,'status':status,'nonempty':bool(body.get('results',body))}
  except Exception as exc:return {'ms':(time.perf_counter()-start)*1000,'status':0,'error':type(exc).__name__,'detail':str(exc)}
 with ThreadPoolExecutor(max_workers=5) as pool:warm=list(pool.map(one,range(10)))
 start=time.perf_counter()
 with ThreadPoolExecutor(max_workers=5) as pool:results=list(pool.map(one,range(500)))
 elapsed=time.perf_counter()-start;server.shutdown();server.server_close()
 values=sorted(x['ms'] for x in results);p95=values[math.ceil(.95*len(values))-1]
 errors=sum(x['status']!=200 for x in results)
 result={'date':datetime.datetime.now().astimezone().isoformat(),'commit_backend':commit,'endpoint':'GET /api/v1/providers/ con search y coordenadas','environment':'Windows local, Python venv, Django WSGI con threads, SQLite temporal aislada, loopback; no Docker','providers_active_approved':count,'warmup_requests':10,'measured_requests':500,'concurrency':5,'http_200':500-errors,'errors':errors,'p50_ms':statistics.median(values),'p95_ms':p95,'p99_ms':values[math.ceil(.99*len(values))-1],'max_ms':max(values),'elapsed_s':elapsed,'criterion_reference':'p95 < 1000 ms con 5 usuarios y 100 prestadores','status':'Aprobado' if errors==0 and p95<1000 else 'Fallido','percentile_method':'nearest rank','warmup_errors':sum(x['status']!=200 for x in warm)}
 (OUT/'03_INFORME/Rendimiento_Busqueda_20261125.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
 (EV/'RNF-07_muestras_20261125.json').write_text(json.dumps(results),encoding='utf-8')
 print(json.dumps(result,ensure_ascii=False));connections.close_all()
 sys.exit(0 if result['status']=='Aprobado' else 1)
