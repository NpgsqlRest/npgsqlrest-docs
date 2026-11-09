"""Overall results, resources, and the scorecards of every service."""
import statistics
from collections import Counter, defaultdict

from bench import (BASE, BLOB, DATA, FAMILIES, READING, SCENARIO_ORDER, SCENARIOS, SERVICES, SOURCE, TREE, chart,
                   combo_label, dir_link, family, fmt, front, geomean, lines_of_code, meta_line, name, source_link, table)
from pages_scenarios import nav


def average_ranks(R):
    ranks = defaultdict(list)
    medals = defaultdict(lambda: [0, 0, 0])
    for c in R.by_combo:
        for i, r in enumerate(R.ranked(c)):
            ranks[r['tag']].append(i + 1)
            if i < 3 and not r['invalid']:
                medals[r['tag']][i] += 1
    avg = {t: statistics.mean(v) for t, v in ranks.items()}
    return avg, medals, ranks


def leaderboard(R):
    """(order, score, medals). The score of a service is its speed as a percentage of the fastest service,
    averaged over all tests: in each test the fastest service is 100%, a service half as fast is 50%, and a
    failed test is 0%. The order is by that score, best first."""
    _, medals, _ = average_ranks(R)
    pcts = defaultdict(list)
    for c, rows in R.by_combo.items():
        best = max(r['rps'] for r in rows.values() if not r['invalid'])
        for t, r in rows.items():
            pcts[t].append(0.0 if r['invalid'] else r['rps'] / best * 100)
    score = {t: statistics.mean(v) for t, v in pcts.items()}
    return sorted(score, key=lambda t: -score[t]), score, medals


def leaderboard_chart(R, plain=False):
    order, score, _ = leaderboard(R)
    n = len(R.by_combo)
    return chart([(t, score[t]) for t in order], unit='%', digits=0, plain=plain,
                 title=f'Speed score: how fast each service is, compared with the fastest (average of {n} tests)',
                 note='100% would mean: the fastest service in every test. 50% means: on average, half as fast as the fastest.')


def limit_counts(R, scenario=None):
    counts = Counter()
    for r in R.rows:
        if scenario and r['scenario'] != scenario:
            continue
        at = r['atLimit'] or ''
        counts['service' if 'service' in at else 'k6' if 'k6' in at else 'postgres' if at else 'nothing'] += 1
    return counts


def efficiency(R):
    """Geometric mean, over all tests, of requests per second per CPU core the service used."""
    per = defaultdict(list)
    for r in R.rows:
        if not r['invalid'] and r['rpsPerCore']:
            per[r['tag']].append(r['rpsPerCore'])
    return {t: geomean(v) for t, v in per.items()}


def peak_memory(R, scenario=None):
    peak = defaultdict(float)
    for r in R.rows:
        if scenario and r['scenario'] != scenario:
            continue
        if r['svcMemPeakMb'] is not None:
            peak[r['tag']] = max(peak[r['tag']], r['svcMemPeakMb'])
    return peak


def scenario_link(s):
    slug, short, _ = SCENARIOS[s]
    return f'[{short}]({BASE}/{slug})'


