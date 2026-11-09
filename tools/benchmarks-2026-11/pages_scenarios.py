"""The pages with one test type each."""
from collections import Counter, defaultdict

from bench import (BASE, BLOB, FAMILIES, JSON_AS_TEXT, READING, SCENARIOS, chart, combo_label, explorer, family, fmt, front,
                   limit_flag, meta_line, name, source_link, table, test_code)

# What each scenario does, in the words of the page. {facts} are filled from the data.
INTRO = {
    'perf-test': '''The service calls a function that returns rows with 23 columns, one for almost every PostgreSQL type an API meets: text, integers of three sizes, numeric, real and double, boolean, date, time, timestamps with and without a time zone, interval, uuid, json and jsonb, arrays, and nulls. The request carries 16 typed parameters in the query string. It is run for 1, 10, 100 and 500 rows, at 1, 50, 100 and 200 concurrent users.

This is the broadest test of the series: reading typed parameters, binding them, reading every kind of value from the database and writing it as JSON. A service that is fast here has no slow type.''',
    'minimal': '''The service calls a function that returns one row with a status text and a timestamp. There are no parameters. Almost nothing is serialized, so what is measured is everything a request costs before any real work: accepting the connection, routing, getting a database connection from the pool, one round trip to PostgreSQL, and writing a small response.

It is run at 100, 200 and 500 concurrent users. This is the scenario where the raw speed of a runtime shows most, and the one that matters least for choosing a tool, because no real endpoint does this little.''',
    'post': '''The service receives a `POST` with a JSON body (a row count and a small JSON document), passes the document to a function as `jsonb`, and returns 10 or 100 rows that each echo it back. It measures reading and parsing a request body, sending JSON to the database, and writing JSON that contains JSON.

It is run at 50, 100 and 200 concurrent users.''',
    'nested': '''The service calls a function that returns 100 rows, each with a `jsonb` column holding an object nested 1, 2 or 3 levels deep. The work is in getting JSON out of the database and into the response without damaging it or paying for it twice.

It is run at 50 and 100 concurrent users.''',
    'large': '''The service calls a function that returns one row with a text column of 100 KB or 500 KB. One response is as large as hundreds of ordinary ones, so this measures how a service moves a lot of bytes: whether it streams them to the client as they arrive from the database or builds the whole response in memory first.

It is run at 25 and 50 concurrent users. This is the scenario with the largest differences between versions of the same software, and the one where memory use tells as much as throughput (see [Resources](./resources)).''',
    'params': '''The service receives 20 parameters in the query string (texts, integers, booleans and numerics, five of each kind in turn), passes them to a function and returns a count and a checksum. The response is tiny; the work is in parsing, converting and binding twenty values.

It is run at 50, 100 and 200 concurrent users.''',
    'tables': '''Three kinds of test that read and write real tables. The other six call functions that compute their result in memory, which isolates the framework; these three are what most endpoints of a real API do. They are new in this round.

- **Row by key**: one row of a 500,000 row table, by primary key. Every request asks for a different row.
- **Page of a list**: 20 rows of one category after a given id, through an index (keyset pagination). Every request asks for a different page.
- **Insert**: one insert that returns the new row. The table is emptied before each test, so every service writes into a table of the same size.

Each is run at 50 and 200 concurrent users. Every service calls the same three functions, so the SQL that runs is the same for all. The data (54 MB with its indexes) fits in memory, as the hot data of a well-sized production database does.''',
}

SCENARIO_NOTES = {
    'perf-test': '''::: warning With 100 and 500 rows, the load generator is the limit
Every response is parsed and checked by the load generator. With 100 or 500 rows of 23 columns that costs it more than producing the response costs the service: in these tests the load generator was out of CPU on its 12 cores for most services (the **k6 limit** tag), and the fastest services end up within a few percent of each other. Services that return JSON, arrays and numbers as plain strings give the load generator less to parse, which is why Swoole leads several of these tables. Read the 1 and 10 row tests for what the services can do, and the 100 and 500 row tests as "all of these are faster than this".
:::''',
    'post': '''::: info Eight services return the JSON document as a string
Go, Gin, Django, FastAPI, Swoole, Laravel Octane, Bun and Deno return the echoed `jsonb` value as a JSON string (`"{\\"key\\": \\"value\\"}"`), not as a nested object. Their numbers are measured correctly, but they do a little less work in this scenario, and a client has to parse the value a second time. They are marked with † in the tables.
:::''',
    'nested': '''::: info Six services return the nested object as a string
Go, Gin, Django, FastAPI, Swoole and Laravel Octane return the `jsonb` column as a JSON string, not as a nested object: PostgreSQL's text is passed through instead of being written as JSON. Their numbers are measured correctly, but they do less work here than the others, which is a large part of the lead of Go and Gin in this scenario. They are marked with † in the tables.

In most of these tests the load generator was the limit (the **k6 limit** tag), which is why so many services sit at almost the same number.
:::''',
}


def dagger(tag, scenario):
    return ' †' if tag in JSON_AS_TEXT.get(scenario, ()) else ''


