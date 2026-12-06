import pathlib,json,ast,io,contextlib,hashlib,sys
import nbformat
from IPython.core.inputtransformer2 import TransformerManager
from pyflakes.api import check
from pyflakes.reporter import Reporter
ROOT=pathlib.Path(__file__).resolve().parents[1];REPO=ROOT;rows=[]
manifest=json.loads((ROOT/'results/reconstruction-manifest.json').read_text())
expected_paths={r['notebook']:r for r in manifest}
for p in REPO.rglob('*.ipynb'):
 n=nbformat.read(p,as_version=4);nbformat.validate(n)
 relative=p.relative_to(REPO).as_posix()
 assert relative in expected_paths, 'Notebook absent from provenance manifest'
 assert hashlib.sha256(p.read_bytes()).hexdigest()==expected_paths[relative]['notebookSha256'], 'Provenance hash mismatch'
 assert not any(c.get('outputs') or c.get('attachments') or c.get('execution_count') is not None for c in n.cells), 'Notebook contains execution artifacts'
 for filename in ['README.md','requirements.in','requirements.txt']:
  assert (p.parent.parent/filename).is_file(), 'Missing reproduction documentation: '+filename
 codes=[TransformerManager().transform_cell(c.source) for c in n.cells if c.cell_type=='code']
 errors=[];workers=[]
 for i,s in enumerate(codes):
  try:
   ast.parse(s,feature_version=(3,11))
   compile(s,str(p)+f':cell{i}','exec',flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)
  except SyntaxError as e:errors.append({'cell':i,'error':str(e)})
  try:
   tree=ast.parse(s)
   for node in ast.walk(tree):
    if isinstance(node,ast.Assign) and isinstance(node.value,ast.Constant) and isinstance(node.value.value,str) and len(node.value.value)>400 and ('import torch' in node.value.value or 'from transformers' in node.value.value):
     try:
      ast.parse(node.value.value,feature_version=(3,11))
      compile(node.value.value,'embedded_worker','exec');workers.append('valid')
     except SyntaxError as e:errors.append({'cell':i,'worker':str(e)})
  except SyntaxError:pass
 stream=io.StringIO();check('get_ipython = None\ndisplay = print\n'+'\n'.join(codes),str(p),Reporter(stream,stream))
 warnings=stream.getvalue().splitlines();undefined=[s for s in warnings if ('undefined name' in s or 'referenced before assignment' in s)]
 rows.append({'notebook':str(p.relative_to(REPO)),'cells':len(n.cells),'syntaxErrors':errors,'undefined':undefined,'embeddedWorkers':len(workers),'outputs':sum(len(c.get('outputs',[])) for c in n.cells),'codeCells':len(codes)})
 print(p.parent.parent.name,'syntax',len(errors),'undefined',len(undefined),'workers',len(workers))
 for e in errors:print(e)
 for e in undefined[:15]:print(e)
(ROOT/'portfolio_outputs/qa').mkdir(parents=True,exist_ok=True)
(ROOT/'portfolio_outputs/qa/static-check.json').write_text(json.dumps(rows,indent=2),encoding='utf8')
expected=len(manifest)
assert len(rows)==expected and len({p.parent.parent for p in REPO.rglob('*.ipynb')})==expected
assert not any(r['syntaxErrors'] for r in rows)
assert not any(r['undefined'] for r in rows)
print('Provenance hashes, cleared outputs and reproduction files verified; runtime:',sys.version.split()[0])
