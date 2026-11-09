"""The introduction of the series, and the page about the data and the method."""
from bench import (BASE, BLOB, DATA, FAMILIES, REPO, SCENARIO_ORDER, SCENARIOS, SERVICES, STAMP, TRANSPARENCY, TREE,
                   combo_label, family, fmt, front, meta_line, name, source_link, table)
from pages_scenarios import nav
from pages_summary import leaderboard, leaderboard_chart, limit_counts


def lineup(R):
    rows = []
    for f in FAMILIES:
        tags = [t for t in SERVICES if family(t) == f and t in R.tags]
        rows.append([f'**{f}**', ', '.join(source_link(t, name(t)) for t in tags), ', '.join(dict.fromkeys(SERVICES[t][3] for t in tags))])
    return table(['Platform', 'Services (each name links to its code)', 'How the API is made'], rows, ['l', 'l', 'l'])


def index(R, order, prev, nxt):
    ranked, score, medals = leaderboard(R)
    lim = limit_counts(R)
    total = len(R.rows)
    env = R.env['host']
    hours = 60.7
    rerun = (R.meta.get('reruns') or [{}])[0].get('tests', 0)
    corrected = (R.meta.get('reruns') or [{}, {}])[1].get('tests', 0) if len(R.meta.get('reruns') or []) > 1 else 0
    missed = sum(1 for r in R.rows if r['exitCode'] == '99')
    out = [front(f'PostgreSQL REST API Benchmark, November 2026: 31 Services, {total:,} Tests',
                 f'The November 2026 PostgreSQL REST API benchmark: 31 services in 11 platform groups, 9 kinds of test, {total:,} tests on a 48-core server. Method, fairness and where to find your platform.'),
           '# PostgreSQL REST API Benchmark, November 2026\n',
           meta_line('Benchmark', 'Performance', 'Series Introduction', 'November 2026'),
           f'''**Which is the fastest way to put PostgreSQL behind HTTP?** 31 services, {total:,} tests, {hours:.0f} hours of measurement on one 48-core server. Here is the result; everything else in this series explains it.
''',
           '<BenchFilter />\n',
           leaderboard_chart(R) + '\n',
           '**Find your platform:** ' + ' · '.join(f'[{f}]({BASE}/services#{a})' for f, a in (('NpgsqlRest', 'npgsqlrest'), ('.NET', 'net'), ('Go', 'go'), ('Rust', 'rust'), ('Java', 'java'), ('Node.js', 'node-js'), ('Bun and Deno', 'bun-and-deno'), ('Python', 'python'), ('PHP', 'php'), ('PostgREST', 'postgrest'), ('GraphQL', 'graphql'))) + f' · or [compare any two services]({BASE}/compare).\n',
           f'''Every service did the same job in every test: take an HTTP request, call a PostgreSQL function, return JSON. Click a name in the chart to see its code.

## What is in this series

The 31 services are hand-written APIs in Go, Rust, .NET, Java, Node.js, Bun, Deno, Python and PHP, and four tools that generate the API from the database (NpgsqlRest, PostgREST, Hasura, PostGraphile). The series measures how many requests each one answers, how long the slow ones take, how much memory and CPU it uses, how long it takes to start, and how much code it needs.

- **[Overall results]({BASE}/overall)**: the leaderboard, efficiency, memory, and what limited the tests.
- **[Find your platform]({BASE}/services)**: every service on one page, grouped by platform, with its rank in every test type.
- **Test types**: [data types]({BASE}/data-types), [minimal request]({BASE}/minimal), [POST body]({BASE}/post-body), [nested JSON]({BASE}/nested-json), [large payload]({BASE}/large-payload), [many parameters]({BASE}/many-parameters), [tables]({BASE}/tables).
- **[Resources]({BASE}/resources)**: memory under load and idle, CPU per request, startup time, image size, time in PostgreSQL.
- **[.NET 10 and .NET 11]({BASE}/dotnet)**: what the new runtime changes, and EF Core against Dapper against plain Npgsql.
- **[NpgsqlRest]({BASE}/npgsqlrest)**: version 4.1 against 3.21, AOT against JIT, and against PostgREST, Hasura and PostGraphile.
- **[Compare any two]({BASE}/compare)**: pick two services and see them side by side in every test.
- **[Data and method]({BASE}/data)**: the dataset, how to run it yourself, this round against July, and everything that went wrong, in one place.

On every page with charts there is a row of **Highlight** buttons. Choose your platform once and its bars stay highlighted in every chart of the series. The address of the page changes with what you choose in a chart, so you can copy it and send somebody exactly what you see.
''']

    out.append('## The result in one paragraph\n')
    npg = [t for t in ranked if family(t) == 'NpgsqlRest' and '4.1' in name(t)]
    out.append(f'''**{name(ranked[0])} and {name(ranked[1])} are the fastest**, at {score[ranked[0]]:.0f}% and {score[ranked[1]]:.0f}% of the best possible score. Behind them is a close group: Bun, Deno, NpgsqlRest 4.1, the two Rust services, Swoole, and .NET with plain Npgsql or Dapper, all between 70% and 85%. **NpgsqlRest 4.1 is in that group without any endpoint code**: its API is generated from PostgreSQL functions or SQL files, and its four variants score {min(score[t] for t in npg):.0f}% to {max(score[t] for t in npg):.0f}%. The other tools that generate an API are far behind: PostgREST {score['postgrest-v16.6']:.0f}%, Hasura {score['hasura-v2.50.10']:.0f}%, PostGraphile {score['postgraphile-v5.2.1']:.0f}%. Django and Laravel Octane are last. .NET 11 needs clearly less CPU than .NET 10 for requests that return rows, and is a little slower on tiny ones.

The percentages are a **speed score**: in every test the fastest service counts as 100%, and a service's score is how close it came to that, averaged over all 44 tests. [The full picture]({BASE}/overall).
''')

    out.append('## What was tested\n')
    out.append('''Every service does the same job: **accept an HTTP request, call a PostgreSQL function, return the result as JSON.** All services call the same functions in the same database, so what differs between them is the service: its runtime, its framework, its database driver, and how it turns rows into a response.

Nine test types, each at several load levels and sizes, 44 tests per service:
''')
    rows = []
    what = {
        'perf-test': 'Rows with 23 columns of every common PostgreSQL type, 16 typed parameters. 1, 10, 100 and 500 rows.',
        'minimal': 'One tiny row, no parameters: the cost of a request before any work.',
        'post': 'A JSON body in, rows that echo it out.',
        'nested': '100 rows with a JSON object nested 1 to 3 levels deep.',
        'large': 'One response of 100 KB or 500 KB.',
        'params': 'Twenty typed parameters in the query string.',
        'table-get': 'One row by primary key from a table of 500,000 rows.',
        'table-list': 'A page of 20 rows through an index.',
        'table-insert': 'An insert that returns the new row.',
    }
    for s in SCENARIO_ORDER:
        combos = R.combos(s)
        users = sorted({c[1] for c in combos})
        rows.append([f'[{SCENARIOS[s][1]}]({BASE}/{SCENARIOS[s][0]})', what[s], ', '.join(str(u) for u in users), len(combos)])
    out.append(table(['Kind of test', 'What the service does', 'Users at the same time', 'Tests'], rows, ['l', 'l', 'l', 'r']) + '\n')
    out.append('The first six use functions that compute their result in memory, which keeps the database\'s part constant and isolates the service. The three table tests are new in this round: they read and write real tables, which is what most endpoints of a real API do.\n')

    out.append('### The 31 services\n')
    out.append(lineup(R) + '\n')
    out.append(f'''**Every name above links to the code that ran.** Each service is in its own directory in the [repository]({TREE}/src), with a Dockerfile, at the version named. The whole source of a hand-written service is one file of 100 to 400 lines; for the generated APIs it is a configuration file of 12 to 86 lines ([the counts]({BASE}/overall#code-you-write)). Read them, compare them, and if one is set up unfairly or could be written better, open a pull request: the next round runs whatever is in the repository. The [scorecard page]({BASE}/services#the-code-that-ran) lists all of them in one table, and [anyone can run the round]({BASE}/data#run-it-yourself).

Three groups in this lineup are worth a word:

- **Generated APIs.** NpgsqlRest, PostgREST, Hasura and PostGraphile need no endpoint code. They are compared with each other and with the hand-written services on equal terms: the same functions, the same requests.
- **GraphQL.** Hasura and PostGraphile answer the same nine operations over GraphQL, as a `POST` with a query document and variables. It is the same data, asked for the way those products are used.
- **Pairs.** .NET 10 and .NET 11 run the same source code. NpgsqlRest 3.21 and 4.1 are the previous and the current version. Go and Gin, Actix-web and Axum, Express, Fastify and NestJS, Bun and Deno, Swoole and Laravel Octane share a language and a driver, so each pair shows what the framework costs.
''')

    out.append('## How it was tested\n')
    out.append(f'''**One server, three roles, separate cores.** A Hetzner CCX63 with {env['cpus']} dedicated vCPUs ({env['cpuModel']}) and 192 GB of memory, {env['os']}, PostgreSQL {R.env['postgres']}, k6 2.4.0. Each role is pinned to its own cores:

| Role | CPU cores |
|:---|---:|
| PostgreSQL | 16 |
| The load generator (k6) | 12 |
| The service under test | 4 |
| Operating system, Docker, the resource collector | 16 |

The service gets 4 cores, as in the previous round. PostgreSQL and the load generator get far more than they got then (2 each), for a reason: a benchmark measures whichever part runs out first. With 2 cores, the database ran out before the service in almost every test of July. The aim of this split is that the service is the part that runs out.

**One service at a time.** The 31 services are all started, and all but the one under test are paused. Each test is: a 10-second warm-up of the same test that is not measured, a 10-second ramp to the target number of concurrent users, a hold of 60 seconds (30 in the minimal scenario), and a 30-second pause. {total:,} tests took {hours:.1f} hours.

**The same resources for every service.** About 100 database connections per service (Laravel Octane has one per worker, which is how it works). Services that run one process per CPU core run 4. No service has a cache in front of it.

**Everything is measured, every second.** CPU and memory of the service, of PostgreSQL and of the load generator, from the kernel's own counters. PostgreSQL counts the statements of each test and the time it spent on them. Each service's startup time, idle memory and image size were measured before the first test.

**For every test, the report says what was out of CPU.** The service was in {lim['service']} of {total:,} tests, the load generator in {lim['k6']}, PostgreSQL in {lim['postgres']}, and nothing in {lim['nothing']}. A throughput number says how much a service can carry only in the first group. The charts mark results where the load generator or PostgreSQL was the limit and the service was not. [More on this]({BASE}/overall#what-limited-the-tests).
''')

    out.append('## What to keep in mind\n')
    out.append(f'''A benchmark is a measurement of one setup. These are the things about this one that a careful reader should know. They are also listed, with the evidence, on the [data and method]({BASE}/data) page.

- **The author of NpgsqlRest runs this benchmark.** That is a conflict of interest, and the answer to it is that the code of every service, the test scripts, the raw data of every test and the script that produced these pages are public. If a service is set up badly, a pull request fixes it for the next round.
- **{rerun} of the {total:,} tests were run twice.** During the first run PostgreSQL ran out of connection slots: the limit was set for the 20 services of the previous round, and 31 services hold more connections than that. The tests that ran while connections were being refused were repeated on the same server with a higher limit, and the repeated results are the ones used. The original results are in the dataset.
- **The load generator was the limit in {lim['k6'] * 100 // total}% of the tests.** Even with 12 cores, parsing and checking large responses costs k6 more than producing them costs a fast service. Those results are marked, and they understate the fastest services.
- **Eight services return JSON columns as strings** in two scenarios ([POST body]({BASE}/post-body), [nested JSON]({BASE}/nested-json)), which is less work than returning nested JSON. They did the same in July. It is left as it was and marked in the tables ([issue 9](https://github.com/NpgsqlRest/pg_function_load_tests/issues/9)).
- **Two services were set up wrongly in the first run and were corrected.** PostgREST had 10 database connections instead of 100, and the Swoole service answered four requests at a time. Both were fixed, and all {corrected} of their tests were run again on a second server of the same type; two unchanged services ran with them and came out within 2% of their first numbers. The pages show the corrected results ([what happened]({BASE}/data#two-services-were-corrected-and-run-again)).
- **The two Rust services build their SQL as text** instead of preparing statements with parameters. A Rust service written for speed would prepare them ([issue 10](https://github.com/NpgsqlRest/pg_function_load_tests/issues/10)).
- **Every test ran once.** There is no measure of run-to-run noise; treat differences of a few percent as a tie.
- **Latency is measured in a closed loop**: a slow service is sent fewer requests. Compare latency between services with similar throughput.
- **{missed} tests missed their latency objective**, and in none did more than 1% of the requests fail.
''')

    out.append('## The series\n')
    out.append('\n'.join(f'- [{title}]({BASE}/{slug})' for title, slug in order if slug) + '\n')
    out.append(f'''**Source and data:** [the benchmark repository, branch {STAMP}]({TREE}) · [the report generated with the round]({BLOB}/src/_k6/results/{STAMP}/report.md) · [the dataset]({DATA})

**Earlier rounds:** [July 2026](/blog/benchmarks-2026-07/) · [January 2026](/blog/postgresql-rest-api-benchmark-2026) · [2025](/blog/postgresql-rest-api-benchmark-2025)
''')
    out.append(nav(prev, nxt))
    return '', '\n'.join(out)


