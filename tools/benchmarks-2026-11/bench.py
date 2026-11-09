"""
Data and helpers for the November 2026 benchmark series (docs/blog/benchmarks-2026-11).

Every number in the series comes from here, and everything here is read from the published dataset of the
round: src/_k6/results/202611241439 in https://github.com/NpgsqlRest/pg_function_load_tests (branch
202611241439). Nothing is typed by hand.
"""
import csv
import json
import math
import os
from collections import defaultdict

STAMP = '202611241439'
REPO = 'https://github.com/NpgsqlRest/pg_function_load_tests'
BLOB = f'{REPO}/blob/{STAMP}'
TREE = f'{REPO}/tree/{STAMP}'
DATA = f'{TREE}/src/_k6/results/{STAMP}'
BASE = '/blog/benchmarks-2026-11'

# tag -> (display name, platform, language/runtime, how the API is made)
SERVICES = {
    'npgsqlrest-routine-aot-v4.1.0': ('NpgsqlRest 4.1 AOT · functions', 'NpgsqlRest', '.NET 11 native AOT', 'generated from functions'),
    'npgsqlrest-routine-jit-v4.1.0': ('NpgsqlRest 4.1 JIT · functions', 'NpgsqlRest', '.NET 11', 'generated from functions'),
    'npgsqlrest-file-aot-v4.1.0': ('NpgsqlRest 4.1 AOT · SQL files', 'NpgsqlRest', '.NET 11 native AOT', 'generated from SQL files'),
    'npgsqlrest-file-jit-v4.1.0': ('NpgsqlRest 4.1 JIT · SQL files', 'NpgsqlRest', '.NET 11', 'generated from SQL files'),
    'npgsqlrest-routine-aot-v3.21.0': ('NpgsqlRest 3.21 AOT · functions', 'NpgsqlRest', '.NET 10 native AOT', 'generated from functions'),
    'npgsqlrest-routine-jit-v3.21.0': ('NpgsqlRest 3.21 JIT · functions', 'NpgsqlRest', '.NET 10', 'generated from functions'),
    'npgsqlrest-file-aot-v3.21.0': ('NpgsqlRest 3.21 AOT · SQL files', 'NpgsqlRest', '.NET 10 native AOT', 'generated from SQL files'),
    'npgsqlrest-file-jit-v3.21.0': ('NpgsqlRest 3.21 JIT · SQL files', 'NpgsqlRest', '.NET 10', 'generated from SQL files'),
    'net11-minapi-npgsql-jit': ('.NET 11 · plain Npgsql', '.NET', '.NET 11', 'hand-written, Minimal API'),
    'net11-minapi-dapper-jit': ('.NET 11 · Dapper', '.NET', '.NET 11', 'hand-written, Minimal API'),
    'net11-minapi-ef-jit': ('.NET 11 · EF Core', '.NET', '.NET 11', 'hand-written, Minimal API'),
    'net10-minapi-npgsql-jit': ('.NET 10 · plain Npgsql', '.NET', '.NET 10', 'hand-written, Minimal API'),
    'net10-minapi-dapper-jit': ('.NET 10 · Dapper', '.NET', '.NET 10', 'hand-written, Minimal API'),
    'net10-minapi-ef-jit': ('.NET 10 · EF Core', '.NET', '.NET 10', 'hand-written, Minimal API'),
    'go-app-v1.27': ('Go 1.27 · net/http', 'Go', 'Go 1.27', 'hand-written, pgx'),
    'gin-app-v1.12.0': ('Gin 1.12 (Go)', 'Go', 'Go 1.27', 'hand-written, pgx'),
    'rust-app-v1.100.0': ('Actix-web 4.20 (Rust)', 'Rust', 'Rust 1.100', 'hand-written, tokio-postgres'),
    'axum-app-v0.8.9': ('Axum 0.8 (Rust)', 'Rust', 'Rust 1.100', 'hand-written, tokio-postgres'),
    'java25-spring-boot-v4.2.0': ('Spring Boot 4.2 (Java 25)', 'Java', 'Java 25', 'hand-written, JDBC'),
    'fastify-app-v5.12.8': ('Fastify 5.12', 'Node.js', 'Node.js 26', 'hand-written, pg'),
    'express-app-v5.3.0': ('Express 5.3', 'Node.js', 'Node.js 26', 'hand-written, pg'),
    'nestjs-app-v12.6.0': ('NestJS 12.6', 'Node.js', 'Node.js 26', 'hand-written, pg'),
    'bun-app-v1.4.5': ('Bun 1.4', 'Bun & Deno', 'Bun 1.4', 'hand-written, postgres.js'),
    'deno-app-v2.9.8': ('Deno 2.9', 'Bun & Deno', 'Deno 2.9', 'hand-written, postgres.js'),
    'django-app-v6.1.3': ('Django 6.1', 'Python', 'Python 3.15', 'hand-written, psycopg'),
    'fastapi-app-v0.165.0': ('FastAPI 0.165', 'Python', 'Python 3.15', 'hand-written, asyncpg'),
    'swoole-php-app-v6.2.6': ('Swoole 6.2 (PHP)', 'PHP', 'PHP 8.5', 'hand-written, PDO'),
    'laravel-v13.43.0-octane-app': ('Laravel Octane 13.43', 'PHP', 'PHP 8.5', 'hand-written, on Swoole'),
    'postgrest-v16.6': ('PostgREST 16.6', 'PostgREST', 'Haskell', 'generated from the schema'),
    'hasura-v2.50.10': ('Hasura 2.50 (GraphQL)', 'GraphQL', 'Haskell', 'generated, GraphQL'),
    'postgraphile-v5.2.1': ('PostGraphile 5.2 (GraphQL)', 'GraphQL', 'Node.js 26', 'generated, GraphQL'),
}
# tag -> the file that holds the service's endpoints (relative to its directory in src/)
SOURCE = {
    'axum-app-v0.8.9': 'src/main.rs', 'rust-app-v1.100.0': 'src/main.rs',
    'bun-app-v1.4.5': 'app.ts', 'deno-app-v2.9.8': 'app.ts',
    'django-app-v6.1.3': 'app/views.py', 'fastapi-app-v0.165.0': 'app.py',
    'express-app-v5.3.0': 'app.js', 'fastify-app-v5.12.8': 'app.js', 'nestjs-app-v12.6.0': 'src/perf.controller.ts',
    'gin-app-v1.12.0': 'main.go', 'go-app-v1.27': 'main.go',
    'java25-spring-boot-v4.2.0': 'src/main/java/com/example/demo/Application.java',
    'swoole-php-app-v6.2.6': 'server.php', 'laravel-v13.43.0-octane-app': 'routes/api.php',
    'postgrest-v16.6': 'postgrest.conf', 'postgraphile-v5.2.1': 'graphile.config.mjs',
    'hasura-v2.50.10': 'metadata/databases/databases.yaml',
}
for _tag in list(SERVICES):
    if _tag.startswith('net1'):
        SOURCE[_tag] = 'Program.cs'
    elif _tag.startswith('npgsqlrest'):
        SOURCE[_tag] = 'appsettings.json'

