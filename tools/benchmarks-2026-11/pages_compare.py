"""The comparison pages: .NET 10 against .NET 11, NpgsqlRest, and this round against July."""
import json
import re
import subprocess
from collections import defaultdict

from bench import (BASE, BLOB, FAMILIES, SCENARIO_ORDER, SCENARIOS, SERVICES, chart, combo_label, compare, explorer_of, fmt, front, geomean,
                   lines_of_code, meta_line, name, pct, source_link, table)
from pages_scenarios import nav
from pages_summary import efficiency, leaderboard, peak_memory

KEYS = ('rps', 'rpsPerCore', 'svcMemPeakMb', 'latencyP99')


def pair(R, a, b, scenario=None):
    """b against a: geometric mean of the ratios over the tests both have. Returns {key: ratio}, n."""
    ratios = defaultdict(list)
    n = 0
    for c, rows in R.by_combo.items():
        if scenario and c[0] != scenario:
            continue
        ra, rb = rows.get(a), rows.get(b)
        if not ra or not rb or ra['invalid'] or rb['invalid']:
            continue
        n += 1
        for k in KEYS:
            if ra[k] and rb[k]:
                ratios[k].append(rb[k] / ra[k])
    return {k: geomean(v) for k, v in ratios.items()}, n


def pair_row(R, label, a, b):
    p, n = pair(R, a, b)
    return [label, pct(p['rps'], 1), pct(p['rpsPerCore']), pct(p['svcMemPeakMb']), pct(p['latencyP99'])]


PAIR_HEADER = ['', 'Requests/s', 'Requests/s per CPU core', 'Peak memory', 'p99 latency']


def by_scenario(R, pairs, key='rps', digits=0):
    """One row per test type, one column per (label, a, b): the change of b against a."""
    rows = []
    for s in SCENARIO_ORDER:
        rows.append([f'[{SCENARIOS[s][1]}]({BASE}/{SCENARIOS[s][0]})'] + [pct(pair(R, a, b, s)[0].get(key), digits) for _, a, b in pairs])
    rows.append(['**All 44 tests**'] + [f'**{pct(pair(R, a, b)[0].get(key), digits)}**' for _, a, b in pairs])
    return table(['Test type'] + [label for label, _, _ in pairs], rows)


def subset_chart(R, c, tags, title):
    rows = [r for r in R.ranked(c) if r['tag'] in tags]
    return chart(rows, title=title, plain=True)


