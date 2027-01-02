import ast, os, subprocess, sys
from pathlib import Path
tree = ast.parse(Path(sys.argv[1]).read_text())
node = next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == 'cisto')
env = {}
exec(compile(ast.fix_missing_locations(ast.Module(body=[node], type_ignores=[])), sys.argv[1], 'exec'), env)
inputs = ['', 'abc', 'a|b', 'a\nb', 'čvor|drugi\nred', '||\n\n']
actual = subprocess.check_output([os.environ['PORT_BIN']], text=True).splitlines()
assert actual == [env['cisto'](s) for s in inputs], actual
print('agent-ops: 6 usporedbi prošlo')