# scenario -> (k6 script, PostgreSQL file with the function, SQL file used by the NpgsqlRest SQL file services)
TEST_CODE = {
    'perf-test': ('script.js', 'init.sql', 'perf-test.sql'),
    'minimal': ('scenarios/minimal-baseline.js', 'init.sql', 'perf-minimal.sql'),
    'post': ('scenarios/post-body.js', 'init.sql', 'perf-post.sql'),
    'nested': ('scenarios/nested-json.js', 'init.sql', 'perf-nested.sql'),
    'large': ('scenarios/large-payload.js', 'init.sql', 'perf-large-payload.sql'),
    'params': ('scenarios/many-params.js', 'init.sql', 'perf-many-params.sql'),
    'table-get': ('scenarios/table-get.js', 'tables.sql', 'perf-table-get.sql'),
    'table-list': ('scenarios/table-list.js', 'tables.sql', 'perf-table-list.sql'),
    'table-insert': ('scenarios/table-insert.js', 'tables.sql', 'perf-table-insert.sql'),
}

FAMILIES = ['NpgsqlRest', '.NET', 'Go', 'Rust', 'Java', 'Node.js', 'Bun & Deno', 'Python', 'PHP', 'PostgREST', 'GraphQL']

# Services that return jsonb columns as a JSON string, not as nested JSON (see the series introduction).
JSON_AS_TEXT = {
    'post': {'go-app-v1.27', 'gin-app-v1.12.0', 'django-app-v6.1.3', 'fastapi-app-v0.165.0', 'swoole-php-app-v6.2.6',
             'laravel-v13.43.0-octane-app', 'bun-app-v1.4.5', 'deno-app-v2.9.8'},
    'nested': {'go-app-v1.27', 'gin-app-v1.12.0', 'django-app-v6.1.3', 'fastapi-app-v0.165.0', 'swoole-php-app-v6.2.6',
               'laravel-v13.43.0-octane-app'},
}

