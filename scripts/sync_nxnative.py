#!/usr/bin/env python3
"""Bring upstream nxnative's game profiles into Polar.

Upstream nxnative (seedds/nxnative) keeps a much larger game library in dm/games than Polar does. The profiles hold no game code: each one is the game's
constants (game.tsv), its notes (README.md) and, for some games, the rewriter's patches of particular builds (patches.py). Polar's Android packer makes the
shader tables from your own dump, so a profile with a game.tsv (and patches.py, when the game has one) is what a game needs in order to be packed.

The two projects have diverged, so a profile is not simply copied. Each one is checked against this repository first:

  * game.tsv: parses, its title_id matches its folder, and Polar's game.py can generate the host header from it (game.py header).
    Keys that Polar's code never reads are listed (the game may still run; the setting just has no effect here).
  * patches.py: every module and name it imports exists in Polar's dm/tools, it loads in Polar's environment, and none of the build IDs it claims is
    claimed already. patch_nso.py loads every profile's patches.py on every rewrite, so one broken file or one doubled build ID would stop the packing
    of every game: a profile that fails here never goes into dm/games.
  * 32-bit games (arch arm32) need upstream's ARM32 translator, which Polar does not have.

Where each profile goes:
  ready    dm/games/<id>/           passed every check
  review   dm/games/<id>/           loads cleanly, but uses settings Polar ignores (or --strict: dm/games-pending/<id>/)
  blocked  dm/games-pending/<id>/   would break the rewriter or cannot run on Polar; outside dm/games, so nothing loads it. Fix it, then run again

Each imported folder gets nxnative_import.tsv (upstream commit, status, findings). A run re-imports the profiles it imported before when upstream changed,
and promotes pending ones that now pass. Polar's own profiles are left alone unless --update-shared is given: then upstream's game.tsv and patches.py
replace Polar's, the keys only Polar's game.tsv has are kept, and Polar's shader tables stay (flagged when upstream changed the shader versions).
Upstream's pso_manifest.tsv.gz files are Metal pipeline caches and are not copied.

Usage:
  python3 scripts/sync_nxnative.py                          # clone/update upstream and import
  python3 scripts/sync_nxnative.py --upstream ~/src/nxnative # use a local checkout
  python3 scripts/sync_nxnative.py --dry-run                # only write the report
  python3 scripts/sync_nxnative.py --update-shared          # also refresh profiles both projects have
  python3 scripts/sync_nxnative.py --vendor-tools           # copy dm/tools modules that upstream patches import and Polar lacks entirely
The report goes to docs/nxnative_import.md (and docs/nxnative_import.tsv).
"""
import argparse, ast, datetime, json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
GAMES, TOOLS, PENDING = REPO / 'dm/games', REPO / 'dm/tools', REPO / 'dm/games-pending'
UPSTREAM_URL = 'https://github.com/seedds/nxnative.git'
CACHE = Path(os.environ.get('XDG_CACHE_HOME', Path.home() / '.cache')) / 'polar' / 'nxnative'
MARK = 'nxnative_import.tsv'
NOCACHE = shutil.ignore_patterns('__pycache__', '*.pyc')
SKIP_FILES = {'pso_manifest.tsv.gz'}          # Metal pipeline caches: no use to the Vulkan replay
SHARED_PATCHES = ('sdk_patches.py', 'engine_patches.py')
PATCH_KINDS = ('CUTS', 'OBS', 'FRAME_STEP', 'STUBS', 'CAPABILITIES')   # build-ID keyed tables (patch_nso.py load_patches): a build claimed twice stops it
STDLIB = set(sys.stdlib_module_names)
SOURCE_GLOBS = ('scripts/*.py', 'dm/tools/**/*.py', 'dm/games/*.py', 'dm/host/**/*.[ch]', 'dm/gfx/**/*.[ch]', 'dm/gfx/**/*.m',
                'android/**/*.java', 'android/**/*.kt', 'android/**/*.gradle', 'android/**/*.py', 'android/**/*.cmake', 'android/**/CMakeLists.txt',
                'dm/games/settings.tsv', 'docs/*.tsv', 'Makefile', 'dm/**/Makefile')


# ---------------------------------------------------------------- upstream

def run(cmd, **kw):
    return subprocess.run(cmd, check=True, text=True, capture_output=True, **kw).stdout.strip()


def upstream_checkout(spec, ref):
    """A local nxnative checkout: spec as a folder, or a git URL cloned (or fetched) into the cache"""
    p = Path(spec).expanduser()
    if p.is_dir():
        if not (p / 'dm/games').is_dir(): sys.exit(f'{p} is not an nxnative checkout (no dm/games)')
        return p
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    if (CACHE / '.git').is_dir():
        print(f'updating {CACHE}', flush=True)
        run(['git', '-C', str(CACHE), 'fetch', '--depth', '1', 'origin', ref or 'HEAD'])
        run(['git', '-C', str(CACHE), 'checkout', '-q', '--force', 'FETCH_HEAD'])
    else:
        print(f'cloning {spec} into {CACHE}', flush=True)
        run(['git', 'clone', '-q', '--depth', '1', *(['--branch', ref] if ref else []), spec, str(CACHE)])
    return CACHE


def commit_of(path):
    try: return run(['git', '-C', str(path), 'log', '-1', '--format=%H %cs'])
    except Exception: return 'unknown'


# ---------------------------------------------------------------- game.tsv

