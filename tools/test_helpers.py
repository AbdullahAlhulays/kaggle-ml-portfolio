import pathlib,ast,json,os,contextlib,io,sys
import numpy as np,pandas as pd
from scipy.sparse import csr_matrix
ROOT=pathlib.Path(__file__).resolve().parents[1];REPO=ROOT
RESULTS=[]
def definitions(slug,names,env):
 n=json.loads((REPO/'competitions'/slug/'notebooks/solution.ipynb').read_text(encoding='utf8'))
 for c in n['cells']:
  if c['cell_type']!='code' or '%pip' in c['source']:continue
  tree=ast.parse(c['source'])
  for node in tree.body:
   if isinstance(node,(ast.FunctionDef,ast.AsyncFunctionDef)) and node.name in names:
    exec(compile(ast.fix_missing_locations(ast.Module(body=[node],type_ignores=[])),'helper','exec'),env)
 return env
def check(name,condition):
 assert condition,name
 RESULTS.append({'check':name,'passed':True})
e=definitions('sartorius-cell-instance-segmentation',{'decode_rle','encode_rle','instance_precision'},{'np':np,'pd':pd,'csr_matrix':csr_matrix})
rng=np.random.default_rng(42)
for shape in [(3,7),(9,5),(1,4)]:
 for _ in range(5):
  mask=(rng.random(shape)>.8).astype(np.uint8);check('column_major_rle_roundtrip',np.array_equal(mask,e['decode_rle'](e['encode_rle'](mask),shape)))
mask=np.zeros((7,9),bool);mask[1:4,2:6]=True
check('instance_metric_perfect',e['instance_precision']([mask],[mask])==1)
check('instance_metric_no_prediction',e['instance_precision']([mask],[])==0)
check('instance_metric_both_empty',e['instance_precision']([],[])==1)
e=definitions('mda-ethical-ai-kaust-academy',{'priors','vector'},{'np':np,'pd':pd,'KINDS':('forecast','hidden','hidden-future','missing')})
frame=pd.DataFrame([{'recording':'r','unit':unit,'minute_of_day':t,'people':t+offset} for unit,offset in [('cam_A',1),('cam_B',5)] for t in range(30)])
prior={'cam_A':10.,'cam_B':12.}
q={'recording':'r','unit':'cam_A','minute_of_day':20,'kind':'forecast','now_minute_of_day':15}
x,_=e['vector'](q,frame,prior);other=frame.copy();other.loc[other.minute_of_day>15,'people']=90000
y,_=e['vector'](q,other,prior)
def equal(a,b):return all((np.isnan(a[k]) and np.isnan(b[k])) or a[k]==b[k] for k in a)
check('forecast_future_perturbation_invariant',equal(x,y))
q.update(kind='hidden',now_minute_of_day=float('nan'));x,_=e['vector'](q,frame,prior)
other=frame.copy();other.loc[other.unit.eq('cam_A'),'people']=90000;y,_=e['vector'](q,other,prior)
check('hidden_camera_labels_unavailable',equal(x,y))
q.update(kind='missing',now_minute_of_day=float('nan'));x,_=e['vector'](q,frame,prior)
other=frame.copy();other.loc[other.unit.eq('cam_A')&other.minute_of_day.between(15,25),'people']=90000;y,_=e['vector'](q,other,prior)
check('missing_window_labels_unavailable',equal(x,y))
q.update(kind='hidden-future',now_minute_of_day=15)
x,_=e['vector'](q,frame,prior)
other=frame.copy();other.loc[(other.minute_of_day>15)|other.unit.eq('cam_A'),'people']=90000
y,_=e['vector'](q,other,prior)
check('hidden_future_masks_target_and_future_donors',equal(x,y))

from types import SimpleNamespace
class ArrayStub:
 def __init__(self,values):self.values=np.asarray(values)
 def cpu(self):return self
 def numpy(self):return self.values
def detection_result(boxes,classes,scores,shape=(100,200)):
 return SimpleNamespace(orig_shape=shape,boxes=SimpleNamespace(xyxy=ArrayStub(boxes),cls=ArrayStub(classes),conf=ArrayStub(scores)))
geometry=definitions('dal-shemagh-detection-challenge',{'geometry'},{'np':np})['geometry']
empty=geometry(detection_result(np.zeros((0,4)),[],[]))
check('shemagh_missing_detections_have_fixed_finite_shape',empty.shape==(12,) and np.isfinite(empty).all() and not empty.any())
g=geometry(detection_result([[20,20,60,60],[10,10,70,40]],[0,1],[.9,.8]))
check('shemagh_geometry_normalization_and_overlap',np.allclose(g[[1,2,3,4,10,11]],[.2,.4,.2,.4,.5,-.1]))
g2=geometry(detection_result([[0,0,10,10],[20,20,60,60],[10,10,70,40]],[0,0,1],[.1,.9,.8]))
check('shemagh_geometry_selects_highest_confidence_per_class',np.array_equal(g,g2))
old=os.getcwd();sandbox=ROOT/'portfolio_outputs/offline-checks';sandbox.mkdir(parents=True,exist_ok=True);os.chdir(sandbox)
try:
 for slug in ['5-day-ai-agents-intensive-vibecoding-course-with-google','vibecoding-agents-capstone-project']:
  notebook=json.loads((REPO/'competitions'/slug/'notebooks/solution.ipynb').read_text(encoding='utf8'));env={}
  with contextlib.redirect_stdout(io.StringIO()):
   for c in notebook['cells']:
    if c['cell_type']!='code' or '%pip' in c['source']:continue
    compiled=compile(c['source'],slug,'exec',flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)
    result=eval(compiled,env)
    if result is not None:
     import asyncio;asyncio.run(result)
  check(slug+'_offline_workflow_and_adversarial_tests',True)
finally:os.chdir(old)
(ROOT/'portfolio_outputs/qa').mkdir(parents=True,exist_ok=True)
(ROOT/'portfolio_outputs/qa/helper-tests.json').write_text(json.dumps(RESULTS,indent=2),encoding='utf8')
print('Offline checks passed:',len(RESULTS))