# scenario -> (page slug, short title, long title)
SCENARIOS = {
    'perf-test': ('data-types', 'Data types', 'Data Types: 23 PostgreSQL Types, 1 to 500 Rows'),
    'minimal': ('minimal', 'Minimal request', 'Minimal Request: The Cost of Doing Almost Nothing'),
    'post': ('post-body', 'POST body', 'POST Body: Reading JSON In, Writing JSON Out'),
    'nested': ('nested-json', 'Nested JSON', 'Nested JSON: Objects Inside Objects'),
    'large': ('large-payload', 'Large payload', 'Large Payload: 100 KB and 500 KB Responses'),
    'params': ('many-parameters', 'Many parameters', 'Many Parameters: Twenty Values in the Query String'),
    'table-get': ('tables', 'Table lookup', 'Tables: one row by primary key'),
    'table-list': ('tables', 'Table list page', 'Tables: one page of a list'),
    'table-insert': ('tables', 'Table insert', 'Tables: an insert that returns the row'),
}
SCENARIO_ORDER = ['perf-test', 'minimal', 'post', 'nested', 'large', 'params', 'table-get', 'table-list', 'table-insert']

# The test of each scenario that the summary tables use.
REFERENCE = {
    'perf-test': {'vus': 100, 'records': 10},
    'minimal': {'vus': 100},
    'post': {'vus': 50, 'records': 10},
    'nested': {'vus': 50, 'depth': 1},
    'large': {'vus': 25, 'sizeKb': 100},
    'params': {'vus': 50},
    'table-get': {'vus': 50},
    'table-list': {'vus': 50},
    'table-insert': {'vus': 50},
}


def num(v):
    if v is None or v == '':
        return None
    try:
        return float(v)
    except ValueError:
        return None


class Round:
    def __init__(self, run_dir):
        self.dir = run_dir
        self.rows = []
        with open(os.path.join(run_dir, 'results_extended.csv')) as f:
            for r in csv.DictReader(f):
                row = {'tag': r['tag'], 'scenario': r['scenario'], 'atLimit': r['atLimit'], 'exitCode': r['exitCode']}
                for k in ('vus', 'records', 'depth', 'sizeKb'):
                    row[k] = int(float(r[k])) if r[k] != '' else None
                for k in ('requests', 'rps', 'rpsHold', 'latencyAvg', 'latencyMed', 'latencyP90', 'latencyP95', 'latencyP99',
                          'latencyMax', 'failed', 'svcCpuAvg', 'svcCpuPeak', 'svcMemAvgMb', 'svcMemPeakMb', 'pgCpuAvg',
                          'k6CpuAvg', 'rpsPerCore', 'ttfbAvg', 'checksPassed', 'pgCalls', 'pgExecMs', 'pgConnections',
                          'pgExecMsPerCall', 'dbTimeShare', 'dataReceivedBytes'):
                    row[k] = num(r.get(k))
                row['invalid'] = bool(row['requests'] and (row['failed'] or 0) > 0.01 * row['requests'])
                self.rows.append(row)
        self.meta = json.load(open(os.path.join(run_dir, 'results.json')))['meta']
        self.env = json.load(open(os.path.join(run_dir, 'stats', 'environment.json')))
        self.footprint = {}
        with open(os.path.join(run_dir, 'stats', 'services.csv')) as f:
            for r in csv.DictReader(f):
                self.footprint[r['service']] = {k: num(r[k]) for k in ('imageMb', 'startupMs', 'idleMemMb')}
        self.tags = [t for t in SERVICES if any(r['tag'] == t for r in self.rows)]
        self.by_combo = defaultdict(dict)
        for r in self.rows:
            self.by_combo[combo(r)][r['tag']] = r

    def combos(self, scenario):
        keys = [c for c in self.by_combo if c[0] == scenario]
        return sorted(keys, key=lambda c: (c[1], c[2] or 0, c[3] or 0, c[4] or 0))

    def reference(self, scenario):
        ref = REFERENCE[scenario]
        for c in self.combos(scenario):
            d = dict(zip(('scenario', 'vus', 'records', 'depth', 'sizeKb'), c))
            if all(d[k] == v for k, v in ref.items()):
                return c
        raise KeyError(scenario)

    def ranked(self, c, key='rps', lower=False):
        """The rows of one combination, best first. Failed tests last."""
        rows = list(self.by_combo[c].values())
        good = [r for r in rows if not r['invalid'] and r.get(key) is not None]
        bad = [r for r in rows if r['invalid'] or r.get(key) is None]
        good.sort(key=lambda r: r[key] if lower else -r[key])
        return good + bad

    def rank_of(self, tag, c):
        for i, r in enumerate(self.ranked(c)):
            if r['tag'] == tag:
                return i + 1
        return None