def best_per_family(R, c):
    """For one test: the best service of each platform, with its rank."""
    ranked = R.ranked(c)
    leader = ranked[0]['rps']
    seen = {}
    for i, r in enumerate(ranked):
        f = family(r['tag'])
        if f not in seen and not r['invalid']:
            seen[f] = (i + 1, r)
    rows = []
    for f in sorted(seen, key=lambda f: seen[f][0]):
        rank, r = seen[f]
        rows.append([f, name(r['tag']), rank, fmt(r['rps']), f"{r['rps'] / leader * 100:.0f}%", source_link(r['tag'])])
    return table(['Platform', 'Its fastest service', 'Place among the 31', 'Requests per second', 'Compared with the fastest', 'Its code'], rows, ['l', 'l', 'r', 'r', 'r', 'l'])


def detail_table(R, c, scenario):
    rows = []
    for i, r in enumerate(R.ranked(c)):
        if r['invalid']:
            rows.append([i + 1, name(r['tag']) + dagger(r['tag'], scenario), 'failed', '—', '—', '—', '—', '—', '—'])
            continue
        cores = r['svcCpuAvg'] / 100 if r['svcCpuAvg'] is not None else None
        limit = {'k': 'k6', 'p': 'PostgreSQL', '': ''}[limit_flag(r)]
        if 'service' in (r['atLimit'] or ''):
            limit = 'service'
        rows.append([i + 1, name(r['tag']) + dagger(r['tag'], scenario), fmt(r['rps']), fmt(r['latencyMed'], 2), fmt(r['latencyP99'], 1),
                     fmt(cores, 2), fmt(r['rpsPerCore']), fmt(r['svcMemPeakMb']),
                     f"{r['dbTimeShare'] * 100:.0f}%" if r['dbTimeShare'] is not None else '—', limit or '—'])
    return table(['#', 'Service', 'Requests/s', 'Median ms', 'p99 ms', 'CPU cores used', 'Requests/s per core', 'Peak memory MB',
                  'Time in PostgreSQL', 'Out of CPU'], rows, ['r', 'l', 'r', 'r', 'r', 'r', 'r', 'r', 'r', 'l'])


def matrix(R, combos, scenario, sort_combo):
    """Requests per second of every service in several tests: one column per test."""
    order = [r['tag'] for r in R.ranked(sort_combo)]
    best = {c: R.ranked(c)[0]['rps'] for c in combos}
    rows = []
    for tag in order:
        cells = []
        for c in combos:
            r = R.by_combo[c][tag]
            if r['invalid']:
                cells.append('failed')
                continue
            flag = limit_flag(r)
            text = fmt(r['rps'])
            if r['rps'] == best[c]:
                text = f'**{text}**'
            cells.append(text + ('ᵏ' if flag == 'k' else 'ᵖ' if flag == 'p' else ''))
        rows.append([name(tag) + dagger(tag, scenario)] + cells)
    return table(['Service'] + [combo_label(c) for c in combos], rows)


MATRIX_LEGEND = '**Bold** is the best of the column. ᵏ the load generator was out of CPU in that test and the service was not; ᵖ the same for PostgreSQL.'


def limits_sentence(R, combos):
    counts = Counter()
    for c in combos:
        for r in R.by_combo[c].values():
            at = r['atLimit'] or ''
            counts['service' if 'service' in at else 'k6' if 'k6' in at else 'postgres' if at else 'nothing'] += 1
    total = sum(counts.values())
    parts = [f"the service was out of CPU in **{counts['service']}**",
             f"the load generator in **{counts['k6']}**",
             f"PostgreSQL in **{counts['postgres']}**",
             f"and nothing in **{counts['nothing']}**"]
    return (f"Of the {total} tests on this page, " + ', '.join(parts) + ' (in those, the concurrency level or latency set the pace). '
            'A throughput number says how much a service can carry only where the service itself was out of CPU.')


def leader_sentence(R, c):
    ranked = [r for r in R.ranked(c) if not r['invalid']]
    a, b = ranked[0], ranked[1]
    gap = (a['rps'] / b['rps'] - 1) * 100
    within = sum(1 for r in ranked if r['rps'] >= 0.9 * a['rps'])
    return (f"At {combo_label(c, long=True)}, **{name(a['tag'])}** is first with {fmt(a['rps'])} requests per second, "
            f"{gap:.1f}% ahead of {name(b['tag'])}. {within} of the 31 services are within 10% of the leader, and the slowest does "
            f"{fmt(ranked[-1]['rps'])}.")