def read_tsv(path):
    rows = []
    for line in path.read_text(encoding='utf-8').splitlines():
        if not line.strip() or line.lstrip().startswith('#'): continue
        c = line.split('\t'); rows.append((c[0].strip(), [v.strip() for v in c[1:]]))
    return rows


def tsv_get(rows, key, default=''):
    for k, v in rows:
        if k == key: return ' '.join(v)
    return default


def polar_source_text():
    seen, parts = set(), []
    for pat in SOURCE_GLOBS:
        for f in REPO.glob(pat):
            if f in seen or not f.is_file() or 'games-pending' in f.parts or f.name.startswith(('nxnative_import', 'nxn_compat_')) or f.name == 'sync_nxnative.py': continue
            seen.add(f)
            try: parts.append(f.read_text(encoding='utf-8', errors='ignore'))
            except OSError: pass
    return '\n'.join(parts)


class KnownKeys:
    """game.tsv keys Polar knows: those its own profiles use, and those its code names as a string or a word"""
    def __init__(self):
        self.keys = set()
        for f in GAMES.glob('*/game.tsv'):
            if (f.parent / MARK).is_file(): continue   # not our own imports: they would vouch for themselves
            self.keys.update(k for k, _ in read_tsv(f))
        self.src, self.cache = polar_source_text(), {}

    def __contains__(self, key):
        if key in self.keys: return True
        if key not in self.cache:
            self.cache[key] = bool(re.search(r'''(['"`\s(])%s(['"`\s:=,)])''' % re.escape(key), self.src))
        return self.cache[key]


def merge_game_tsv(upstream_text, polar_path):
    """Upstream's game.tsv, with the rows of keys only Polar's had appended (Android settings of a profile both projects keep)"""
    up_keys = {l.split('\t', 1)[0].strip() for l in upstream_text.splitlines() if l.strip() and not l.lstrip().startswith('#')}
    keep = [l for l in polar_path.read_text(encoding='utf-8').splitlines()
            if l.strip() and not l.lstrip().startswith('#') and l.split('\t', 1)[0].strip() not in up_keys]
    if not keep: return upstream_text
    return upstream_text.rstrip('\n') + '\n\n# ---- Polar (kept from the Android profile by sync_nxnative.py) ----\n' + '\n'.join(keep) + '\n'


# ---------------------------------------------------------------- dm/tools and patches.py

def module_names(path):
    """Top-level names a module defines; None when it does a star import (anything may be there)"""
    try: tree = ast.parse(path.read_text(encoding='utf-8'))
    except SyntaxError: return set()
    out = set()
    for n in tree.body:
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)): out.add(n.name)
        elif isinstance(n, (ast.Assign, ast.AnnAssign, ast.AugAssign)):
            for t in (n.targets if isinstance(n, ast.Assign) else [n.target]):
                for x in ast.walk(t):
                    if isinstance(x, ast.Name): out.add(x.id)
        elif isinstance(n, ast.Import): out.update((a.asname or a.name).split('.')[0] for a in n.names)
        elif isinstance(n, ast.ImportFrom):
            if any(a.name == '*' for a in n.names): return None
            out.update(a.asname or a.name for a in n.names)
        elif isinstance(n, (ast.If, ast.Try, ast.With)):   # names bound under a guard (try: import x except ...)
            for x in ast.walk(n):
                if isinstance(x, (ast.FunctionDef, ast.ClassDef)): out.add(x.name)
                elif isinstance(x, ast.Name) and isinstance(x.ctx, ast.Store): out.add(x.id)
                elif isinstance(x, ast.alias): out.add((x.asname or x.name).split('.')[0])
    return out


def imports_of(path):
    """[(module, [names] or None for a plain import)] at any depth of a file"""
    try: tree = ast.parse(path.read_text(encoding='utf-8'))
    except SyntaxError as e: return None, f'syntax error: {e}'
    out = []
    for n in ast.walk(tree):
        if isinstance(n, ast.Import): out += [(a.name.split('.')[0], None) for a in n.names]
        elif isinstance(n, ast.ImportFrom) and n.module and n.level == 0: out.append((n.module.split('.')[0], [a.name for a in n.names]))
    return out, None


COMPAT = 'nxn_compat_{}'   # dm/tools/nxn_compat_<module>.py: upstream helpers Polar's <module>.py lacks, for imported profiles only


def top_defs(tree):
    """{name: top-level node defining it}"""
    d = {}
    for n in tree.body:
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)): d[n.name] = n
        elif isinstance(n, (ast.Assign, ast.AnnAssign)):
            for t in (n.targets if isinstance(n, ast.Assign) else [n.target]):
                for x in ast.walk(t):
                    if isinstance(x, ast.Name): d.setdefault(x.id, n)
        elif isinstance(n, (ast.Import, ast.ImportFrom)):
            for a in n.names: d.setdefault((a.asname or a.name).split('.')[0], n)
    return d


def node_source(lines, n):
    start = min([n.lineno] + [x.lineno for x in getattr(n, 'decorator_list', [])])
    return '\n'.join(lines[start - 1:n.end_lineno])