CODE_EXTENSIONS = ('.py', '.js', '.ts', '.mjs', '.go', '.rs', '.java', '.php', '.cs')
CONFIG_FILES = ('appsettings.json', 'postgrest.conf')
SKIP_DIRS = ('node_modules', 'obj', 'bin', 'target', '__pycache__', 'vendor')


def count_lines(path):
    with open(path, errors='ignore') as f:
        return sum(1 for line in f if line.strip())


def lines_of_code(R):
    """tag -> (lines of the service's own code and configuration, lines of SQL it needs, what the SQL is).

    Counted: non-blank lines of the files in the repository that a person wrote for the service. Not counted:
    Dockerfiles and package manifests, and the table definitions and test data, which are the same for all.
    The SQL is the functions every service calls; the NpgsqlRest SQL file services need no functions and
    count their .sql files instead.
    """
    src = os.path.normpath(os.path.join(R.dir, '..', '..', '..'))
    pg = os.path.join(src, '_postgres')
    with open(os.path.join(pg, 'tables.sql'), errors='ignore') as f:
        tables = f.read()
    table_functions = sum(1 for line in tables[tables.index('-- SCENARIO 6'):].splitlines() if line.strip())
    functions = count_lines(os.path.join(pg, 'init.sql')) + table_functions
    sql_files = sum(count_lines(os.path.join(src, '_sql_files', f)) for f in os.listdir(os.path.join(src, '_sql_files')) if f.endswith('.sql'))
    out = {}
    for tag in R.tags:
        code = 0
        for root, dirs, files in os.walk(os.path.join(src, tag)):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
            for fn in files:
                if fn.endswith(CODE_EXTENSIONS) or fn in CONFIG_FILES or (tag.startswith('hasura') and fn.endswith('.yaml')):
                    code += count_lines(os.path.join(root, fn))
        if tag.startswith('npgsqlrest-file'):
            out[tag] = (code, sql_files, 'SQL files')
        elif tag.startswith('hasura'):
            out[tag] = (code, functions + count_lines(os.path.join(pg, 'hasura.sql')), 'functions and wrappers')
        else:
            out[tag] = (code, functions, 'functions')
    return out


def combo(r):
    return (r['scenario'], r['vus'], r['records'], r['depth'], r['sizeKb'])


def combo_label(c, long=False):
    scenario, vus, records, depth, size = c
    users = f'{vus} concurrent user' + ('' if vus == 1 else 's')
    parts = [users if long else f'{vus} users']
    if scenario in ('perf-test', 'post') and records is not None:
        parts.append(f'{records} row' + ('' if records == 1 else 's'))
    if depth is not None:
        parts.append(f'depth {depth}')
    if size is not None:
        parts.append(f'{size} KB')
    return ', '.join(parts)


def name(tag):
    return SERVICES[tag][0]


def family(tag):
    return SERVICES[tag][1]


ENDPOINT = {   # scenario -> the name of its endpoint, as it appears in routes ("perf-minimal") and in SQL ("perf_minimal")
    'perf-test': 'perf-test', 'minimal': 'perf-minimal', 'post': 'perf-post', 'nested': 'perf-nested',
    'large': 'perf-large-payload', 'params': 'perf-many-params', 'table-get': 'perf-table-get',
    'table-list': 'perf-table-list', 'table-insert': 'perf-table-insert',
}