def overall(R, prev, nxt):
    order, score, medals = leaderboard(R)
    total_tests = len(R.rows)
    lim = limit_counts(R)
    eff = efficiency(R)
    mem = peak_memory(R)
    failed = sum(1 for r in R.rows if r['invalid'])
    missed = [r for r in R.rows if r['exitCode'] == '99']
    best_family = {}
    for t in order:
        best_family.setdefault(family(t), t)

    def pos(tag):
        return order.index(tag) + 1

    out = [front('Overall Results — PostgreSQL REST API Benchmark, November 2026',
                 'The leaderboard of the November 2026 benchmark: 31 services over 44 tests, with efficiency, memory, latency and what limited each test.'),
           '# Overall Results: 31 Services, 44 Tests Each\n', meta_line('Benchmark', 'November 2026', 'Overall Results'), '<BenchFilter />\n']

    npg = [t for t in order if family(t) == 'NpgsqlRest' and '4.1' in name(t)]
    n_tests = len(R.by_combo)
    g1, g2 = order[0], order[1]
    group = [t for t in order[2:] if score[t] >= 70]
    slow = ('postgrest-v16.6', 'hasura-v2.50.10', 'postgraphile-v5.2.1')
    out.append('## The short version\n')
    out.append(f"""- **Go is the fastest.** {name(g1)} and {name(g2)} reach {score[g1]:.0f}% and {score[g2]:.0f}% of the best possible score, and one of the two was the fastest service in {medals[g1][0] + medals[g2][0]} of the {n_tests} tests.
- **Behind Go there is a close group of {len(group)} services** between {min(score[t] for t in group):.0f}% and {max(score[t] for t in group):.0f}%: Bun, Deno, NpgsqlRest, the two Rust services, Swoole, and .NET with plain Npgsql or Dapper.
- **NpgsqlRest 4.1 is in that group with no endpoint code written.** Its four variants score {min(score[t] for t in npg):.0f}% to {max(score[t] for t in npg):.0f}% (positions {', '.join(str(pos(t)) for t in npg)} of 31). The API is generated from PostgreSQL functions or SQL files.
- **The three other generated APIs are far behind**: PostgREST {score[slow[0]]:.0f}%, Hasura {score[slow[1]]:.0f}%, PostGraphile {score[slow[2]]:.0f}%.
- **Laravel Octane and Django are last** ({score['laravel-v13.43.0-octane-app']:.0f}% and {score['django-app-v6.1.3']:.0f}%), with FastAPI at {score['fastapi-app-v0.165.0']:.0f}%.
- **No test failed.** {'In none' if failed == 0 else f'In {failed}'} of the {total_tests:,} tests did more than 1% of the requests fail.
""")

    out.append('## The leaderboard\n')
    ex = order[3]
    out.append(f"""::: tip How the score works
Every service ran the same **{n_tests} tests**. In each test, the service that answered the most requests per second gets **100%**, and every other service gets its own requests per second as a percentage of that. A service half as fast as the winner of a test gets 50% for that test.

**The score is the average of a service's {n_tests} percentages.** A service that was the fastest in every single test would score 100%.

Example: **{name(ex)}** scores **{score[ex]:.0f}%**. Averaged over all {n_tests} tests, it answered {score[ex]:.0f} requests for every 100 that the fastest service of each test answered.
:::
""")
    out.append(leaderboard_chart(R) + '\n')
    out.append(f'The score shows how far apart services are, which a plain ranking hides: positions 3 to {2 + len(group)} are all within {max(score[t] for t in group) - min(score[t] for t in group):.0f} percentage points of each other. In many tests the tool that sends the requests ran out of CPU before the fastest services did (see [what limited the tests](#what-limited-the-tests)), which pulls the fast services closer together than they really are.\n')

    out.append('### How often each service was the fastest\n')
    top = sorted(medals, key=lambda t: (-medals[t][0], -medals[t][1], -medals[t][2]))
    w = top[0]
    out.append(f"""For each of the {n_tests} tests, the 31 services are put in order by requests per second. This table counts how often each service finished first, second or third.

**How to read a row:** {name(w)} was the fastest of all 31 services in **{medals[w][0]}** of the {n_tests} tests, the second fastest in {medals[w][1]}, and the third fastest in {medals[w][2]}. So it was among the three fastest in {sum(medals[w])} of {n_tests} tests.
""")
    rows = [[name(t), medals[t][0], medals[t][1], medals[t][2], f'{sum(medals[t])} of {n_tests}'] for t in top if sum(medals[t])]
    out.append(table(['Service', 'Was the fastest in … tests', 'Was second in … tests', 'Was third in … tests', 'Among the three fastest'], rows) + '\n')
    out.append(f"Services that are not listed were never among the three fastest. Swoole's {medals['swoole-php-app-v6.2.6'][0]} first places are all in the [data types]({BASE}/data-types) tests, most of them with 100 or 500 rows, where the load generator is the limit; that page explains why those say little.\n")
    out.append(f'''::: info Two services were corrected and run again
In the first run, **PostgREST** and **Swoole** were held back by how they were set up in this benchmark, not by what they can do: PostgREST had 10 database connections where the others had 100, and the Swoole service answered only four requests at a time. Both were corrected and all their tests were run again on a second server of the same type. The numbers on these pages are the corrected ones. [What happened, and how the two runs were checked against each other]({BASE}/data#two-services-were-corrected-and-run-again).
:::
''')
    out.append('### The best of each platform\n')
    out.append('For each platform, its service with the highest speed score, and where its other services are.\n')
    rows = []
    for f in sorted(best_family, key=lambda f: -score[best_family[f]]):
        t = best_family[f]
        others = [name(x) + f' ({pos(x)})' for x in order if family(x) == f and x != t]
        rows.append([f, name(t), f'{pos(t)} of 31', f'{score[t]:.0f}%', ', '.join(others) if others else '—'])
    out.append(table(['Platform', 'Its fastest service', 'Position', 'Speed score', 'Its other services (position)'], rows, ['l', 'l', 'r', 'r', 'l']) + '\n')
    out.append(f'Every service, with its position in each kind of test, is in [Every Service, One Scorecard]({BASE}/services).\n')

    out.append('## Who is first, by test type\n')
    rows = []
    for s in SCENARIO_ORDER:
        ref = R.reference(s)
        ranked = R.ranked(ref)
        gen = next(r for r in ranked if SERVICES[r['tag']][3].startswith('generated'))
        rows.append([scenario_link(s), combo_label(ref), name(ranked[0]['tag']), fmt(ranked[0]['rps']), name(ranked[1]['tag']), name(ranked[2]['tag']),
                     f"{name(gen['tag'])} ({ranked.index(gen) + 1})"])
    out.append(table(['Kind of test', 'Its main test', 'Fastest', 'Requests/s', 'Second', 'Third', 'Fastest generated API (its place)'], rows, ['l', 'l', 'l', 'r', 'l', 'l', 'l']) + '\n')
    out.append('"Generated API" is a service where no endpoint code is written: NpgsqlRest, PostgREST, Hasura and PostGraphile.\n')

    out.append('## What limited the tests\n')
    out.append(f'''CPU was measured every second for the service, for PostgreSQL and for the load generator, each on its own cores (4, 16 and 12). A part is counted as "out of CPU" in a test when its average was at least 85% of what it may use.

A throughput number is a statement about a service only when the service was the part that ran out. Where the load generator ran out first, the number is a floor: the service could have done more. The charts in this series mark those results.
''')
    rows = []
    for s in SCENARIO_ORDER:
        c = limit_counts(R, s)
        n = sum(c.values())
        rows.append([scenario_link(s), n, c['service'], c['k6'], c['postgres'], c['nothing']])
    rows.append(['**All**', f'**{total_tests:,}**', f"**{lim['service']}**", f"**{lim['k6']}**", f"**{lim['postgres']}**", f"**{lim['nothing']}**"])
    out.append(table(['Test type', 'Tests', 'Service out of CPU', 'Load generator', 'PostgreSQL', 'Nothing'], rows) + '\n')
    out.append(f'''In the previous round (July 2026, on 8 cores) the service was the part out of CPU in 18 of 760 tests. Giving PostgreSQL and the load generator far more cores than the service raised that to {lim['service']} of {total_tests:,}. The load generator is still the limit in {lim['k6'] * 100 // total_tests}% of the tests, mostly where responses are large to parse ([data types]({BASE}/data-types) with 100 and 500 rows, [nested JSON]({BASE}/nested-json), [POST body]({BASE}/post-body)).
''')

    out.append('## Efficiency: requests per CPU core\n')
    out.append('Throughput divided by the CPU the service actually used, as a geometric mean over all tests. It is not capped by the load generator the way throughput is: a service that is held back uses less CPU too. This is the cost of a request, and for a hosted service, the size of the bill.\n')
    eff_order = sorted(eff, key=lambda t: -eff[t])
    out.append(chart([(t, eff[t]) for t in eff_order], unit='req/s per core', title='Requests per second for each CPU core the service used (average of all tests)', note='How much work a service gets out of one CPU core. A service with twice the number needs half the processor for the same traffic.') + '\n')

    out.append('## Memory\n')
    out.append('The highest memory of each service container in any of its 44 tests. Lower is better.\n')
    mem_order = sorted(mem, key=mem.get)
    out.append(chart([(t, mem[t]) for t in mem_order], unit='MB', lower=True, title='The most memory each service used in any test', note='Megabytes of memory at the worst moment of all 44 tests.') + '\n')
    out.append(f'Memory per scenario, idle memory, startup time and image size are on the [Resources]({BASE}/resources) page.\n')

    loc = lines_of_code(R)
    total_loc = {t: loc[t][0] + loc[t][1] for t in loc}
    loc_order = sorted(loc, key=lambda t: (total_loc[t], loc[t][0]))
    out.append('## Code you write\n')
    out.append(f'''Speed is one cost of an API; the code somebody has to write, review and keep working is another. This counts the non-blank lines a person wrote for the nine endpoints of each service: its own code and configuration, plus the SQL it needs. For most services the SQL is the {loc['go-app-v1.27'][1]} lines of PostgreSQL functions that everyone calls. The NpgsqlRest SQL file services need no functions: their endpoints are {loc['npgsqlrest-file-aot-v4.1.0'][1]} lines of plain `.sql` files. Dockerfiles, package manifests and the table definitions are not counted; they are the same kind of thing for all.
''')
    out.append(chart([(t, total_loc[t]) for t in loc_order], unit='lines', lower=True, title='Lines somebody had to write for the nine endpoints', note='The service\'s own code and configuration plus the SQL it needs, in non-blank lines.') + '\n')
    rows = [[name(t), loc[t][0], f'{loc[t][1]} ({loc[t][2]})', f'**{total_loc[t]}**', order.index(t) + 1, source_link(t)] for t in loc_order]
    out.append('::: details The count for every service, with its position in the leaderboard\n')
    out.append(table(['Service', 'Own code and configuration', 'SQL', 'Total', 'Position of 31', 'Its code'], rows, ['l', 'r', 'r', 'r', 'r', 'l']) + '\n')
    out.append(':::\n')
    hand = [t for t in loc if SERVICES[t][3].startswith('hand-written')]
    out.append(f'''- **The generated APIs need 12 to {max(loc[t][0] for t in loc if not SERVICES[t][3].startswith('hand-written'))} lines of their own**, all of it configuration. A hand-written service needs {min(loc[t][0] for t in hand)} to {max(loc[t][0] for t in hand)} lines of code for the same nine endpoints.
- **NpgsqlRest with SQL files is the least to write in total**: {total_loc['npgsqlrest-file-aot-v4.1.0']} lines, because the statement is the endpoint and there is no function around it.
- **The fastest services are the longest.** Go ({loc['go-app-v1.27'][0]} lines), Gin and the two Rust services are at the top of the leaderboard and at the bottom of this chart: every type conversion and every row mapping is written out by hand. NpgsqlRest is the one group that is near the top of both.
- **Fewer lines is also fewer tokens.** Code that an AI assistant has to read, write and keep consistent is priced by its length, and a nine-endpoint API that is 21 lines of configuration leaves little to get wrong.
''')

    out.append('## Latency objectives\n')
    out.append(f'''Every test has an objective for the 99th percentile of the response time: 100 ms in the minimal scenario, 500 ms with many parameters, 5 s for large payloads and 1 s in the others. **{total_tests - len(missed)} of {total_tests:,} tests met it.** The {len(missed)} that did not:
''')
    rows = [[name(r['tag']), SCENARIOS[r['scenario']][1], combo_label((r['scenario'], r['vus'], r['records'], r['depth'], r['sizeKb'])), fmt(r['latencyP99'])]
            for r in sorted(missed, key=lambda r: (name(r['tag']), r['scenario'], r['vus']))]
    out.append(table(['Service', 'Test type', 'Test', 'p99 (ms)'], rows, ['l', 'l', 'l', 'r']) + '\n')
    out.append('All tests are closed-loop: a virtual user sends its next request when the previous one is answered. A slow service is therefore sent fewer requests, and its latency looks better than it would under the load a fast service handled. Compare latency between services with similar throughput.\n')

    out.append('## How to read all of this\n')
    out.append(f'''- **Positions hide distances; the score shows them.** Many services in the middle of the leaderboard are within a few percentage points of each other.
- **Marked results are floors.** Where a chart says **k6 limit**, the service was faster than the tool measuring it.
- **This is one machine and one database design.** Every service calls the same PostgreSQL functions on a 48-core server, with 4 cores for the service. Other hardware and other workloads move the numbers.
- **Some services do less work in two scenarios.** Eight of them return JSON columns as strings; see [POST body]({BASE}/post-body) and [nested JSON]({BASE}/nested-json).
- **Everything is in the open.** The [dataset]({DATA}) has every measurement of every test.
''')
    out.append(nav(prev, nxt))
    return 'overall', '\n'.join(out)