class Tools:
    def __init__(self, upstream, vendor, port):
        self.up, self.vendor, self.port, self.vendored, self._names = upstream / 'dm/tools', vendor, port, [], {}
        self.ports = {}   # module -> set of upstream names ported into its compat module
        for f in TOOLS.glob(COMPAT.format('*') + '.py'):   # what earlier runs ported stays (a run with --only must not drop another profile's helpers)
            m = re.search(r'^# ported: (.*)$', f.read_text(encoding='utf-8'), re.M)
            if m: self.ports[f.stem[len(COMPAT.format('')):]] = set(filter(None, m.group(1).split(',')))

    def names(self, mod):
        if mod not in self._names: self._names[mod] = module_names(TOOLS / f'{mod}.py')
        return self._names[mod]

    def closure(self, mod, names):
        """The upstream definitions of mod that names need and Polar's mod lacks, or None when one is not upstream either"""
        src = self.up / f'{mod}.py'
        if not src.is_file(): return None
        ud, pd = top_defs(ast.parse(src.read_text(encoding='utf-8'))), self.names(mod) or set()
        need, todo = set(), list(names)
        while todo:
            n = todo.pop()
            if n in pd or n in need: continue
            if n not in ud: return None
            need.add(n)
            todo += [x.id for x in ast.walk(ud[n]) if isinstance(x, ast.Name) and x.id in ud and x.id not in pd]
        return need

    def write_compat(self, folder):
        """The compat modules for every ported helper, into folder"""
        out = []
        for mod, names in sorted(self.ports.items()):
            if not names: continue
            text = (self.up / f'{mod}.py').read_text(encoding='utf-8'); lines, tree = text.splitlines(), ast.parse(text)
            ud, nodes = top_defs(tree), []
            for n in tree.body:   # upstream order, each node once
                if any(ud.get(x) is n for x in names) and n not in nodes: nodes.append(n)
            body = [f'# Generated by scripts/sync_nxnative.py: definitions of upstream nxnative\'s dm/tools/{mod}.py that Polar\'s {mod}.py does not have,',
                    '# imported by profiles brought in from upstream (their patches.py import them from here). Polar\'s own code never imports this file.',
                    '# A run of the script rewrites it: port a helper into Polar for real by adding it to its module, then run the script again.',
                    f'# ported: {",".join(sorted(names))}',
                    f'import {mod} as _polar',
                    'globals().update({k: v for k, v in vars(_polar).items() if not k.startswith("__")})', '']
            body += [node_source(lines, n) + ('\n' if isinstance(n, (ast.FunctionDef, ast.ClassDef)) else '') for n in nodes]
            p = Path(folder) / f'{COMPAT.format(mod)}.py'; p.write_text('\n'.join(body) + '\n', encoding='utf-8'); out.append(p)
        return out

    def rewrite_imports(self, path, moved):
        """Point the imports of moved {module: {names}} in a staged patches.py at the compat modules"""
        text = path.read_text(encoding='utf-8'); lines = text.splitlines(); tree = ast.parse(text)
        edits = []
        for n in ast.walk(tree):
            if isinstance(n, ast.ImportFrom) and n.level == 0 and n.module in moved and any(a.name in moved[n.module] for a in n.names):
                keep = [a for a in n.names if a.name not in moved[n.module]]; port = [a for a in n.names if a.name in moved[n.module]]
                fmt = lambda al: ', '.join(a.name + (f' as {a.asname}' if a.asname else '') for a in al)
                ind = lines[n.lineno - 1][:len(lines[n.lineno - 1]) - len(lines[n.lineno - 1].lstrip())]
                new = ([f'{ind}from {n.module} import {fmt(keep)}'] if keep else []) + [f'{ind}from {COMPAT.format(n.module)} import {fmt(port)}   # sync_nxnative.py: not in Polar\'s {n.module}']
                edits.append((n.lineno, n.end_lineno, new))
        for a, b, new in sorted(edits, reverse=True): lines[a - 1:b] = new
        path.write_text('\n'.join(lines) + '\n', encoding='utf-8')

    def check(self, path, seen=None, ported=None):
        """Problems with the imports of a patches.py (or a vendored tool module) against Polar's dm/tools: [] when every one is there.
        Names Polar's module lacks and upstream's has are ported (recorded in ported {module: names}) instead, when porting is on."""
        seen = seen if seen is not None else set()
        imps, err = imports_of(path)
        if err: return [err]
        problems = []
        for mod, names in imps:
            if mod in STDLIB or mod in ('capstone', 'lz4', 'zstandard', 'zbic', 'fontTools', 'backports'): continue
            if not (TOOLS / f'{mod}.py').is_file():
                src = self.up / f'{mod}.py'
                if self.vendor and src.is_file() and mod not in seen:
                    seen.add(mod)
                    sub = self.check(src, seen)
                    if sub: problems.append(f'needs dm/tools/{mod}.py (upstream only), which itself ' + '; '.join(sub)); continue
                    shutil.copy2(src, TOOLS / src.name); self.vendored.append(mod); self._names.pop(mod, None)
                    continue
                problems.append(f'imports {mod}, a dm/tools module Polar does not have' + (' (--vendor-tools may copy it)' if src.is_file() else ''))
                continue
            have = self.names(mod)
            if names and have is not None:
                lack = [n for n in names if n != '*' and n not in have]
                if lack and self.port and ported is not None and (need := self.closure(mod, lack)) is not None:
                    ported.setdefault(mod, set()).update(lack); self.ports.setdefault(mod, set()).update(need); continue
                if lack: problems.append(f'imports {", ".join(lack)} from {mod}, which Polar\'s {mod}.py does not define'
                                         + ('' if self.closure(mod, lack) is None else ' (porting would add them)'))
        return problems