def _find_line(path, patterns):
    """The number of the first line of a file that matches any of the patterns, tried in order."""
    import re
    try:
        with open(path, errors='ignore') as f:
            lines = f.readlines()
    except OSError:
        return None
    for pattern in patterns:
        rx = re.compile(pattern)
        for i, line in enumerate(lines):
            if rx.search(line):
                return i + 1
    return None


def endpoint_links(src):
    """tag -> {scenario: url of the line where the service handles that endpoint}. src is the benchmark
    repository's src directory. For a hand-written service the line is the handler in its source file. For a
    generated API there is no handler: the link goes to the PostgreSQL function (or the SQL file) it exposes."""
    import re
    out = {}
    for tag in SERVICES:
        out[tag] = {}
        path = os.path.join(src, tag, SOURCE[tag])
        for scenario, endpoint in ENDPOINT.items():
            sql_name = endpoint.replace('-', '_')
            generated = SERVICES[tag][3].startswith('generated')
            if tag.startswith('npgsqlrest-file'):
                out[tag][scenario] = f'{BLOB}/src/_sql_files/{endpoint}.sql'
                continue
            if generated:
                sql = 'hasura.sql' if tag.startswith('hasura') else TEST_CODE[scenario][1]
                schema = 'hasura' if tag.startswith('hasura') else 'public'
                line = _find_line(os.path.join(src, '_postgres', sql), [rf'create function {schema}\.{sql_name}\('])
                out[tag][scenario] = f'{BLOB}/src/_postgres/{sql}' + (f'#L{line}' if line else '')
                continue
            route = rf'["\'`/]{re.escape(endpoint)}["\'`]'
            definition = r'^\s*(pub\s+)?(async\s+)?(def|fn|func|function)\s+'
            line = None
            # a route that names its handler (Go: HandleFunc("/api/x", handleX); Axum: .route("/api/x", get(handle_x))):
            # go to the handler, not to the line that registers it
            registration = _find_line(path, [route + r'\s*,\s*(?:(?:get|post)\()?\w+\)'])
            if registration:
                with open(path, errors='ignore') as f:
                    text = f.readlines()[registration - 1]
                handler = re.search(route + r'\s*,\s*(?:(?:get|post)\()?(\w+)\)', text).group(1)
                line = _find_line(path, [definition + handler + r'\b'])
            if not line:
                line = _find_line(path, [definition + sql_name + r'\b', route])
            if not line:
                # only the SQL names the endpoint (a view function with another name): the definition above it
                hit = _find_line(path, [rf'\b{sql_name}\b'])
                if hit:
                    with open(path, errors='ignore') as f:
                        text_lines = f.readlines()
                    line = next((n for n in range(hit, 0, -1) if re.search(definition, text_lines[n - 1])), hit)
            out[tag][scenario] = f'{BLOB}/src/{tag}/{SOURCE[tag]}' + (f'#L{line}' if line else '')
    return out


def source_link(tag, text=None):
    """A link to the file with the service's endpoints, at the commit that ran."""
    return f'[{text or SOURCE[tag].split("/")[-1]}]({BLOB}/src/{tag}/{SOURCE[tag]})'


def dir_link(tag, text='directory'):
    return f'[{text}]({TREE}/src/{tag})'


def test_code(scenario):
    """The sentence that links a test type to the code that ran it."""
    script, sql, sql_file = TEST_CODE[scenario]
    return (f'**The code that ran:** the load script [{script}]({BLOB}/src/_k6/scripts/{script}), '
            f'the PostgreSQL function in [{sql}]({BLOB}/src/_postgres/{sql}) '
            f'(for the NpgsqlRest SQL file services: [{sql_file}]({BLOB}/src/_sql_files/{sql_file})), '
            f'and each service\'s own source, linked from [Every Service, One Scorecard]({BASE}/services#the-code-that-ran).')


def geomean(values):
    values = [v for v in values if v and v > 0]
    return math.exp(sum(math.log(v) for v in values) / len(values)) if values else None


def fmt(v, digits=0):
    if v is None:
        return '—'
    return f'{v:,.{digits}f}'


def pct(ratio, digits=0):
    """A ratio as a signed percentage change: 1.08 -> +8%."""
    if ratio is None:
        return '—'
    v = (ratio - 1) * 100
    return f'{v:+.{digits}f}%'.replace('-', '−')