def data(R, prev, nxt, july=''):
    rerun2 = (R.meta.get('reruns') or [{}, {}])[1] if len(R.meta.get('reruns') or []) > 1 else {}
    # how much the correction changed each of the two services: new requests per second / first run's
    import json as _json
    import os as _os
    from bench import geomean
    gain = {}
    old = [r for r in _json.load(open(_os.path.join(R.dir, 'superseded', 'results.json'))) if r.get('supersededBy') == rerun2.get('stamp')]
    for tag in {r['tag'] for r in old}:
        ratios = []
        for r in (x for x in old if x['tag'] == tag):
            new = R.by_combo[(r['scenario'], r['vus'], r.get('records'), r.get('depth'), r.get('sizeKb'))][tag]
            if r['rps'] and new['rps'] and not (r.get('failed') or 0) > 0.01 * r['requests']:
                ratios.append(new['rps'] / r['rps'])
        gain[tag] = (geomean(ratios), max(ratios))
    g_pg, g_sw = gain.get('postgrest-v16.6', (1, 1)), gain.get('swoole-php-app-v6.2.6', (1, 1))
    total = len(R.rows)
    rerun = (R.meta.get('reruns') or [{}])[0]
    env = R.env
    out = [front('Data and Method — PostgreSQL REST API Benchmark, November 2026',
                 'The dataset of the November 2026 benchmark, what every file and column is, how to reproduce the round, and every disclosure in one place.'),
           '# Data and Method\n', meta_line('Benchmark', 'November 2026', 'Data and Method'),
           f'''Every number in this series can be traced to a file. This page says where the files are, what is in them, how to run the round yourself, how this round relates to the one in July, and lists everything that went wrong or is less than ideal about it.

## The dataset

Everything is in the [benchmark repository]({REPO}), on the branch named after the round: [`{STAMP}`]({TREE}). The branch is the code that ran, with the results added: the round ran from commit `{env['gitCommit'][:7]}`, and PostgREST and Swoole were repeated from commit `0454094`, which holds their corrections.

| File | What it is |
|:---|:---|
| [`results_extended.csv`]({DATA}/results_extended.csv) | **Start here.** One row per test: throughput, latency percentiles, failed requests, CPU and memory of the service, CPU of PostgreSQL and of the load generator, what was out of CPU, PostgreSQL's own statistics |
| [`report.md`]({DATA}/report.md) | The report generated with the round: every table, without commentary |
| [`results.json`]({DATA}/results.json) / `results.csv` | The results as k6 reported them, and the settings of the run |
| `*_summary.txt` | The k6 summary of each of the {total:,} tests |
| [`k6/`]({DATA}/k6) | The complete k6 output of each test as JSON: every metric, every percentile |
| [`test_log.csv`]({DATA}/test_log.csv) | Start and end time of every test, its k6 exit code and parameters, and what PostgreSQL counted during it |
| [`stats/`]({DATA}/stats) | CPU and memory of every container, one sample per second, for the whole run |
| [`stats/services.csv`]({DATA}/stats/services.csv) | Image size, startup time and idle memory of every service |
| [`stats/environment.json`]({DATA}/stats/environment.json) | The machine, the versions, the image of every container and its CPU cores |
| [`superseded/`]({DATA}/superseded) | The original results of the tests that were repeated |

### The columns of `results_extended.csv`

| Column | Meaning |
|:---|:---|
| `scenario`, `tag`, `vus`, `records`, `depth`, `sizeKb` | The test: its type, the service, concurrent users, and its size parameters |
| `requests`, `rps` | Requests in the whole test, and per second (ramp included) |
| `rpsHold` | Requests per second after the ramp, at the target number of users |
| `latencyAvg` … `latencyMax` | Response time in milliseconds: average, median, p90, p95, p99, maximum |
| `ttfbAvg`, `ttfbP99` | Time to the first byte of the response |
| `failed`, `checksPassed`, `exitCode` | Failed requests, the share of passed content checks, the k6 exit code (99: a latency objective was missed) |
| `svcCpuAvg`, `svcCpuPeak` | CPU of the service in percent of one core (400 is all four) |
| `svcMemAvgMb`, `svcMemPeakMb` | Memory of the service container |
| `pgCpuAvg`, `k6CpuAvg` | CPU of PostgreSQL (of 1,600) and of the load generator (of 1,200) |
| `atLimit` | Which of the three was at 85% or more of its CPU: `service`, `postgres`, `k6`, combinations, or empty |
| `rpsPerCore` | `rps` divided by the CPU cores the service used |
| `pgCalls`, `pgExecMs`, `pgRows`, `pgConnections` | From `pg_stat_statements`: statements executed in the test, time executing them, rows returned; and the connections the service held |
| `pgExecMsPerCall`, `dbTimeShare` | Execution time per statement, and that time as a share of the average response time |

## How the pages were made

The charts and tables of this series are written by a script from `results_extended.csv` and `stats/services.csv`. The script is in the [documentation repository](https://github.com/NpgsqlRest/npgsqlrest-docs/tree/main/tools/benchmarks-2026-11). No number was typed by hand. The definitions used:

- **Rank**: the position of a service among the 31 in one test, by requests per second.
- **Speed score**: in each test the fastest service is 100% and every other service is its requests per second as a percentage of that. A service's speed score is the average of its 44 percentages. The leaderboard and every "position of 31" are ordered by it.
- **Reference test**: the one test of each type that summary tables use ({'; '.join(f'{SCENARIOS[s][1].lower()}: {combo_label(R.reference(s))}' for s in SCENARIO_ORDER)}).
- **A change between two services or versions** ("+8%"): the geometric mean of the ratio over all tests both have.
- **Requests per CPU core**: requests per second divided by the average CPU of the service in cores.
- **Out of CPU**: average CPU at 85% or more of the cores a part may use.

## Run it yourself

The repository has a [step-by-step guide]({BLOB}/HETZNER-GUIDE.md) for renting a server and running a round, and the round runs unattended:

```bash
git clone {REPO}.git && cd pg_function_load_tests/src
docker-compose -f docker-compose.yml -f docker-compose.server-48.yml up --build --detach
./test-services.sh                      # 279 endpoints must answer
PROFILE=server ./run-benchmark.sh       # about 61 hours
```

`PROFILE=local` is a short version for a laptop, and `ONLY='^go-app|^npgsqlrest'` limits a run to some services. An analysis of the method, with what is proposed for the next round, is in [ANALYSIS.md]({BLOB}/ANALYSIS.md).

{{JULY_SECTION}}
## Everything that went wrong or is less than ideal

Three of these are open issues in the repository, where a pull request can fix them for the next round: [JSON returned as a string](https://github.com/NpgsqlRest/pg_function_load_tests/issues/9), [the Rust services and prepared statements](https://github.com/NpgsqlRest/pg_function_load_tests/issues/10), and [the load generator as the limit](https://github.com/NpgsqlRest/pg_function_load_tests/issues/11).

**PostgreSQL ran out of connection slots during the first run.** `max_connections` was 2,000, the value of the previous round with 20 services. Most services keep a pool of up to 100 connections open once they have been under load, also while paused, and 31 services exceed 2,000 together. PostgreSQL refused 4.36 million connection attempts during 367 minutes of the {60.7:.0f} hours. {rerun.get('tests', 0)} tests ran in those minutes; 56 of them had failed requests. All {rerun.get('tests', 0)} were repeated on the same server with `max_connections=5000`, and the repeated results replace the originals everywhere in this series. The originals, and the count of refusals per minute from the PostgreSQL log, are [in the dataset]({DATA}/superseded). The repeated tests ran with fewer idle connections open on PostgreSQL than the tests that were kept, which is a difference in conditions; current PostgreSQL versions handle idle connections cheaply.

**The load generator was out of CPU in {limit_counts(R)['k6']} of {total:,} tests.** k6 parses every response as JSON to check it. For large responses that costs more than producing them. In those tests the fastest services are measured lower than they are. The next round should check large responses by size only ([issue 11](https://github.com/NpgsqlRest/pg_function_load_tests/issues/11)).

**Eight services return `jsonb` as a string** in the POST body and nested JSON scenarios (Go, Gin, Django, FastAPI, Swoole and Laravel Octane in both; Bun and Deno in the first). The content checks of those scenarios fail for them, as they did in July; nothing recorded that then. Requests do not fail and the numbers are measured correctly, but those services do less work there. It was left unchanged to stay comparable with July, and should be fixed for the next round ([issue 9](https://github.com/NpgsqlRest/pg_function_load_tests/issues/9)).

**The Rust services do not use prepared statements.** They format values into the SQL text, as they have since they were added. It costs them on the PostgreSQL side ([issue 10](https://github.com/NpgsqlRest/pg_function_load_tests/issues/10)).

### Two services were corrected and run again {{#two-services-were-corrected-and-run-again}}

After the first run, two services turned out to have been held back by how they were set up in this benchmark. Both showed the same signs in the data: they were never out of CPU, and they held far fewer database connections than the others.

- **PostgREST had 10 database connections, not 100.** Its configuration file asks for 100, but the container takes its settings from environment variables and never read that file, so it ran with its default of 10. It was the same in July 2026.
- **The Swoole service answered four requests at a time.** Its database calls blocked the worker, so its 4 workers served one request each, with 4 connections ([issue 12](https://github.com/NpgsqlRest/pg_function_load_tests/issues/12), fixed). It was the same in July, where nobody noticed: the database was the ceiling for every service then, and four workers were enough to reach it.

Both were fixed ([the change](https://github.com/NpgsqlRest/pg_function_load_tests/commit/0454094)), and all {rerun2.get('tests', 0)} of their tests were run again on a second server of the same type (Hetzner CCX63, the same CPU model, kernel and Docker version). To see whether the second machine gives the same numbers as the first, two services that had not changed ran with them: **NpgsqlRest 3.21 (AOT, functions) in all 44 tests came out at 98.5% of its first results** (median 99.7%; the single-user tests were about 10% lower, the others within 1%), **and Go in 9 tests at 101.3%**. On that evidence the corrected results were put into the round as they are, without adjustment. The original results of both services are in [`superseded/`]({DATA}/superseded).

What the correction changed: on average over its 44 tests PostgREST answers {g_pg[0]:.1f} times as many requests as in the first run (up to {g_pg[1]:.1f} times in a single test), and the Swoole service {g_sw[0]:.1f} times as many (up to {g_sw[1]:.1f} times). The average is pulled down by the tests where nothing changed: those with a single user, and those where the load generator was the limit in both runs. PostgREST still does not use all its CPU in any test, now with 100 connections, so what limits it is inside PostgREST. The Swoole service is now out of CPU in most tests, like the other fast services.

**Laravel Octane has 16 workers, each with one connection**, where the other services have a pool of about 100. That is how Octane works: a worker handles one request at a time.

**Hasura calls wrapper functions.** It can expose a function only when it returns a set of a table it tracks, so for Hasura alone there are `select * from` functions around the benchmark functions. PostgreSQL inlines them.

**The server's firewall was not applied during the first run.** PostgreSQL and the service ports were reachable from the internet. The PostgreSQL log shows 115 failed logins from scanners, all with user names that do not exist in the database, and no sign of a successful one. Stray requests from scanners may have reached the services during tests; at thousands of requests per second from the load generator they cannot be seen in the results.

**One run per test.** There is no repetition and so no measure of noise. A difference of a few percent between two services is not a finding.

**Closed-loop load.** All latency numbers are from virtual users that wait for an answer before sending the next request.

**Checked data only.** The table tests use 54 MB of data that fits in memory. Reads never touch the disk.
'''
           ]
    out.append(nav(prev, nxt))
    return 'data', '\n'.join(out).replace('{JULY_SECTION}', july)