LOADER = r'''
import importlib.util, json, os, sys, types
sys.path[:0] = sys.argv[1].split(os.pathsep)
kinds, out = json.loads(sys.argv[2]), {}

def rules_ok(path, m):   # the checks of dm/tools/tests/test_patches.py Registry: function-matched rules Polar's rewriter can take
    from nso_match import validate, validate_stub
    import docs_patches
    mods = []
    for line in open(os.path.join(os.path.dirname(path), 'game.tsv'), encoding='utf-8'):
        c = line.rstrip('\n').split('\t')
        if c[0].strip() == 'modules': mods = ' '.join(c[1:]).split()
    for module, rules in (getattr(m, 'MATCH_CUTS', {}) or {}).items():
        assert module in mods and module != 'sdk', f'MATCH_CUTS of module {module}'
        assert rules, f'empty MATCH_CUTS of {module}'
        for rule in rules: validate(rule)
    for kind in ('MATCH_FRAME_STEP', 'MATCH_STUBS'):
        for module, rules in (getattr(m, kind, {}) or {}).items():
            assert module == 'main' and rules and len({r['name'] for r in rules}) == 1, f'{kind} of {module}: one frame step of main'
            for rule in rules:
                validate_stub({k: v for k, v in rule.items() if k != 'fps_required'})
                if 'calls' in rule or 'locate' in rule:
                    for found in rule['reviewed']:
                        sites = docs_patches.frame_step_sites(rule['stub'], base=0x100000, found=found)[0]
                        assert sites and all(0x100000 <= o < 0x200000 for o, _ in sites), f'{rule["name"]}: sites'
                    continue
                sites, _, in_others, _ = docs_patches.frame_step_sites(rule['stub'], base=0x100000, others=rule.get('others', {}))
                assert sites and all(0x100000 <= o < 0x100000 + rule['size'] for o, _ in sites), f'{rule["name"]}: sites'
                if rule.get('others'):
                    rest = []
                    ctx = types.SimpleNamespace(here=lambda: 0x8000000, emit=lambda w: None, site=lambda off, orig: None, put=lambda off, words, why, rest=rest: rest.append(off),
                                                state=0x9000000, render_scale=0, step_max=0, base=0x100000, others={l: None for l in rule['others']}, capabilities=set(), fps_ready=False)
                    rule['stub'](ctx)

for n, path in enumerate(sys.argv[3:]):
    try:
        spec = importlib.util.spec_from_file_location(f'patches_{n}', path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    except BaseException as e:
        out[path] = {'error': f'{type(e).__name__}: {e}'.splitlines()[0][:300]}; continue
    claims = {k: sorted(str(b) for b in getattr(m, k, {}) or {}) for k in kinds}
    claims['VARIANT_CUTS'] = sorted(f'{v}/{b}' for v, bs in (getattr(m, 'VARIANT_CUTS', {}) or {}).items() for b in bs)
    try:
        if os.path.basename(path) == 'patches.py': rules_ok(path, m)
    except BaseException as e: claims['error'] = f'its function-matched rules fail Polar\'s checks: {type(e).__name__}: {e}'.splitlines()[0][:300]
    out[path] = claims
print(json.dumps(out))
'''


def load_patch_files(paths, extra=None):
    """{path: {kind: [build IDs]} or {'error': ...}}, each file executed as patch_nso.py does (cwd and PYTHONPATH ignored); extra: a folder searched before dm/tools"""
    if not paths: return {}
    with tempfile.TemporaryDirectory() as cwd:
        r = subprocess.run([sys.executable, '-I', '-c', LOADER, os.pathsep.join(map(str, filter(None, [extra, TOOLS]))), json.dumps(PATCH_KINDS), *map(str, paths)],
                           cwd=cwd, text=True, capture_output=True, timeout=600)
    if r.returncode: raise SystemExit(f'loading patches failed: {r.stderr[-2000:]}')
    return json.loads(r.stdout.strip().splitlines()[-1])


def claims_of(result):
    return {(k, b) for k, bs in result.items() if k != 'error' for b in bs}


def header_check(staged):
    """Polar's game.py makes the host header from the profile (its value checks exit with a message)"""
    with tempfile.TemporaryDirectory() as t:
        r = subprocess.run([sys.executable, '-I', str(GAMES / 'game.py'), 'header', str(staged), str(Path(t) / 'game_profile.h')],
                           cwd=t, text=True, capture_output=True, timeout=120)
    if r.returncode == 0: return None
    msg = (r.stderr or r.stdout).strip().splitlines()
    return (msg[-1] if msg else f'exit {r.returncode}')[:300]


# ---------------------------------------------------------------- one profile

def same_tree(a, b):
    files = lambda d: {f.relative_to(d): f for f in d.rglob('*') if f.is_file() and f.name != MARK}
    fa, fb = files(a), files(b)
    return fa.keys() == fb.keys() and all(fa[k].read_bytes() == fb[k].read_bytes() for k in fa)


def stage(src, dst, polar_dir=None, merge=False):
    dst.mkdir(parents=True)
    if polar_dir and polar_dir.is_dir():   # Polar's own files (shader tables, cheats, Android keys) stay; upstream's replace the ones they share
        for f in polar_dir.iterdir():
            if f.is_dir():
                if f.name != '__pycache__': shutil.copytree(f, dst / f.name, ignore=NOCACHE)
            elif f.is_file() and f.name != MARK: shutil.copy2(f, dst / f.name)
    for f in src.iterdir():
        if f.is_dir():
            if f.name != '__pycache__': shutil.copytree(f, dst / f.name, dirs_exist_ok=True, ignore=NOCACHE)
            continue
        if not f.is_file() or f.name in SKIP_FILES: continue
        if f.name == 'game.tsv' and merge and polar_dir and (polar_dir / 'game.tsv').is_file():
            (dst / 'game.tsv').write_text(merge_game_tsv(f.read_text(encoding='utf-8'), polar_dir / 'game.tsv'), encoding='utf-8')
        else:
            shutil.copy2(f, dst / f.name)