def limit_flag(r):
    """'k' / 'p' when the load generator / PostgreSQL was at its CPU limit and the service was not."""
    at = r['atLimit'] or ''
    if r['invalid']:
        return 'x'
    if 'service' in at:
        return ''
    if 'k6' in at:
        return 'k'
    if 'postgres' in at:
        return 'p'
    return ''


def chart(rows, value='rps', unit='req/s', title='', digits=0, lower=False, flags=True, top=None, note=None, plain=False):
    """A <BenchChart> for result rows (already ordered), or for (tag, value) pairs."""
    data = []
    for r in rows[:top] if top else rows:
        if isinstance(r, tuple):
            tag, v = r[0], r[1]
            data.append([name(tag), round(v, max(digits, 2)), family(tag)])
        else:
            v = r.get(value)
            item = [name(r['tag']), round(v, max(digits, 2)) if v is not None else 0, family(r['tag'])]
            flag = limit_flag(r) if flags else ('x' if r['invalid'] else '')
            if flag:
                item.append(flag)
            data.append(item)
    attrs = [f":rows='{json.dumps(data, ensure_ascii=False, separators=(',', ':'))}'"]
    if unit:
        attrs.append(f'unit="{unit}"')
    if title:
        attrs.append(f'title="{title}"')
    if digits:
        attrs.append(f':digits="{digits}"')
    if lower:
        attrs.append(':lower="true"')
    if note is None and value == 'rps' and unit == 'req/s':
        note = 'Each bar is how many requests that service answered per second in this test.'
    if note:
        attrs.append(f'note="{note}"')
    if plain:
        attrs.append(':plain="true"')
    return '<BenchChart ' + ' '.join(attrs) + ' />'


PARAM = {   # scenario -> (index of the size parameter in a combo, its name in words, its unit)
    'perf-test': (2, 'Rows in the response', 'rows'),
    'post': (2, 'Rows in the response', 'rows'),
    'nested': (3, 'Levels of nesting', 'levels'),
    'large': (4, 'Size of the response', 'KB'),
}


def explorer(R, scenario):
    """A <BenchExplorer> with every test of a scenario: the reader picks users, size and what to look at."""
    index, label, unit = PARAM.get(scenario, (None, '', ''))
    tests = []
    for c in R.combos(scenario):
        rows = []
        for r in R.ranked(c):
            rows.append([name(r['tag']), family(r['tag']), limit_flag(r), round(r['rps'] or 0), round(r['latencyP99'] or 0, 1),
                         round(r['svcMemPeakMb'] or 0), round(r['rpsPerCore'] or 0)])
        tests.append({'u': c[1], 'p': c[index] if index is not None else None, 'rows': rows})
    ref = R.reference(scenario)
    attrs = [f":tests='{json.dumps(tests, ensure_ascii=False, separators=(',', ':'))}'", f':users="{ref[1]}"', f'code-for="{SCENARIOS[scenario][1]}"', f'id="{SCENARIOS[scenario][0][:2] + scenario[-3:].replace("-", "")}"']
    if index is not None:
        attrs += [f'param="{label}"', f'param-unit="{unit}"', f':size="{ref[index]}"']
    return '<BenchExplorer ' + ' '.join(attrs) + ' />'


def _params_attr():
    params = {SCENARIOS[s][1]: [label, unit] for s, (_, label, unit) in PARAM.items()}
    return f":params='{json.dumps(params, separators=(',', ':'))}'"


def _values(r):
    return [round(r['rps'] or 0), round(r['latencyP99'] or 0, 1), round(r['svcMemPeakMb'] or 0), round(r['rpsPerCore'] or 0)]