def scenario_section(R, scenario, chart_combos, heading_level='##', matrices=None):
    """Charts, the per-platform table, the detail table and the matrix of one scenario."""
    h = heading_level
    ref = R.reference(scenario)
    combos = R.combos(scenario)
    out = []
    out.append(f'{h} Compare the services\n')
    choices = 'the number of users' + (' and the size' if scenario in ('perf-test', 'post', 'nested', 'large') else '')
    out.append(f'**Pick a test with the buttons.** Choose {choices}, and what to look at: requests per second, how slow the slowest requests are, memory, or requests per CPU core. The chart starts on the main test of this kind ({combo_label(ref)}), which the summary tables of the series use.\n')
    out.append(explorer(R, scenario) + '\n')
    out.append(leader_sentence(R, ref) + '\n')
    out.append(f'{h}# The best of each platform\n')
    out.append(f'The fastest service of every platform in the main test ({combo_label(ref)}). "Compared with the fastest" is its requests per second as a percentage of the service in first place.\n')
    out.append(best_per_family(R, ref) + '\n')
    out.append(f'{h}# Every measurement of the main test\n')
    out.append('::: details Latency, CPU, memory and time in PostgreSQL for all 31 services\n')
    out.append(detail_table(R, ref, scenario) + '\n')
    out.append('"CPU cores used" is the average CPU of the service during the test (it may use 4). "Time in PostgreSQL" is the share of an average request that PostgreSQL spent executing the statement.\n')
    out.append(':::\n')
    out.append(f'{h} All tests of this kind\n')
    out.append('Requests per second of every service in every test of this kind. Each column is one test; a higher number is better.\n')
    for title, group in (matrices or [(None, combos)]):
        if title:
            out.append(f'**{title}**\n')
        out.append(matrix(R, group, scenario, ref if ref in group else group[-1]) + '\n')
    out.append(MATRIX_LEGEND + (' † returns JSON columns as a string.' if scenario in JSON_AS_TEXT else '') + '\n')
    return '\n'.join(out)


def nav(prev, nxt):
    parts = []
    if prev:
        parts.append(f'**Previous:** [← {prev[0]}]({BASE}/{prev[1]})')
    if nxt:
        parts.append(f'**Next:** [{nxt[0]} →]({BASE}/{nxt[1]})')
    return '\n---\n\n' + ' · '.join(parts) + '\n'


def page(R, scenario, takeaways, prev, nxt):
    slug, short, long_title = SCENARIOS[scenario]
    combos = R.combos(scenario)
    if scenario == 'perf-test':
        chart_combos = [c for c in combos if c[1] == 100]
        matrices = [(f'{n} row' + ('' if n == 1 else 's'), [c for c in combos if c[2] == n]) for n in (1, 10, 100, 500)]
    elif scenario == 'post':
        chart_combos = [c for c in combos if c[1] in (50, 200)]
        matrices = None
    elif scenario == 'nested':
        chart_combos = [c for c in combos if c[1] == 50]
        matrices = None
    else:
        chart_combos = combos
        matrices = None
    out = [front(f'{long_title} — Benchmark, November 2026',
                 f'{short}: all 31 services ranked in the November 2026 PostgreSQL REST API benchmark, with latency, CPU, memory and time in PostgreSQL.'),
           f'# {long_title}\n', meta_line('Benchmark', 'November 2026', short), '<BenchFilter />\n',
           '## What this test does\n', INTRO[scenario] + '\n',
           test_code(scenario) + '\n', READING + '\n']
    if scenario in SCENARIO_NOTES:
        out.append(SCENARIO_NOTES[scenario] + '\n')
    out.append('## What the numbers say\n')
    out.append(takeaways + '\n')
    out.append(limits_sentence(R, combos) + '\n')
    out.append(scenario_section(R, scenario, chart_combos, matrices=matrices))
    out.append(nav(prev, nxt))
    return slug, '\n'.join(out)


def tables_page(R, takeaways, prev, nxt):
    out = [front('Tables: Lookups, List Pages and Inserts — Benchmark, November 2026',
                 'Three kinds of test on real tables: a row by primary key, a page of a list and an insert. All 31 services ranked, November 2026.'),
           '# Tables: Lookups, List Pages and Inserts\n', meta_line('Benchmark', 'November 2026', 'Tables'), '<BenchFilter />\n',
           '## What these tests do\n', INTRO['tables'] + '\n',
           f'**The code that ran:** the functions and the table in [tables.sql]({BLOB}/src/_postgres/tables.sql), the load script [lib/table.js]({BLOB}/src/_k6/scripts/lib/table.js), the statements of the NpgsqlRest SQL file services in [_sql_files]({BLOB}/src/_sql_files), and each service\'s own source, linked from [Every Service, One Scorecard]({BASE}/services#the-code-that-ran).\n',
           READING + '\n',
           '## What the numbers say\n', takeaways + '\n']
    all_combos = [c for s in ('table-get', 'table-list', 'table-insert') for c in R.combos(s)]
    out.append(limits_sentence(R, all_combos) + '\n')
    titles = {'table-get': 'One row by primary key', 'table-list': 'One page of a list (20 rows)', 'table-insert': 'An insert that returns the row'}
    for s in ('table-get', 'table-list', 'table-insert'):
        out.append(f'## {titles[s]}\n')
        out.append(scenario_section(R, s, R.combos(s), heading_level='###'))
    out.append(nav(prev, nxt))
    return 'tables', '\n'.join(out)