def adapt(staged):
    """Rewrite upstream settings whose meaning differs in Polar; returns what was changed"""
    f = staged / 'game.tsv'; text = f.read_text(encoding='utf-8'); rows = read_tsv(f); done = []
    # upstream turned flush upload on for every game and dropped tex_flush_upload; Polar keeps it per game and needs it under tex_dirty_upload on
    if tsv_get(rows, 'tex_dirty_upload') == 'on' and not tsv_get(rows, 'tex_flush_upload'):
        text = text.rstrip('\n') + '\n# sync_nxnative.py: upstream uploads CPU-flushed textures for every game; Polar needs it said for tex_dirty_upload\ntex_flush_upload\ton\n'
        done.append('added tex_flush_upload on (upstream has it on for every game; Polar requires it with tex_dirty_upload on)')
    if done: f.write_text(text, encoding='utf-8')
    return done


def assess(gid, staged, known, tools, arch_ok):
    """(blockers, notes, info) for a staged profile"""
    block, notes, info = [], [], adapt(staged)
    try: rows = read_tsv(staged / 'game.tsv')
    except Exception as e: return [f'game.tsv unreadable: {e}'], notes, info
    tid = tsv_get(rows, 'title_id')
    if tid.upper() != gid.upper(): block.append(f'title_id {tid or "(none)"} is not the folder name')
    if not tsv_get(rows, 'modules'): block.append('game.tsv has no modules row')
    arch = tsv_get(rows, 'arch')
    if arch and arch.lower() not in ('arm64', 'aarch64') and not arch_ok:
        block.append(f'arch {arch}: 32-bit games need upstream\'s ARM32 translator, which Polar does not have')
    if (err := header_check(staged)): block.append(f'game.py header: {err}')
    unknown = sorted({k for k, _ in rows if k not in known})
    if unknown: notes.append('keys Polar does not read: ' + ', '.join(unknown))
    for f in sorted(staged.glob('*_defaults.tsv')):
        if not (TOOLS / f'{f.stem}.py').is_file(): notes.append(f'{f.name}: Polar has no dm/tools/{f.stem}.py to apply it')
    if (staged / 'patches.py').is_file():
        ported = {}
        block += tools.check(staged / 'patches.py', ported=ported)
        if ported and not block:
            tools.rewrite_imports(staged / 'patches.py', ported)
            notes.append('uses upstream helpers ported into ' + ', '.join(f'dm/tools/{COMPAT.format(m)}.py ({", ".join(sorted(v))})' for m, v in sorted(ported.items()))
                         + ': they load, but have not run against Polar\'s tools on a real dump')
    return block, notes, info


# ---------------------------------------------------------------- notes: links and the games table

GH = 'https://github.com/seedds/nxnative/blob/{}/{}'
LINK = re.compile(r'\]\(([^)\s]+)((?:\s+"[^"]*")?)\)')
_ANCH = {}


def md_anchors(path):   # GitHub's heading anchors, as dm/tools/tests/test_docs.py computes them
    if path not in _ANCH:
        sys.path.insert(0, str(TOOLS)); import docs_symptoms; sys.path.pop(0)
        seen, out, fence = {}, set(), False
        for line in path.read_text(errors='replace').split('\n'):
            if line.startswith('```'): fence = not fence
            if fence: continue
            m = re.match(r'#{1,6}\s+(.*?)\s*#*$', line)
            if not m: continue
            sl = docs_symptoms.slug(m.group(1)); n = seen.get(sl, 0); seen[sl] = n + 1
            out.add(sl if n == 0 else f'{sl}-{n}')
        _ANCH[path] = out
    return _ANCH[path]


def fix_links(staged, dest, gid, upstream, commit):
    """Relative links of a staged profile's Markdown that would not resolve from dest (a doc section Polar does not have, a profile it lacks) point at upstream's
    file at the imported commit instead. Returns how many were changed."""
    from urllib.parse import unquote
    sha, changed = commit.split()[0], 0
    for md in staged.rglob('*.md'):
        rel = md.relative_to(staged)
        def resolve(target):
            file, _, anchor = target.partition('#')
            if re.match(r'[a-z][a-z0-9+.-]*:', target, re.I) or not file and not anchor: return target
            here = (dest / rel).parent
            d = (here / unquote(file)).resolve() if file else (dest / rel)
            try: inside = d.relative_to(dest.resolve()); d = staged / inside   # the profile's own files are still in staging
            except ValueError: pass
            if d.exists() and (not anchor or d.suffix != '.md' or unquote(anchor).lower() in md_anchors(d)): return target
            up = ((upstream / 'dm/games' / gid / rel).parent / unquote(file)).resolve() if file else (upstream / 'dm/games' / gid / rel)
            try: path = up.relative_to(upstream.resolve()).as_posix()
            except ValueError: return target
            return GH.format(sha, path) + (f'#{anchor}' if anchor else '')
        text = md.read_text(encoding='utf-8', errors='replace'); out, fence = [], False
        for line in text.split('\n'):
            if line.startswith('```'): fence = not fence
            if not fence:
                parts = re.split(r'(`[^`]*`)', line)
                for i in range(0, len(parts), 2):
                    parts[i] = LINK.sub(lambda m: f']({resolve(m.group(1).strip("<>"))}{m.group(2)})', parts[i])
                new = ''.join(parts)
                if new != line: changed += 1; line = new
            out.append(line)
        if changed: md.write_text('\n'.join(out), encoding='utf-8')
    return changed