def compare(R, pairs, series, start='perf-test', id='c'):
    """A <BenchCompare>: pairs is [(label, old tag, new tag)], series the two names (old first).
    Every test of every kind is in it; the reader picks."""
    tests = []
    for s in SCENARIO_ORDER:
        index = PARAM[s][0] if s in PARAM else None
        for c in R.combos(s):
            tests.append({'s': SCENARIOS[s][1], 'u': c[1], 'p': c[index] if index is not None else None,
                          'v': [[_values(R.by_combo[c][a]), _values(R.by_combo[c][b])] for _, a, b in pairs]})
    ref = R.reference(start)
    index = PARAM[start][0] if start in PARAM else None
    attrs = [f":tests='{json.dumps(tests, ensure_ascii=False, separators=(',', ':'))}'",
             f":groups='{json.dumps([label for label, _, _ in pairs], ensure_ascii=False)}'",
             f":series='{json.dumps(list(series))}'", _params_attr(),
             f":names='{json.dumps([[name(a), name(b)] for _, a, b in pairs], ensure_ascii=False, separators=(',', ':'))}'",
             f'kind="{SCENARIOS[start][1]}"', f':users="{ref[1]}"', f'id="{id}"']
    if index is not None:
        attrs.append(f':size="{ref[index]}"')
    return '<BenchCompare ' + ' '.join(attrs) + ' />'


def explorer_of(R, tags, start='perf-test', id='e'):
    """A <BenchExplorer> over every kind of test, for a hand-picked set of services."""
    tests = []
    for s in SCENARIO_ORDER:
        index = PARAM[s][0] if s in PARAM else None
        for c in R.combos(s):
            rows = [[name(r['tag']), family(r['tag']), limit_flag(r)] + _values(r) for r in R.ranked(c) if r['tag'] in tags]
            tests.append({'s': SCENARIOS[s][1], 'u': c[1], 'p': c[index] if index is not None else None, 'rows': rows})
    ref = R.reference(start)
    index = PARAM[start][0] if start in PARAM else None
    attrs = [f":tests='{json.dumps(tests, ensure_ascii=False, separators=(',', ':'))}'", _params_attr(),
             f'kind="{SCENARIOS[start][1]}"', f':users="{ref[1]}"', ':plain="true"', f'id="{id}"']
    if index is not None:
        attrs.append(f':size="{ref[index]}"')
    return '<BenchExplorer ' + ' '.join(attrs) + ' />'


def table(header, rows, align=None):
    align = align or ['l'] + ['r'] * (len(header) - 1)
    sep = {'l': ':---', 'r': '---:', 'c': ':---:'}
    out = ['| ' + ' | '.join(header) + ' |', '|' + '|'.join(sep[a] for a in align) + '|']
    for r in rows:
        out.append('| ' + ' | '.join(str(c) for c in r) + ' |')
    return '\n'.join(out)


def front(title, description, date='2026-11-28'):
    return f'''---
layout: doc
outline: [2, 3]
pageClass: bench-page
date: "{date}"
title: "{title}"
titleTemplate: NpgsqlRest
description: "{description}"
head:
  - - meta
    - property: og:image
      content: https://npgsqlrest.github.io/benchmarks-2026-11.png
  - - meta
    - property: og:type
      content: article
  - - meta
    - name: twitter:card
      content: summary_large_image
---
'''


def meta_line(*tags):
    spans = ' · '.join(f'<span class="tag">{t}</span>' for t in tags)
    return f'<p class="blog-meta">\n{spans}\n</p>\n\n' + FAIR_WARNING


# The same notice under the title of every page: most readers arrive on an inner page and never see the introduction.
FAIR_WARNING = f'''::: warning Before you trust these numbers
- **The author of NpgsqlRest runs this benchmark**, and NpgsqlRest is one of the services in it.
- **The analysis was written with AI assistance** from the raw data, then reviewed and edited.
- **Every test ran once, on one machine.** Treat differences of a few percent as a tie.
- **Everything is public so you can check it:** [the code of every service]({BASE}/services#the-code-that-ran), [the data, and everything that went wrong]({BASE}/data), and how to [run it yourself]({BASE}/data#run-it-yourself). Corrections and pull requests are welcome.
:::
'''

TRANSPARENCY = '''::: info Transparency note
The analysis in this series was generated with AI assistance from the raw benchmark dataset, then reviewed and edited. Every table and chart is produced by a script from the published data, and anyone can verify every claim: the dataset, the code that produced it, and the report generator are all in the repository. Corrections and pull requests are welcome.
:::
'''

READING = '''::: tip How to read the charts
- **A bar is requests answered per second.** Longer is faster. The fastest service is at the top.
- **A "k6 limit" or "PG limit" tag** means the load generator (k6, the tool that sends the requests) or the database ran out of CPU before the service did. That service could have gone faster than its bar shows.
- **The Highlight buttons** above keep one platform highlighted in every chart of the series.
:::'''