def resources(R, prev, nxt):
    eff = efficiency(R)
    mem = peak_memory(R)
    fp = R.footprint
    out = [front('Resources: Memory, CPU, Startup and Size — Benchmark, November 2026',
                 'What each of the 31 services costs to run: memory under load and idle, CPU per request, startup time, image size and time in PostgreSQL.'),
           '# Resources: Memory, CPU, Startup and Size\n', meta_line('Benchmark', 'November 2026', 'Resources'), '<BenchFilter />\n',
           '''Throughput says how much a service can do. This page is about what it takes: the memory it holds, the CPU a request costs, how long it takes to start, and how large it is to ship. For a service that runs in a container and is billed by memory and CPU, these numbers decide more than the top of a throughput chart.

Memory and CPU were sampled once a second for every container, during the tests of that service only. Memory is what `docker stats` reports: the container's memory without the file cache the kernel can drop. In all charts on this page **lower is better**, except the last one.
''']

    out.append('## Memory under load\n')
    out.append('The highest memory of the service container in any of its 44 tests.\n')
    out.append(chart([(t, mem[t]) for t in sorted(mem, key=mem.get)], unit='MB', lower=True, title='The most memory each service used in any test', note='Megabytes of memory at the worst moment of all 44 tests.') + '\n')

    out.append('### Peak memory by test type\n')
    out.append('The highest memory during the tests of each type, in MB. This is where it shows which kind of request makes a service grow.\n')
    per = {s: peak_memory(R, s) for s in SCENARIO_ORDER}
    rows = []
    for t in sorted(mem, key=mem.get):
        rows.append([name(t)] + [fmt(per[s].get(t)) for s in SCENARIO_ORDER] + [f'**{fmt(mem[t])}**'])
    out.append(table(['Service'] + [SCENARIOS[s][1] for s in SCENARIO_ORDER] + ['Highest'], rows) + '\n')

    out.append('## Memory when idle\n')
    out.append('Each service was restarted before the tests and its memory read ten seconds after its first answer, before any load. This is what it costs to keep a service that is doing nothing.\n')
    idle = {t: fp[t]['idleMemMb'] for t in fp if t in SERVICES and fp[t]['idleMemMb'] is not None}
    out.append(chart([(t, idle[t]) for t in sorted(idle, key=idle.get)], unit='MB', digits=1, lower=True, title='Memory when idle', note='Megabytes the service holds ten seconds after it started, before it has served any load.') + '\n')
    out.append('Services that start one process or several workers per CPU core (the Node.js ones, PostGraphile, Laravel Octane, Django, FastAPI) hold that memory once per worker; here each service has 4 cores.\n')

    out.append('## Time to the first answer\n')
    out.append('From restarting the container to the first correct response, polled every 20 ms. It matters for scaling out quickly, for deployments, and for platforms that start a service on demand.\n')
    start = {t: fp[t]['startupMs'] for t in fp if t in SERVICES and fp[t]['startupMs'] is not None}
    out.append(chart([(t, start[t]) for t in sorted(start, key=start.get)], unit='ms', lower=True, title='Time to the first answer', note='Milliseconds from starting the service until it answers its first request correctly. 1,000 ms is one second.') + '\n')

    out.append('## Image size\n')
    image = {t: fp[t]['imageMb'] for t in fp if t in SERVICES and fp[t]['imageMb'] is not None}
    out.append(chart([(t, image[t]) for t in sorted(image, key=image.get)], unit='MB', lower=True, title='Size of the container image', note='Megabytes to download and store in order to run the service.') + '\n')
    out.append('The NpgsqlRest and PostgREST images are the published ones; the others are built from the Dockerfile in each service directory.\n')

    out.append('## CPU: requests per core\n')
    out.append('Requests per second for each CPU core the service used, as a geometric mean over all 44 tests. **Higher is better.** Unlike throughput, this is not capped when the load generator is the limit.\n')
    out.append(chart([(t, eff[t]) for t in sorted(eff, key=lambda t: -eff[t])], unit='req/s per core', title='Requests per second for each CPU core the service used', note='How much work a service gets out of one CPU core, averaged over all 44 tests.') + '\n')

    out.append('## Time in PostgreSQL\n')
    out.append('''PostgreSQL counted every statement and the time it spent executing it, per test (`pg_stat_statements`, reset before each test). Dividing that time by the average response time gives the share of a request that was the database's work. The rest is the service, the driver, and the network between the containers.

The table shows that share for the reference test of each type. Where it is low, the service is the cost; where it is high, there is little left for a framework to win or lose.
''')
    rows = []
    order = sorted(mem, key=lambda t: (FAMILIES.index(family(t)), name(t)))
    for t in order:
        cells = []
        for s in SCENARIO_ORDER:
            r = R.by_combo[R.reference(s)][t]
            cells.append(f"{r['dbTimeShare'] * 100:.0f}%" if r['dbTimeShare'] is not None and not r['invalid'] else '—')
        rows.append([name(t)] + cells)
    out.append(table(['Service'] + [SCENARIOS[s][1] for s in SCENARIO_ORDER], rows) + '\n')
    out.append('Planning time is not included, and a service that sends statements without preparing them makes PostgreSQL plan each one. The numbers are comparable between services in the same column, less so between columns.\n')
    out.append(nav(prev, nxt))
    return 'resources', '\n'.join(out)