ROW = re.compile(r'^\| \[([^\]]+)\]\(([0-9A-F]{16})/README\.md\) \| `([0-9A-F]{16})`')


def update_games_table(upstream):
    """dm/games/README.md: a row for every imported profile in dm/games (upstream's row, less its Frame rate patch column), none for imported ones that left"""
    readme = GAMES / 'README.md'; lines = readme.read_text(encoding='utf-8').split('\n')
    rows = [i for i, l in enumerate(lines) if ROW.match(l)]
    if not rows: return
    up_rows = {}
    for l in (upstream / 'dm/games/README.md').read_text(encoding='utf-8').split('\n'):
        if (m := ROW.match(l)): up_rows.setdefault(m.group(2), '|'.join(l.split('|')[:7]) + '|')
    imported = {d.name for d in GAMES.iterdir() if (d / MARK).is_file() and (d / 'game.tsv').is_file()
                and not re.search(r'^program_of\t', (d / 'game.tsv').read_text(encoding='utf-8'), re.M)}
    first, last = rows[0], rows[-1]
    keep = [l for l in lines[first:last + 1] if not ((m := ROW.match(l)) and (m.group(2) in imported or not (GAMES / m.group(2) / 'game.tsv').is_file()))]
    have = {ROW.match(l).group(2) for l in keep if ROW.match(l)}
    for gid in sorted(imported - have):
        row = up_rows.get(gid)
        if not row:
            name = tsv_get(read_tsv(GAMES / gid / 'game.tsv'), 'name') or gid
            row = f'| [{name}]({gid}/README.md) | `{gid}` | — | — | — | — |'
        key = (ROW.match(row).group(1)).lower()
        at = next((i for i, l in enumerate(keep) if (m := ROW.match(l)) and m.group(1).lower() > key), len(keep))
        keep.insert(at, row)
    lines[first:last + 1] = keep
    readme.write_text('\n'.join(lines), encoding='utf-8')


READINESS = ('# What this game needs of an Android phone, for the launcher\'s readiness check (android/README.md "Readiness check"; the format in dm/games/README.md "Readiness rows").\n'
             '# Written by scripts/sync_nxnative.py for a profile imported from upstream nxnative: bring-up until someone plays it on Android (the launcher warns).\n'
             '# Replace this file (and drop the profile\'s nxnative_import.tsv) once the game is tested.\n\nstatus\tbring-up\n')
PROPS = REPO / 'android/app/gradle.properties'


def register_imported():
    """Each imported profile in dm/games is a bring-up game of the APK: its readiness.tsv status row, and its title ID in gradle.properties' nxGamesImported
    (built when named with -PnxGames or the build workflows' games input; the default nxGames stays Polar's list, whose games have shader tables)"""
    ids = sorted(d.name for d in GAMES.iterdir() if (d / MARK).is_file() and (d / 'game.tsv').is_file())
    for g in ids:
        if not (GAMES / g / 'readiness.tsv').is_file(): (GAMES / g / 'readiness.tsv').write_text(READINESS, encoding='utf-8')
    if not PROPS.is_file(): return
    lines = PROPS.read_text(encoding='utf-8').split('\n')
    lines = [l for l in lines if not l.startswith(('nxGamesImported=', '# nxGamesImported:', '# Not in a default build: name them in -PnxGames'))]
    at = next((i + 1 for i, l in enumerate(lines) if l.startswith('nxGames=')), len(lines))
    lines[at:at] = ['# nxGamesImported: the games imported from upstream nxnative (scripts/sync_nxnative.py writes this row), each with a readiness.tsv status bring-up row.',
                    '# Not in a default build: name them in -PnxGames=<title ID>,... (or the build workflows\' games input). dm/tools/tests/test_android_games.py counts them as supported.',
                    'nxGamesImported=' + ','.join(ids)]
    PROPS.write_text('\n'.join(lines), encoding='utf-8')


def regenerate_docs():
    """The generated pages that list every profile's patches"""
    for tool in ('docs_patches.py',):
        r = subprocess.run([sys.executable, '-I', str(TOOLS / tool)], cwd=REPO, text=True, capture_output=True)
        if r.returncode: print(f'warning: {tool} failed: {(r.stderr or r.stdout).strip().splitlines()[-1:]}')


# ---------------------------------------------------------------- report

def listed_games(upstream):
    """Title IDs the upstream README lists (its Switch 2 games), in order"""
    out = []
    for m in re.finditer(r'\[([^\]]+)\]\(dm/games/([0-9A-Fa-f]{16})/README\.md\)', (upstream / 'README.md').read_text(encoding='utf-8')):
        if m.group(2).upper() not in (x[1] for x in out): out.append((m.group(1), m.group(2).upper()))
    return out