def dotnet(R, prev, nxt):
    N = {v: (f'net10-minapi-{v}-jit', f'net11-minapi-{v}-jit') for v in ('npgsql', 'dapper', 'ef')}
    label = {'npgsql': 'Plain Npgsql', 'dapper': 'Dapper', 'ef': 'EF Core'}
    styles = ('npgsql', 'dapper', 'ef')
    six = [t for v in styles for t in N[v]]
    mem, eff, fp = peak_memory(R), efficiency(R), R.footprint
    order, score, _ = leaderboard(R)
    loc = lines_of_code(R)
    p_all = {v: pair(R, *N[v])[0] for v in N}
    heavy = ('perf-test', 'post', 'nested')      # rows to serialize; the load generator was mostly the limit
    light = ('minimal', 'params', 'table-get', 'table-list')   # small requests; the service was the limit

    def mean_change(style, scenarios, key):
        return geomean([pair(R, *N[style], s)[0][key] for s in scenarios])

    n11 = {v: N[v][1] for v in N}
    d_vs_n, _ = pair(R, n11['npgsql'], n11['dapper'])
    e_vs_n, _ = pair(R, n11['npgsql'], n11['ef'])
    cpu_saved = pct(1 / mean_change('npgsql', heavy, 'rpsPerCore')).lstrip('−')
    fewer = pct(mean_change('npgsql', light, 'rps')).lstrip('−')

    out = [front('.NET 10 and .NET 11: EF Core, Dapper, Plain Npgsql — Benchmark, November 2026',
                 '.NET 10 against .NET 11 on the same code, and EF Core against Dapper against plain Npgsql, in the November 2026 PostgreSQL REST API benchmark. Interactive charts for every test.'),
           '# .NET 10 and .NET 11: EF Core, Dapper, Plain Npgsql\n', meta_line('Benchmark', 'November 2026', '.NET'),
           f"""This page is about six services, all ASP.NET Core Minimal APIs written by hand. It answers two questions:

1. **Is .NET 11 faster than .NET 10?** The same code runs on both.
2. **Which way of talking to PostgreSQL should you use:** EF Core, Dapper, or the plain Npgsql driver?

::: tip The answers, in short
- **.NET 11 against .NET 10:** it depends on the request. Requests that return rows need about **{cpu_saved} less CPU** on .NET 11. Very small requests are about **{fewer} slower**. Memory is the same.
- **Dapper against plain Npgsql:** practically the same speed ({pct(d_vs_n['rps'], 0)}), for about half the code.
- **EF Core against plain Npgsql:** about **{pct(e_vs_n['rps']).lstrip('−')} fewer requests per second** and {pct(e_vs_n['svcMemPeakMb']).lstrip('+')} more memory.
:::

## What is compared

| | Runs on .NET 10 | Runs on .NET 11 | How it reads from PostgreSQL | Lines of C# |
|:---|:---|:---|:---|---:|
| **Plain Npgsql** | {source_link(N['npgsql'][0], 'code')} | {source_link(N['npgsql'][1], 'code')} | A command with parameters and a data reader, every column read by hand | {loc[N['npgsql'][1]][0]} |
| **Dapper** | {source_link(N['dapper'][0], 'code')} | {source_link(N['dapper'][1], 'code')} | `QueryAsync<T>`: Dapper maps the rows to objects | {loc[N['dapper'][1]][0]} |
| **EF Core** | {source_link(N['ef'][0], 'code')} | {source_link(N['ef'][1], 'code')} | `SqlQuery<T>` over a `DbContext` | {loc[N['ef'][1]][0]} |

In each row, the .NET 10 and the .NET 11 service are **the same source file**. For plain Npgsql and Dapper they also use the same library versions (Npgsql 11.0.0, Dapper 2.1.100), so the runtime is the only difference. The EF Core services use the EF Core of their own platform (10.0.4 and 11.0.0). All six are ordinary JIT builds with 4 CPU cores each.
"""]

    out.append('## Question 1: is .NET 11 faster than .NET 10? {#net-11-against-net-10}\n')
    out.append('**Pick a test and compare.** For each of the three styles, the grey bar is .NET 10 and the purple bar is .NET 11. The label on the right says, in plain words, how .NET 11 did.\n')
    out.append(compare(R, [(label[v], *N[v]) for v in styles], ('.NET 10', '.NET 11')) + '\n')
    out.append(f"""Things worth trying in the chart above:

- **Data types, 100 users, then "Requests per CPU core".** Throughput is the same, but .NET 11 gets about a third more requests out of each core. In these tests the tool sending the requests was the limit, so throughput could not rise; .NET 11 simply used less processor for the same work.
- **Minimal request, or Many parameters, with "Requests per second".** Here nothing held the services back, and .NET 11 is slower with plain Npgsql and Dapper.
- **"Memory" in any test.** The two runtimes are within a few percent.

### The averages

The change from .NET 10 to .NET 11 over all 44 tests. A plus is good for the first two columns; a minus is good for the last two.
""")
    out.append(table(PAIR_HEADER, [pair_row(R, label[v], *N[v]) for v in styles]) + '\n')
    out.append(f"""**What this means:**

- **If your endpoints return rows, .NET 11 saves CPU.** In the data types, POST body and nested JSON tests, plain Npgsql needed {cpu_saved} less CPU per request and Dapper {pct(1 / mean_change('dapper', heavy, 'rpsPerCore')).lstrip('−')} less.
- **If your endpoints are tiny, .NET 11 is a little slower.** In the minimal, many parameters and table read tests, it handled {fewer} fewer requests with plain Npgsql and {pct(mean_change('dapper', light, 'rps')).lstrip('−')} fewer with Dapper. Every test ran once, so a few percent could be chance, but the same result in four different kinds of test and in both styles is unlikely to be.
- **EF Core gained a little everywhere** ({pct(p_all['ef']['rps'], 1)} requests per second, {pct(p_all['ef']['rpsPerCore'])} per core). It also has a newer EF Core version, so that is not the runtime alone.
""")
    out.append('::: details The same numbers for each kind of test\n')
    out.append('**Requests per second, .NET 11 against .NET 10**\n')
    out.append(by_scenario(R, [(label[v], *N[v]) for v in styles], digits=1) + '\n')
    out.append('**Requests per second per CPU core, .NET 11 against .NET 10**\n')
    out.append(by_scenario(R, [(label[v], *N[v]) for v in styles], key='rpsPerCore') + '\n')
    out.append(':::\n')

    out.append('## Question 2: EF Core, Dapper or plain Npgsql? {#ef-core-dapper-or-plain-npgsql}\n')
    out.append('**Pick a test.** All six services in one chart, fastest first. Choose the kind of test, the number of users, and what to look at.\n')
    out.append(explorer_of(R, set(six)) + '\n')
    out.append('### The averages\n')
    out.append('Dapper and EF Core against plain Npgsql, both on .NET 11, over all 44 tests. Plain Npgsql is the baseline: 0% would mean "the same".\n')
    out.append(table(PAIR_HEADER, [pair_row(R, 'Dapper', n11['npgsql'], n11['dapper']), pair_row(R, 'EF Core', n11['npgsql'], n11['ef'])]) + '\n')
    out.append(f"""**What this means:**

- **Dapper costs almost nothing.** It is {pct(d_vs_n['rps'], 1)} in requests per second against reading every column by hand, and the code is {loc[n11['dapper']][0]} lines instead of {loc[n11['npgsql']][0]}.
- **EF Core costs about a third of the throughput**: {pct(e_vs_n['rps'])} in requests per second and {pct(e_vs_n['svcMemPeakMb'])} in memory. The gap is smallest when the response is large (the database does most of the work) and largest for small requests, where EF Core's own work per query is most of the request.
- **The shortest code is the slowest, the longest is the fastest**, and Dapper is the middle that gives up almost no speed.
""")
    out.append('::: details Dapper and EF Core against plain Npgsql, for each kind of test\n')
    out.append(by_scenario(R, [('Dapper', n11['npgsql'], n11['dapper']), ('EF Core', n11['npgsql'], n11['ef'])]) + '\n')
    out.append(':::\n')

    out.append('## What the six cost to run\n')
    out.append('"Position" is the place on the [leaderboard](' + BASE + '/overall#the-leaderboard) of all 31 services, and the speed score is explained there.\n')
    rows = [[name(t), f'{order.index(t) + 1} of 31', f'{score[t]:.0f}%', fmt(mem[t]), fmt(fp[t]['idleMemMb'], 1), fmt(fp[t]['startupMs']), fmt(fp[t]['imageMb']), fmt(eff[t])] for t in six]
    out.append(table(['Service', 'Position', 'Speed score', 'Most memory used MB', 'Memory when idle MB', 'First answer after ms', 'Image MB', 'Requests/s per CPU core'], rows) + '\n')
    out.append(f"""## Not on this page

- **NpgsqlRest** also runs on .NET, but it generates its API instead of having it written by hand. How it compares with these six is on [its own page]({BASE}/npgsqlrest#against-code-written-by-hand).
- **Every other platform** is on the [leaderboard]({BASE}/overall) and in the [scorecards]({BASE}/services#net).
- **Native AOT** builds of these services were not tested in this round.
""")
    out.append(nav(prev, nxt))
    return 'dotnet', '\n'.join(out)