def services(R, prev, nxt):
    order, score, medals = leaderboard(R)
    mem = peak_memory(R)
    eff = efficiency(R)
    fp = R.footprint
    loc = lines_of_code(R)
    anchors = {'NpgsqlRest': 'npgsqlrest', '.NET': 'net', 'Go': 'go', 'Rust': 'rust', 'Java': 'java', 'Node.js': 'node-js',
               'Bun & Deno': 'bun-and-deno', 'Python': 'python', 'PHP': 'php', 'PostgREST': 'postgrest', 'GraphQL': 'graphql'}
    titles = {'.NET': '.NET', 'Bun & Deno': 'Bun and Deno', 'GraphQL': 'GraphQL'}
    out = [front('Every Service, One Scorecard — Benchmark, November 2026',
                 'Find your platform: the rank of each of the 31 services in every kind of test, with requests per second, memory, startup time and how it is built.'),
           '# Every Service, One Scorecard\n', meta_line('Benchmark', 'November 2026', 'By Platform'),
           'Find your platform and see where its services stand in every kind of test.\n',
           '''::: tip How to read the tables
- **Speed score**: how fast a service is compared with the fastest one, averaged over all 44 tests. 100% would be the fastest in every test. [How it is calculated]({BASE}/overall#the-leaderboard).
- **Position**: its place among all 31 services by that score. 1 is the fastest overall.
- **Want two services side by side?** Use [Compare Any Two]({BASE}/compare).
:::
'''.replace('{BASE}', BASE),
           '**Jump to:** ' + ' · '.join(f'[{titles.get(f, f)}](#{anchors[f]})' for f in FAMILIES) + '\n']
    n_tests = len(R.by_combo)
    for f in FAMILIES:
        tags = [t for t in order if family(t) == f]
        out.append(f'## {titles.get(f, f)} {{#{anchors[f]}}}\n')
        best = tags[0]
        out.append(f"{len(tags)} service{'s' if len(tags) > 1 else ''}. The fastest is **{name(best)}**, at position **{order.index(best) + 1} of 31** with a speed score of {score[best]:.0f}%.\n")
        out.append(chart([(t, score[t]) for t in tags], unit='%', digits=0, plain=True, title=f'Speed score of the {titles.get(f, f)} services',
                         note='How fast each one is compared with the fastest service of all 31, averaged over all 44 tests. 100% would be the fastest in every test.') + '\n')
        rows = []
        for t in tags:
            rows.append([name(t), f'{order.index(t) + 1} of 31', f'{score[t]:.0f}%', f'{medals[t][0]} of {n_tests}', SERVICES[t][2], SERVICES[t][3], source_link(t)])
        out.append(table(['Service', 'Position', 'Speed score', 'Tests where it was the fastest', 'Runs on', 'How the API is made', 'Its code'], rows, ['l', 'r', 'r', 'r', 'l', 'l', 'l']) + '\n')
        if f in ('PHP', 'PostgREST'):
            who = 'The Swoole service' if f == 'PHP' else 'PostgREST'
            out.append(f'**{who} was corrected and run again** after the first run, where its setup held it back. These are the corrected numbers. [What happened]({BASE}/data#two-services-were-corrected-and-run-again).\n')
        out.append('::: details Its place in each kind of test, requests per second, and what it costs to run\n')
        out.append('**Place among the 31 services in each kind of test** (1 is the fastest; at the main test of each kind)\n')
        rows = [[name(t)] + [R.rank_of(t, R.reference(s)) for s in SCENARIO_ORDER] for t in tags]
        out.append(table(['Service'] + [scenario_link(s) for s in SCENARIO_ORDER], rows) + '\n')
        out.append('**Requests per second** (at the main test of each kind)\n')
        rows = [[name(t)] + [fmt(R.by_combo[R.reference(s)][t]['rps']) for s in SCENARIO_ORDER] for t in tags]
        out.append(table(['Service'] + [SCENARIOS[s][1] for s in SCENARIO_ORDER], rows) + '\n')
        out.append('**What it costs to run**\n')
        rows = [[name(t), fmt(mem[t]), fmt(fp[t]['idleMemMb'], 1), fmt(fp[t]['startupMs']), fmt(fp[t]['imageMb']), fmt(eff[t]), f'{loc[t][0]} + {loc[t][1]}'] for t in tags]
        out.append(table(['Service', 'Most memory used MB', 'Memory when idle MB', 'First answer after ms', 'Image MB', 'Requests/s per CPU core', 'Lines: own + SQL'], rows) + '\n')
        out.append(':::\n')
    out.append('## The code that ran {#the-code-that-ran}\n')
    out.append(f'''Every link below goes to the file as it was when the round ran (branch `{TREE.rsplit("/", 1)[-1]}` of the benchmark repository). For a hand-written service, the first link is the one file with all nine endpoints; read two of them side by side to see what each platform asks of you for the same job. For a generated API it is the configuration, because there is no endpoint code.

If you think a service is set up unfairly or could be written better, that file is where to show it: pull requests are welcome, and the next round will run whatever is in the repository.
''')
    rows = []
    for t in sorted(order, key=lambda t: (FAMILIES.index(family(t)), name(t))):
        rows.append([name(t), family(t), source_link(t, SOURCE[t]), dir_link(t, 'Dockerfile and the rest')])
    out.append(table(['Service', 'Platform', 'The endpoints', 'Everything else'], rows, ['l', 'l', 'l', 'l']) + '\n')
    out.append(f'''**What all of them call:** the functions in [init.sql]({BLOB}/src/_postgres/init.sql) and [tables.sql]({BLOB}/src/_postgres/tables.sql). **What calls them:** the k6 scripts in [_k6/scripts]({TREE}/src/_k6/scripts). **How they are wired together:** [docker-compose.yml]({BLOB}/src/docker-compose.yml) and the CPU layout in [docker-compose.server-48.yml]({BLOB}/src/docker-compose.server-48.yml). **How to run it yourself:** [Data and Method]({BASE}/data#run-it-yourself).
''')
    out.append(f'"Lines: own + SQL" is the non-blank lines of the service\'s own code and configuration, plus the SQL it needs; see [Code you write]({BASE}/overall#code-you-write).\n')
    out.append('The reference tests: ' + '; '.join(f'{SCENARIOS[s][1].lower()}: {combo_label(R.reference(s))}' for s in SCENARIO_ORDER) + '.\n')
    out.append(nav(prev, nxt))
    return 'services', '\n'.join(out)