def write_report(results, listed, upstream_commit, pso_only, vendored, args):
    by = {r['id']: r for r in results}
    count = lambda s: sum(1 for r in results if r['status'] == s)
    esc = lambda s: s.replace('|', '\\|')
    L = ['# nxnative game library import', '',
         f'Made by `scripts/sync_nxnative.py` on {datetime.date.today()} from upstream nxnative `{upstream_commit}`. Run it again to refresh.', '',
         '| Result | Profiles |', '|---|---|']
    for s, what in (('ready', 'imported, every check passed'), ('review', 'imported; uses settings Polar ignores'),
                    ('blocked', 'held in `dm/games-pending` (would break the rewriter or cannot run here)'),
                    ('polar', 'Polar\'s own profile, identical upstream or kept as Polar\'s'), ('updated', 'Polar\'s profile refreshed from upstream')):
        L.append(f'| {s} — {what} | {count(s)} |')
    L += ['', f'{pso_only} upstream folders hold only a Metal pipeline cache (no game.tsv) and were skipped.']
    if vendored: L += ['', 'Added to `dm/tools` from upstream: ' + ', '.join(f'`{m}.py`' for m in vendored) + '.']
    L += ['', 'Status is about the profile only. No imported game has been run on Android: treat every one as untested until someone plays it.', '',
          '## Games listed in the nxnative README', '', '| Game | Title ID | Status | Notes |', '|---|---|---|---|']
    for name, gid in listed:
        r = by.get(gid, {'status': 'missing upstream', 'issues': []})
        L.append(f'| {esc(name)} | `{gid}` | {r["status"]} | {esc("; ".join(r["issues"]))} |')
    L += ['', '## Every profile', '', '| Game | Title ID | Status | Notes |', '|---|---|---|---|']
    for r in sorted(results, key=lambda r: (r['name'] or '~').lower()):
        L.append(f'| {esc(r["name"])} | `{r["id"]}` | {r["status"]} | {esc("; ".join(r["issues"]))} |')
    out = REPO / 'docs/nxnative_import.md'
    out.write_text('\n'.join(L) + '\n', encoding='utf-8')
    with open(REPO / 'docs/nxnative_import.tsv', 'w', encoding='utf-8') as f:
        f.write('title_id\tname\tstatus\tissues\n')
        for r in sorted(results, key=lambda r: r['id']): f.write(f'{r["id"]}\t{r["name"]}\t{r["status"]}\t{" | ".join(r["issues"])}\n')
    return out


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0], formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--upstream', default=UPSTREAM_URL, help='nxnative checkout folder or git URL (default: %(default)s)')
    ap.add_argument('--ref', help='branch or tag of upstream to use (with a URL)')
    ap.add_argument('--update-shared', action='store_true', help='refresh the profiles Polar has too from upstream (keeps Polar-only keys and shader tables)')
    ap.add_argument('--vendor-tools', action='store_true', help='copy dm/tools modules that upstream patches import and Polar lacks entirely')
    ap.add_argument('--no-port-helpers', action='store_true', help='do not port upstream helper functions that imported patches.py files need (dm/tools/nxn_compat_*.py)')
    ap.add_argument('--strict', action='store_true', help='hold "review" profiles in dm/games-pending too')
    ap.add_argument('--dry-run', action='store_true', help='check and report; change nothing in dm/games')
    ap.add_argument('--only', nargs='*', help='only these title IDs')
    args = ap.parse_args()

    up = upstream_checkout(args.upstream, args.ref)
    up_commit = commit_of(up)
    print(f'upstream {up_commit}; Polar {commit_of(REPO)}', flush=True)
    known, tools = KnownKeys(), Tools(up, args.vendor_tools and not args.dry_run, not args.no_port_helpers)
    arch_ok = (TOOLS / 'arm32_xlate.c').is_file()

    up_dirs = sorted(d for d in (up / 'dm/games').iterdir() if d.is_dir() and len(d.name) == 16)
    pso_only = sum(1 for d in up_dirs if not (d / 'game.tsv').is_file())
    up_dirs = [d for d in up_dirs if (d / 'game.tsv').is_file() and (not args.only or d.name.upper() in {x.upper() for x in args.only})]

    # build IDs claimed by the patches that stay as they are: shared patches, Polar's own profiles (minus those this run may replace)
    replace = {d.name for d in up_dirs if (GAMES / d.name / MARK).is_file() or (args.update_shared and (GAMES / d.name / 'game.tsv').is_file())}
    fixed = [TOOLS / f for f in SHARED_PATCHES if (TOOLS / f).is_file()] + \
            [p for p in sorted(GAMES.glob('*/patches.py')) if p.parent.name not in replace]
    base = load_patch_files(fixed)
    if bad := {p: r['error'] for p, r in base.items() if 'error' in r}:
        sys.exit('Polar\'s own patches do not load, fix them first:\n' + '\n'.join(f'  {p}: {e}' for p, e in bad.items()))
    claimed = {}
    for p, r in base.items():
        for c in claims_of(r): claimed[c] = p

    results, placed, work = [], [], Path(tempfile.mkdtemp(prefix='nxsync-'))
    try:
        todo = []
        for d in up_dirs:
            gid, mine = d.name, GAMES / d.name
            name = tsv_get(read_tsv(d / 'game.tsv'), 'name') or gid
            ours = (mine / 'game.tsv').is_file() and not (mine / MARK).is_file()
            if ours and not args.update_shared:
                same = (mine / 'game.tsv').is_file() and (mine / 'game.tsv').read_bytes() == (d / 'game.tsv').read_bytes()
                results.append({'id': gid, 'name': name, 'status': 'polar', 'issues': [] if same else ['upstream\'s profile differs (--update-shared takes it)']})
                continue
            st = work / gid
            prev = mine if mine.is_dir() else (PENDING / gid if (PENDING / gid).is_dir() else None)
            stage(d, st, prev, merge=ours)
            if not ours and not (st / 'readiness.tsv').is_file(): (st / 'readiness.tsv').write_text(READINESS, encoding='utf-8')
            block, notes, info = assess(gid, st, known, tools, arch_ok)
            if ours and (mine / 'shader_map.tsv').is_file():
                old, new = tsv_get(read_tsv(mine / 'game.tsv'), 'shader_versions'), tsv_get(read_tsv(st / 'game.tsv'), 'shader_versions')
                if old != new: notes.append(f'shader_versions {old} -> {new}: regenerate this profile\'s shader tables')
            todo.append((d, st, gid, name, ours, block, notes, info))

        compat = work / '_compat'; compat.mkdir(); compat_files = tools.write_compat(compat)
        loaded = load_patch_files([st / 'patches.py' for _, st, *_ in todo if (st / 'patches.py').is_file()], compat)
        for d, st, gid, name, ours, block, notes, info in todo:
            r = loaded.get(str(st / 'patches.py'))
            if r and 'error' in r:
                e = r['error']
                if e.startswith('its function-matched'):
                    e = 'patches.py ' + e[4:]
                    if 'needs name, size, fingerprints' in e or 'frame-step rule needs' in e: e += ' (upstream\'s newer rule kinds: locate / calls / fps_60, which Polar\'s rewriter cannot apply yet)'
                    elif 'SimpleNamespace' in e: e += ' (its frame-step stub reads a context field Polar\'s rewriter does not provide)'
                    block.append(e)
                else: block.append(f'patches.py does not load: {e}')
            elif r:
                dup = [f'{k} {b} (also in {Path(claimed[(k, b)]).parent.name if Path(claimed[(k, b)]).name == "patches.py" else Path(claimed[(k, b)]).name})'
                       for k, b in sorted(claims_of(r)) if (k, b) in claimed]
                if dup: block.append('patches.py claims build IDs already claimed: ' + ', '.join(dup[:4]) + (' ...' if len(dup) > 4 else ''))
            status = 'blocked' if block else ('review' if notes else 'ready')
            if ours:
                status = 'blocked' if block else ('polar' if same_tree(st, GAMES / gid) else 'updated')
            dest = GAMES / gid if status in ('ready', 'updated') or (status == 'review' and not args.strict) else PENDING / gid
            if r and 'error' not in r and dest.parent == GAMES:
                for c in claims_of(r): claimed[c] = str(dest / 'patches.py')
            issues = block + notes + [f'adapted: {i}' for i in info]
            results.append({'id': gid, 'name': name, 'status': status, 'issues': issues})
            if args.dry_run: continue
            if ours and status in ('blocked', 'polar'): continue   # Polar's working profile stays as it is
            if not ours:
              with open(st / MARK, 'w', encoding='utf-8') as f:
                f.write('# Imported from upstream nxnative by scripts/sync_nxnative.py. The profile is upstream\'s; a new run refreshes it (delete this file to keep it as Polar\'s own).\n')
                f.write(f'upstream\t{up_commit}\nstatus\t{status}\n' + ''.join(f'issue\t{i}\n' for i in issues))
            for old in (GAMES / gid, PENDING / gid):
                if old.is_dir() and old != dest and (old / MARK).is_file(): shutil.rmtree(old)
            if dest.is_dir(): shutil.rmtree(dest)
            dest.parent.mkdir(parents=True, exist_ok=True); shutil.copytree(st, dest, ignore=NOCACHE)
            if not ours: placed.append((dest, gid))
        if not args.dry_run:
            for f in compat_files: shutil.copy2(f, TOOLS / f.name)
            for dest, gid in placed: fix_links(dest, dest, gid, up, up_commit)   # every profile in place first: links between imported games resolve the same on every run
    finally:
        shutil.rmtree(work, ignore_errors=True)

    if not args.dry_run:
        update_games_table(up)
        register_imported()
        regenerate_docs()
    if not args.dry_run and PENDING.is_dir() and not (PENDING / 'README.md').is_file():
        (PENDING / 'README.md').write_text('# Pending nxnative profiles\n\nProfiles from upstream nxnative that `scripts/sync_nxnative.py` held back: each folder\'s '
                                           f'`{MARK}` says why. Nothing loads them from here. Fix one, move it to `dm/games`, or run the script again after Polar gains what it needs.\n', encoding='utf-8')
    rep = write_report(results, listed_games(up), up_commit, pso_only, tools.vendored + [COMPAT.format(m) for m, v in sorted(tools.ports.items()) if v], args)
    tally = {s: sum(1 for r in results if r['status'] == s) for s in ('ready', 'review', 'blocked', 'polar', 'updated')}
    print(' '.join(f'{k} {v}' for k, v in tally.items()) + f'; skipped {pso_only} cache-only folders' + (' (dry run)' if args.dry_run else ''))
    if tools.vendored: print('vendored into dm/tools: ' + ', '.join(tools.vendored))
    if tools.ports: print('ported helpers: ' + '; '.join(f'{m}: {", ".join(sorted(v))}' for m, v in sorted(tools.ports.items()) if v))
    print(f'report: {rep.relative_to(REPO)}')


if __name__ == '__main__':
    main()