def npgsqlrest(R, prev, nxt):
    V = {'routine-aot': 'AOT, functions', 'routine-jit': 'JIT, functions', 'file-aot': 'AOT, SQL files', 'file-jit': 'JIT, SQL files'}
    old = {v: f'npgsqlrest-{v}-v3.21.0' for v in V}
    new = {v: f'npgsqlrest-{v}-v4.1.0' for v in V}
    A41 = new['routine-aot']
    PGRST, HAS, PGL = 'postgrest-v16.6', 'hasura-v2.50.10', 'postgraphile-v5.2.1'
    mem, eff, fp = peak_memory(R), efficiency(R), R.footprint
    order, score, medals = leaderboard(R)
    p = {v: pair(R, old[v], new[v])[0] for v in V}
    large = R.reference('large')
    ref = R.reference('perf-test')

    out = [front('NpgsqlRest 4.1 Against 3.21, PostgREST and Hand-Written Code — Benchmark, November 2026',
                 'NpgsqlRest 4.1 against 3.21 in 44 tests: less CPU, less memory, streaming of large responses. AOT against JIT, functions against SQL files, and against PostgREST, Hasura and PostGraphile.'),
           '# NpgsqlRest 4.1 Against 3.21, PostgREST and Hand-Written Code\n', meta_line('Benchmark', 'November 2026', 'NpgsqlRest'),
           f'''This benchmark is run by the author of NpgsqlRest, which is one reason everything about it is public. Eight of the 31 services are NpgsqlRest: two versions (3.21.0 from July, and 4.1.0), two builds (native AOT and JIT) and two ways to define endpoints (PostgreSQL functions, and plain SQL files).

Between the two versions, the path a request takes was rebuilt: responses are written straight into the HTTP response as rows arrive, the request context and the routine go to PostgreSQL in one round trip, pooled connections are reset only when an endpoint needs it, and the runtime moved from .NET 10 to .NET 11 with Npgsql 11. The 3.21.0 services run the same images as in July, so they are also this round's controls.

''']

    pg_all = pair(R, PGRST, A41)[0]
    out.append(f"""This page answers four questions:

1. **Is version 4.1 better than 3.21?**
2. **AOT or JIT build?**
3. **Endpoints as functions or as SQL files?**
4. **How does it compare** with PostgREST, Hasura and PostGraphile, and with code written by hand?

::: tip The answers, in short
- **4.1 against 3.21:** a request needs {pct(1 / p['routine-aot']['rpsPerCore']).lstrip('−')} to {pct(1 / p['routine-jit']['rpsPerCore']).lstrip('−')} less CPU and the service uses {pct(max(p[v]['svcMemPeakMb'] for v in V)).lstrip('−')} to {pct(min(p[v]['svcMemPeakMb'] for v in V)).lstrip('−')} less memory. Large responses are about twice as fast; other requests are about as fast as before.
- **AOT or JIT:** JIT is about 5% faster under constant load. AOT starts four times sooner and uses about 40% less memory.
- **Functions or SQL files:** the same speed. Choose by how you like to work.
- **Against the others:** about {pg_all['rps']:.1f} times the requests of PostgREST, about {pair(R, HAS, A41)[0]['rps']:.0f} times those of Hasura and PostGraphile, and level with .NET code written by hand.
:::

## What is compared

Eight NpgsqlRest services, from three choices:

| Choice | The two options |
|:---|:---|
| **Version** | 3.21.0 (the same images as in July) and 4.1.0 |
| **Build** | AOT: a native executable, no .NET runtime needed. JIT: runs on the .NET runtime |
| **Endpoints** | PostgreSQL functions, or plain `.sql` files |

None of them has endpoint code: the service is a configuration file ({source_link(A41)}), and the endpoints are the [functions]({BLOB}/src/_postgres/init.sql) or the [SQL files]({BLOB}/src/_sql_files). Each has 4 CPU cores.
""")
    out.append('## Question 1: is 4.1 better than 3.21? {#version-4-1-against-3-21}\n')
    out.append('**Pick a test and compare.** For each of the four variants, the grey bar is version 3.21 and the purple bar is version 4.1. The label on the right says, in plain words, how 4.1 did.\n')
    out.append(compare(R, [(V[v], old[v], new[v]) for v in V], ('3.21', '4.1'), start='large') + '\n')
    out.append('''Things worth trying in the chart above:

- **Large payload** (where the chart starts): the biggest change of the release. Then switch to "Memory".
- **Data types, 100 users, "Requests per CPU core"**: the same throughput for much less processor.
- **Table insert**: the one kind of test where 4.1 is a little behind 3.21.

### The averages

The change from 3.21 to 4.1 over all 44 tests. A plus is good for the first two columns; a minus is good for the last two.
''')
    out.append(table(PAIR_HEADER, [pair_row(R, V[v], old[v], new[v]) for v in V]) + '\n')
    lo_mem, hi_mem = min(p[v]['svcMemPeakMb'] for v in V), max(p[v]['svcMemPeakMb'] for v in V)
    out.append(f'''- **A request costs a quarter to a half less CPU.** Requests per core are up {pct(p['routine-aot']['rpsPerCore'])} for the AOT builds and {pct(p['routine-jit']['rpsPerCore'])} for the JIT builds.
- **Memory is down {pct(hi_mem).lstrip('−')} to {pct(lo_mem).lstrip('−')}.**
- **Throughput is up {pct(min(p[v]['rps'] for v in V))} to {pct(max(p[v]['rps'] for v in V))} on average**, and that average hides the shape of it. Almost all of the gain is in large responses, where 4.1 is {pair(R, old['routine-jit'], new['routine-jit'], 'large')[0]['rps']:.1f} to {pair(R, old['routine-aot'], new['routine-aot'], 'large')[0]['rps']:.1f} times as fast, and in list pages for the JIT builds ({pct(pair(R, old['routine-jit'], new['routine-jit'], 'table-list')[0]['rps'])}). Elsewhere the two versions are within a few percent, which is what happens when the limit is somewhere else (see [what limited the tests]({BASE}/overall#what-limited-the-tests)).
- **Inserts are a few percent slower on 4.1**, most with the AOT builds ({pct(pair(R, old['routine-aot'], new['routine-aot'], 'table-insert')[0]['rps'])}). It is the one place where the new version is behind the old one by more than a tie.
- **Tail latency is {pct(max(p[v]['latencyP99'] for v in V)).lstrip('−')} to {pct(min(p[v]['latencyP99'] for v in V)).lstrip('−')} lower.**
''')
    out.append('::: details The same numbers for each kind of test\n')
    out.append('**Requests per second, 4.1 against 3.21**\n')
    out.append(by_scenario(R, [(V[v], old[v], new[v]) for v in V]) + '\n')
    out.append('**Requests per CPU core, 4.1 against 3.21**\n')
    out.append(by_scenario(R, [(V[v], old[v], new[v]) for v in V], key='rpsPerCore') + '\n')
    out.append(':::\n')
    out.append('### Memory, by test type\n')
    out.append('Peak memory of the container during the tests of each type, in MB: 3.21 → 4.1.\n')
    rows = []
    per = {s: peak_memory(R, s) for s in SCENARIO_ORDER}
    for s in SCENARIO_ORDER:
        rows.append([SCENARIOS[s][1]] + [f'{fmt(per[s][old[v]])} → {fmt(per[s][new[v]])}' for v in V])
    rows.append(['**Highest in any test**'] + [f'**{fmt(mem[old[v]])} → {fmt(mem[new[v]])}**' for v in V])
    out.append(table(['Test type'] + [V[v] for v in V], rows) + '\n')

    out.append('### Large responses\n')
    out.append(f'''A 100 KB response at 25 concurrent users is the single largest difference between two versions of any service in this round: {fmt(R.by_combo[large][old['routine-aot']]['rps'])} requests per second on 3.21 (AOT, functions) and {fmt(R.by_combo[large][new['routine-aot']]['rps'])} on 4.1. Version 3.21 read the whole value from PostgreSQL, built the response in memory and then sent it. Version 4.1 forwards it as it arrives.
''')
    out.append(subset_chart(R, large, set(old.values()) | set(new.values()) | {PGRST, 'net11-minapi-npgsql-jit', 'go-app-v1.27', 'rust-app-v1.100.0', 'fastify-app-v5.12.8'},
                            f'Requests per second, large payload, {combo_label(large)}: NpgsqlRest and five others') + '\n')

    out.append('## Question 2: AOT or JIT? {#aot-or-jit}\n')
    aj = {s: pair(R, new[f'{s}-jit'], new[f'{s}-aot'])[0] for s in ('routine', 'file')}
    out.append('NpgsqlRest ships as a native AOT executable and as a JIT build. The AOT build against the JIT build of the same 4.1.0, over all 44 tests:\n')
    out.append(table(PAIR_HEADER, [pair_row(R, 'AOT against JIT, functions', new['routine-jit'], new['routine-aot']),
                                   pair_row(R, 'AOT against JIT, SQL files', new['file-jit'], new['file-aot'])]) + '\n')
    rows = [[name(new[v]), fmt(fp[new[v]]['startupMs']), fmt(fp[new[v]]['idleMemMb'], 1), fmt(mem[new[v]]), fmt(fp[new[v]]['imageMb'])] for v in V]
    out.append(table(['Service', 'First answer after ms', 'Idle memory MB', 'Peak memory MB', 'Image MB'], rows) + '\n')
    out.append(f'''**JIT is faster under sustained load, AOT is smaller and starts sooner.** The JIT build has {pct(1 / aj['routine']['rps']).lstrip('+')} more throughput on average, because the JIT compiler optimizes the hot path with what it learns while running. The AOT build answers its first request about {fp[new['routine-jit']]['startupMs'] / fp[new['routine-aot']]['startupMs']:.0f} times sooner, idles on {fmt(fp[new['routine-aot']]['idleMemMb'])} MB instead of {fmt(fp[new['routine-jit']]['idleMemMb'])}, peaks lower, and its image is half the size. For a service that is scaled up and down or started on demand, AOT; for a long-running one that is always busy, JIT.
''')

    out.append('## Question 3: functions or SQL files? {#functions-or-sql-files}\n')
    fs = {b: pair(R, new[f'routine-{b}'], new[f'file-{b}'])[0] for b in ('aot', 'jit')}
    out.append('An endpoint can be a PostgreSQL function, or a `.sql` file with the statement in it. SQL files against functions on 4.1.0:\n')
    out.append(table(PAIR_HEADER, [pair_row(R, 'SQL files against functions, AOT', new['routine-aot'], new['file-aot']),
                                   pair_row(R, 'SQL files against functions, JIT', new['routine-jit'], new['file-jit'])]) + '\n')
    out.append(f'''**They are the same within a few percent** ({pct(fs['aot']['rps'], 1)} and {pct(fs['jit']['rps'], 1)} in throughput). Choose by how you want to work, not by speed. In this benchmark each SQL file holds the same statement as the body of the matching function, so this compares two ways to run the same SQL: through a function call, or directly.
''')

    out.append('## Question 4: how does it compare with the others?\n')
    out.append('### Against the other generated APIs {#against-the-other-generated-apis}\n')
    out.append('PostgREST, Hasura and PostGraphile also turn a PostgreSQL schema into an API without endpoint code. **Pick a test** to see all of them with the four NpgsqlRest 4.1 variants:\n')
    out.append(explorer_of(R, set(new.values()) | {PGRST, HAS, PGL}) + '\n')
    out.append('How many times as many requests per second NpgsqlRest 4.1 (AOT, functions) answered, for each kind of test. "2.7×" means 2.7 times as many.\n')

    def times(a, b, s=None):
        r = pair(R, a, b, s)[0].get('rps')
        return f'{r:.1f}×' if r else '—'
    rows = [[f'[{SCENARIOS[s][1]}]({BASE}/{SCENARIOS[s][0]})', times(PGRST, A41, s), times(HAS, A41, s), times(PGL, A41, s)] for s in SCENARIO_ORDER]
    rows.append(['**All 44 tests**', f'**{times(PGRST, A41)}**', f'**{times(HAS, A41)}**', f'**{times(PGL, A41)}**'])
    out.append(table(['Test type', 'PostgREST 16.6', 'Hasura 2.50', 'PostGraphile 5.2'], rows) + '\n')
    rows = [[name(t), order.index(t) + 1, fmt(mem[t]), fmt(fp[t]['idleMemMb'], 1), fmt(fp[t]['startupMs']), fmt(fp[t]['imageMb']), fmt(eff[t])] for t in (A41, PGRST, HAS, PGL)]
    out.append(table(['Service', 'Position on the leaderboard (of 31)', 'Peak memory MB', 'Idle memory MB', 'First answer after ms', 'Image MB', 'Requests/s per CPU core'], rows) + '\n')
    pm = pair(R, PGRST, A41)[0]
    out.append(f'''Two things to keep in mind when reading this:

- **PostgREST is smaller at rest.** Its image is a third of the size and it idles on {fmt(fp[PGRST]['idleMemMb'])} MB against {fmt(fp[A41]['idleMemMb'])}. Under load the two use about the same memory (the most in any test: {fmt(mem[PGRST])} MB for PostgREST, {fmt(mem[A41])} MB for NpgsqlRest).
- **PostgREST was run twice.** In the first run it had 10 database connections instead of 100, by a mistake in this benchmark's setup. These are the results with 100. [What happened]({BASE}/data#two-services-were-corrected-and-run-again).
- **Hasura and PostGraphile speak GraphQL**, which is a different protocol with different strengths: a client asks for exactly the fields it wants, in one request across several objects. In this benchmark every request is a `POST` with a query document that the server has to parse and plan before it reaches PostgreSQL, and Hasura calls wrapper functions because it cannot expose a function that returns `TABLE(...)`. It is the same data from the same functions, asked for the way each product is used.
''')

    out.append('### Against code written by hand {#against-code-written-by-hand}\n')
    rows = []
    for t, label in (('net11-minapi-npgsql-jit', '.NET 11, plain Npgsql'), ('net11-minapi-dapper-jit', '.NET 11, Dapper'), ('net11-minapi-ef-jit', '.NET 11, EF Core'),
                     ('go-app-v1.27', 'Go, net/http'), ('rust-app-v1.100.0', 'Rust, Actix-web'), ('java25-spring-boot-v4.2.0', 'Java, Spring Boot'),
                     ('fastify-app-v5.12.8', 'Node.js, Fastify'), ('bun-app-v1.4.5', 'Bun'), ('fastapi-app-v0.165.0', 'Python, FastAPI')):
        rows.append(pair_row(R, label, t, A41))
    out.append('NpgsqlRest 4.1 (AOT, functions) against services where every endpoint is written by hand, over all 44 tests:\n')
    out.append(table(['NpgsqlRest 4.1 AOT against'] + PAIR_HEADER[1:], rows) + '\n')
    go, rust = pair(R, 'go-app-v1.27', A41)[0], pair(R, 'rust-app-v1.100.0', A41)[0]
    out.append(f'''- **Level with hand-written .NET** on plain Npgsql and Dapper, with about 40% less memory. The generated API costs nothing over writing it by hand on the same platform. More on the [.NET page]({BASE}/dotnet).
- **Behind Go by {pct(go['rps']).lstrip('−')}** in throughput, with about twice the memory. Go is the leader of this round.
- **Level with the Actix-web service** in throughput ({pct(rust['rps'], 1)}), which uses {pct(1 / rust['rpsPerCore']).lstrip('+')} less CPU per request. The two Rust services in this benchmark build each SQL statement as text instead of preparing it, so a tuned Rust service would do better than these numbers.
''')
    loc = lines_of_code(R)
    out.append('### The code\n')
    rows = [[name(t), loc[t][0], f'{loc[t][1]} ({loc[t][2]})', loc[t][0] + loc[t][1], order.index(t) + 1, source_link(t)]
            for t in (new['file-aot'], A41, PGRST, PGL, HAS, 'net11-minapi-ef-jit', 'net11-minapi-dapper-jit', 'net11-minapi-npgsql-jit', 'fastify-app-v5.12.8', 'go-app-v1.27')]
    out.append('What somebody has to write for the nine endpoints of this benchmark, in non-blank lines:\n')
    out.append(table(['Service', 'Own code and configuration', 'SQL', 'Total', 'Position on the leaderboard (of 31)', 'Its code'], rows, ['l', 'r', 'r', 'r', 'r', 'l']) + '\n')
    out.append(f'''The whole NpgsqlRest service is a {loc[A41][0]}-line configuration file ({source_link(A41)}) that says where the database is and which schema to expose. The endpoints are the functions themselves, with one comment each (`HTTP GET /api/perf-test`). With SQL files there is not even a function: [each file]({BLOB}/src/_sql_files/perf-table-list.sql) is a statement with a comment on top. The same nine endpoints are {loc['net11-minapi-npgsql-jit'][0]} lines of C# with plain Npgsql and {loc['go-app-v1.27'][0]} lines of Go, in addition to the same functions. All counts: [Code you write]({BASE}/overall#code-you-write).
''')
    out.append('## All eight NpgsqlRest services\n')
    out.append('**Pick a test** to see the eight side by side.\n')
    out.append(explorer_of(R, set(old.values()) | set(new.values()), id='a') + '\n')
    rows = [[name(t), order.index(t) + 1, f'{score[t]:.0f}%', medals[t][0], fmt(eff[t]), fmt(mem[t])] for t in sorted(list(old.values()) + list(new.values()), key=order.index)]
    out.append(table(['Service', 'Position on the leaderboard (of 31)', 'Speed score', 'Tests where it was the fastest (of 44)', 'Requests/s per CPU core', 'Peak memory MB'], rows) + '\n')
    out.append(nav(prev, nxt))
    return 'npgsqlrest', '\n'.join(out)


JULY = '202607131327'
JULY_NAMES = {'rust-app': 'rust-app'}


def base_name(tag):
    if tag.startswith('npgsqlrest') or tag.startswith('net1'):
        return tag
    return tag.split('-v')[0]


def since_july(R, repo):
    raw = subprocess.run(['git', '-C', repo, 'show', f'origin/{JULY}:src/_k6/results/{JULY}/results.json'], capture_output=True, text=True, check=True).stdout
    july = json.loads(raw)['results']
    j = {}
    for r in july:
        j[(r['tag'], r['scenario'], r['vus'], r.get('records'), r.get('depth'), r.get('sizeKb'))] = r
    j_tags = sorted({r['tag'] for r in july})
    now_by_base = {base_name(t): t for t in R.tags}
    common = [(jt, now_by_base[base_name(jt)]) for jt in j_tags if base_name(jt) in now_by_base]
    controls = [(a, b) for a, b in common if a == b and a.startswith('npgsqlrest')]

    def change(jt, nt, scenario=None):
        ratios = []
        for c, rows in R.by_combo.items():
            if scenario and c[0] != scenario:
                continue
            old = j.get((jt,) + c)
            new = rows.get(nt)
            if old and new and not new['invalid'] and old['rps']:
                ratios.append(new['rps'] / old['rps'])
        return geomean(ratios), len(ratios)

    control = geomean([change(a, b)[0] for a, b in controls])

    def version(tag):
        return SERVICES[tag][0] if tag in SERVICES else tag

    out = [front('Since July: What Changed Between Two Rounds — Benchmark, November 2026',
                 'The November 2026 benchmark against July 2026: a different server, new versions of every service, and what can and cannot be compared.'),
           '# Since July: What Changed Between Two Rounds\n', meta_line('Benchmark', 'November 2026', 'Since July'),
           f'''The [previous round](/blog/benchmarks-2026-07/) ran in July 2026 with 20 services. {len(common)} of them are in this round too, almost all in a newer version. It is tempting to put the two rounds next to each other and read off who got faster. **Most of the difference between the rounds is the machine, not the software**, and this page is mainly about how to tell them apart.

## What changed in the method

| | July 2026 | November 2026 |
|:---|:---|:---|
| Server | 8 dedicated vCPUs, 32 GB | 48 dedicated vCPUs, 192 GB |
| CPU cores for PostgreSQL | 2 | 16 |
| CPU cores for the load generator | 2 | 12 |
| CPU cores for the service | 4 | 4 |
| PostgreSQL | 18 | 19 |
| Load generator | k6, latest at the time | k6 2.4.0, pinned |
| Services | 20 | 31 |
| Tests | 760 | 1,364 |
| Service was the part out of CPU | 18 of 760 tests | {sum(1 for r in R.rows if 'service' in (r['atLimit'] or ''))} of {len(R.rows):,} tests |
| Resource samples | every 3 seconds, services only | every second, with PostgREST... |

''']
    out[-1] = out[-1].replace('every second, with PostgREST... |', 'every second, for the services, PostgreSQL and the load generator |')
    out.append(f'''In July the service had 4 cores and PostgreSQL and the load generator had 2 each, so in almost every test one of those two ran out of CPU before the service did. This round gave them 16 and 12. The services have the same 4 cores as before and now get to use them.

## The controls: the same images in both rounds

Four services ran in both rounds from **exactly the same published image**: the NpgsqlRest 3.21.0 builds. Nothing about them changed, so whatever changed in their numbers is the machine and the method.
''')
    rows = []
    for a, b in controls:
        ch, n = change(a, b)
        per = [f'{change(a, b, s)[0]:.1f}×' for s in ('perf-test', 'minimal', 'post', 'nested', 'large', 'params')]
        rows.append([name(b)] + per + [f'**{ch:.1f}×**'])
    out.append(table(['Same image in both rounds', 'Data types', 'Minimal', 'POST body', 'Nested JSON', 'Large payload', 'Many parameters', 'All 38 shared tests'], rows) + '\n')
    out.append(f'''**The same software answers {control:.1f} times as many requests on this round's setup**, as the geometric mean of the four over the 38 tests both rounds have. Nothing in those services changed. That factor is the new machine and the new split of its cores: in July the database and the load generator, on 2 cores each, were what every fast service was waiting for. It is the yardstick for everything below: a service whose numbers rose by about that much did not get faster, it was let off the leash. And it is the reason no absolute number of this round should be compared with one of July.

## Every service that was in both rounds

Requests per second in November as a multiple of July, over the tests both rounds have, and that change **relative to the controls**. A relative change near zero means the service moved with the machine. The last column is the one to read.
''')
    rows = []
    for a, b in sorted(common, key=lambda p: -(change(*p)[0] or 0)):
        ch, n = change(a, b)
        if a in dict(controls):
            note = 'control'
        else:
            note = ''
        july_label = a.split('-v')[-1] if '-v' in a else '—'
        now_label = b.split('-v')[-1].split('-')[0] if '-v' in b else '—'
        if a.startswith('net10'):
            july_label, now_label = '.NET 10', '.NET 10 (libraries updated)'
        rows.append([name(b), july_label, now_label, f'{ch:.1f}×', pct(ch / control) if note != 'control' else 'control'])
    out.append(table(['Service', 'Version in July', 'Version now', 'November as a multiple of July', 'Relative to the controls'], rows, ['l', 'l', 'l', 'r', 'r']) + '\n')
    out.append(f'''How to read the relative column:

- **Near zero**: the service is as fast as it was; the machine explains its change.
- **Clearly positive**: it gained more than the machine gave. Either the new version is faster, or the service was held back more than the controls in July (a service that needs little CPU per request was limited mostly by the 2-core database then).
- **Clearly negative**: it gained less than the controls. Either the new version is slower, or, far more likely for the large negative numbers, the service was already at its own limit in July and had little to gain from a faster database and load generator. Django and FastAPI were the services that used most of their CPU in July. PostgREST and Swoole are a different case: in July both ran with a setup that held them back (10 connections; four requests at a time), which was corrected in this round, so their change is the machine and the correction together.

One run per test in each round cannot separate those explanations, and differences of a few percent mean nothing here. The page is a map of where to look, not a verdict on any release.

## What is new and has no July counterpart

- **Services:** NpgsqlRest 4.1.0 (four variants), .NET 11 (three styles), .NET 10 with plain Npgsql, Gin, NestJS, Laravel Octane, Hasura and PostGraphile.
- **Removed:** NpgsqlRest 3.4.7.
- **Kinds of test:** the three [table tests]({BASE}/tables).
- **Measurements:** CPU of PostgreSQL and of the load generator, what limited each test, time in PostgreSQL per test, throughput after the ramp, startup time, idle memory and image size.

For NpgsqlRest, the comparison that matters is inside this round, where both versions ran on the same machine in the same hours: [NpgsqlRest 4.1 against 3.21]({BASE}/npgsqlrest).
''')

    text = '\n'.join(out)
    # as a section of another page: no front matter, title or tags, and every heading one level down
    body = text[text.index('The [previous round]'):]
    body = re.sub(r'^(#+) ', lambda m: '#' + m.group(1) + ' ', body, flags=re.M)
    return '## This round and July 2026 {#since-july}\n\n' + body


def compare_page(R, prev, nxt):
    from bench import PARAM, _params_attr, _values, family
    order, score, _ = leaderboard(R)
    tests = []
    for s in SCENARIO_ORDER:
        index = PARAM[s][0] if s in PARAM else None
        ref = R.reference(s)
        for c in R.combos(s):
            if index is not None and c[index] != ref[index]:
                continue        # one size per kind of test: the size of its main test
            tests.append({'s': SCENARIOS[s][1], 'u': c[1], 'p': c[index] if index is not None else None, 'main': c == ref,
                          'v': [_values(R.by_combo[c][t]) for t in order]})
    services = [[name(t), family(t), round(score[t])] for t in order]
    attrs = [f":tests='{json.dumps(tests, ensure_ascii=False, separators=(',', ':'))}'",
             f":services='{json.dumps(services, ensure_ascii=False, separators=(',', ':'))}'", _params_attr(),
             f'first="{name("go-app-v1.27")}"', f'second="{name("npgsqlrest-routine-aot-v4.1.0")}"']
    out = [front('Compare Any Two Services — PostgreSQL REST API Benchmark, November 2026',
                 'Pick any two of the 31 services of the November 2026 benchmark and compare them side by side in every test: requests per second, slowest requests, memory and CPU.'),
           '# Compare Any Two Services\n', meta_line('Benchmark', 'November 2026', 'Compare'),
           """**Pick two services.** You see them side by side in every kind of test, with a label that says in plain words how the second did against the first. Change the number of users and what to look at with the buttons.

The address of this page changes with your choice, so you can copy it and send somebody exactly what you are looking at.
""",
           '<BenchDuel ' + ' '.join(attrs) + ' />\n',
           f"""## How to read it

- **Each row is one kind of test.** The grey bar is the first service, the coloured bar is the second.
- **The label on the right** compares the second with the first: "+25% better", "−12% worse", or "about the same" when they are within 3%.
- **"Better" depends on what you look at.** For requests per second and requests per CPU core, more is better. For the slowest requests and for memory, less is better. The label takes that into account.
- **Click a service's name ↗** next to a bar to open its code for that kind of test.
- **One run per test.** Treat a few percent as a tie.

All 31 at once: the [leaderboard]({BASE}/overall#the-leaderboard). Grouped by platform: [the scorecards]({BASE}/services).
"""]
    out.append(nav(prev, nxt))
    return 'compare', '\n'.join(out)
