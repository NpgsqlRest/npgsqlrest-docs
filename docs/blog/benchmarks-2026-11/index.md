---
layout: doc
outline: [2, 3]
pageClass: bench-page
date: "2026-11-28"
title: "PostgreSQL REST API Benchmark, November 2026: 31 Services, 1,364 Tests"
titleTemplate: NpgsqlRest
description: "The November 2026 PostgreSQL REST API benchmark: 31 services in 11 platform groups, 9 kinds of test, 1,364 tests on a 48-core server. Method, fairness and where to find your platform."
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

# PostgreSQL REST API Benchmark, November 2026

<p class="blog-meta">
<span class="tag">Benchmark</span> · <span class="tag">Performance</span> · <span class="tag">Series Introduction</span> · <span class="tag">November 2026</span>
</p>

::: warning Before you trust these numbers
- **The author of NpgsqlRest runs this benchmark**, and NpgsqlRest is one of the services in it.
- **The analysis was written with AI assistance** from the raw data, then reviewed and edited.
- **Every test ran once, on one machine.** Treat differences of a few percent as a tie.
- **Everything is public so you can check it:** [the code of every service](/blog/benchmarks-2026-11/services#the-code-that-ran), [the data, and everything that went wrong](/blog/benchmarks-2026-11/data), and how to [run it yourself](/blog/benchmarks-2026-11/data#run-it-yourself). Corrections and pull requests are welcome.
:::

**Which is the fastest way to put PostgreSQL behind HTTP?** 31 services, 1,364 tests, 61 hours of measurement on one 48-core server. Here is the result; everything else in this series explains it.

<BenchFilter />

<BenchChart :rows='[["Gin 1.12 (Go)",92.64,"Go"],["Go 1.27 · net/http",90.75,"Go"],["Bun 1.4",83.61,"Bun & Deno"],["NpgsqlRest 4.1 JIT · SQL files",82.23,"NpgsqlRest"],["Deno 2.9",82.02,"Bun & Deno"],["NpgsqlRest 4.1 JIT · functions",79.11,"NpgsqlRest"],["NpgsqlRest 3.21 JIT · SQL files",77.38,"NpgsqlRest"],[".NET 10 · plain Npgsql",77.23,".NET"],["NpgsqlRest 4.1 AOT · SQL files",77.08,"NpgsqlRest"],["Axum 0.8 (Rust)",76.32,"Rust"],[".NET 10 · Dapper",76.03,".NET"],["Actix-web 4.20 (Rust)",75.56,"Rust"],[".NET 11 · plain Npgsql",75.11,".NET"],["NpgsqlRest 4.1 AOT · functions",74.98,"NpgsqlRest"],["NpgsqlRest 3.21 JIT · functions",74.75,"NpgsqlRest"],[".NET 11 · Dapper",73.86,".NET"],["NpgsqlRest 3.21 AOT · SQL files",73.33,"NpgsqlRest"],["Swoole 6.2 (PHP)",72.85,"PHP"],["NpgsqlRest 3.21 AOT · functions",70.91,"NpgsqlRest"],["Fastify 5.12",67.3,"Node.js"],["Spring Boot 4.2 (Java 25)",60.86,"Java"],["NestJS 12.6",55.82,"Node.js"],["Express 5.3",55.62,"Node.js"],[".NET 11 · EF Core",50.25,".NET"],[".NET 10 · EF Core",49.3,".NET"],["PostgREST 16.6",33.41,"PostgREST"],["FastAPI 0.165",29.04,"Python"],["Hasura 2.50 (GraphQL)",26.36,"GraphQL"],["PostGraphile 5.2 (GraphQL)",20.21,"GraphQL"],["Laravel Octane 13.43",19.86,"PHP"],["Django 6.1",17.21,"Python"]]' unit="%" title="Speed score: how fast each service is, compared with the fastest (average of 44 tests)" note="100% would mean: the fastest service in every test. 50% means: on average, half as fast as the fastest." />

**Find your platform:** [NpgsqlRest](/blog/benchmarks-2026-11/services#npgsqlrest) · [.NET](/blog/benchmarks-2026-11/services#net) · [Go](/blog/benchmarks-2026-11/services#go) · [Rust](/blog/benchmarks-2026-11/services#rust) · [Java](/blog/benchmarks-2026-11/services#java) · [Node.js](/blog/benchmarks-2026-11/services#node-js) · [Bun and Deno](/blog/benchmarks-2026-11/services#bun-and-deno) · [Python](/blog/benchmarks-2026-11/services#python) · [PHP](/blog/benchmarks-2026-11/services#php) · [PostgREST](/blog/benchmarks-2026-11/services#postgrest) · [GraphQL](/blog/benchmarks-2026-11/services#graphql) · or [compare any two services](/blog/benchmarks-2026-11/compare).

Every service did the same job in every test: take an HTTP request, call a PostgreSQL function, return JSON. Click a name in the chart to see its code.

## What is in this series

The 31 services are hand-written APIs in Go, Rust, .NET, Java, Node.js, Bun, Deno, Python and PHP, and four tools that generate the API from the database (NpgsqlRest, PostgREST, Hasura, PostGraphile). The series measures how many requests each one answers, how long the slow ones take, how much memory and CPU it uses, how long it takes to start, and how much code it needs.

- **[Overall results](/blog/benchmarks-2026-11/overall)**: the leaderboard, efficiency, memory, and what limited the tests.
- **[Find your platform](/blog/benchmarks-2026-11/services)**: every service on one page, grouped by platform, with its rank in every kind of test.
- **Kinds of test**: [data types](/blog/benchmarks-2026-11/data-types), [minimal request](/blog/benchmarks-2026-11/minimal), [POST body](/blog/benchmarks-2026-11/post-body), [nested JSON](/blog/benchmarks-2026-11/nested-json), [large payload](/blog/benchmarks-2026-11/large-payload), [many parameters](/blog/benchmarks-2026-11/many-parameters), [tables](/blog/benchmarks-2026-11/tables).
- **[Resources](/blog/benchmarks-2026-11/resources)**: memory under load and idle, CPU per request, startup time, image size, time in PostgreSQL.
- **[.NET 10 and .NET 11](/blog/benchmarks-2026-11/dotnet)**: what the new runtime changes, and EF Core against Dapper against plain Npgsql.
- **[NpgsqlRest](/blog/benchmarks-2026-11/npgsqlrest)**: version 4.1 against 3.21, AOT against JIT, and against PostgREST, Hasura and PostGraphile.
- **[Compare any two](/blog/benchmarks-2026-11/compare)**: pick two services and see them side by side in every test.
- **[Data and method](/blog/benchmarks-2026-11/data)**: the dataset, how to run it yourself, this round against July, and everything that went wrong, in one place.

On every page with charts there is a row of **Highlight** buttons. Choose your platform once and its bars stay highlighted in every chart of the series. The address of the page changes with what you choose in a chart, so you can copy it and send somebody exactly what you see.

## The result in one paragraph

**Gin 1.12 (Go) and Go 1.27 · net/http are the fastest**, at 93% and 91% of the best possible score. Behind them is a close group: Bun, Deno, NpgsqlRest 4.1, the two Rust services, Swoole, and .NET with plain Npgsql or Dapper, all between 70% and 85%. **NpgsqlRest 4.1 is in that group without any endpoint code**: its API is generated from PostgreSQL functions or SQL files, and its four variants score 75% to 82%. The other tools that generate an API are far behind: PostgREST 33%, Hasura 26%, PostGraphile 20%. Django and Laravel Octane are last. .NET 11 needs clearly less CPU than .NET 10 for requests that return rows, and is a little slower on tiny ones.

The percentages are a **speed score**: in every test the fastest service counts as 100%, and a service's score is how close it came to that, averaged over all 44 tests. [The full picture](/blog/benchmarks-2026-11/overall).

## What was tested

Every service does the same job: **accept an HTTP request, call a PostgreSQL function, return the result as JSON.** All services call the same functions in the same database, so what differs between them is the service: its runtime, its framework, its database driver, and how it turns rows into a response.

Nine kinds of test, each at several load levels and sizes, 44 tests per service:

| Kind of test | What the service does | Users at the same time | Tests |
|:---|:---|:---|---:|
| [Data types](/blog/benchmarks-2026-11/data-types) | Rows with 23 columns of every common PostgreSQL type, 16 typed parameters. 1, 10, 100 and 500 rows. | 1, 50, 100, 200 | 16 |
| [Minimal request](/blog/benchmarks-2026-11/minimal) | One tiny row, no parameters: the cost of a request before any work. | 100, 200, 500 | 3 |
| [POST body](/blog/benchmarks-2026-11/post-body) | A JSON body in, rows that echo it out. | 50, 100, 200 | 6 |
| [Nested JSON](/blog/benchmarks-2026-11/nested-json) | 100 rows with a JSON object nested 1 to 3 levels deep. | 50, 100 | 6 |
| [Large payload](/blog/benchmarks-2026-11/large-payload) | One response of 100 KB or 500 KB. | 25, 50 | 4 |
| [Many parameters](/blog/benchmarks-2026-11/many-parameters) | Twenty typed parameters in the query string. | 50, 100, 200 | 3 |
| [Table lookup](/blog/benchmarks-2026-11/tables) | One row by primary key from a table of 500,000 rows. | 50, 200 | 2 |
| [Table list page](/blog/benchmarks-2026-11/tables) | A page of 20 rows through an index. | 50, 200 | 2 |
| [Table insert](/blog/benchmarks-2026-11/tables) | An insert that returns the new row. | 50, 200 | 2 |

The first six use functions that compute their result in memory, which keeps the database's part constant and isolates the service. The three table tests are new in this round: they read and write real tables, which is what most endpoints of a real API do.

### The 31 services

| Platform | Services (each name links to its code) | How the API is made |
|:---|:---|:---|
| **NpgsqlRest** | [NpgsqlRest 4.1 AOT · functions](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/npgsqlrest-routine-aot-v4.1.0/appsettings.json), [NpgsqlRest 4.1 JIT · functions](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/npgsqlrest-routine-jit-v4.1.0/appsettings.json), [NpgsqlRest 4.1 AOT · SQL files](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/npgsqlrest-file-aot-v4.1.0/appsettings.json), [NpgsqlRest 4.1 JIT · SQL files](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/npgsqlrest-file-jit-v4.1.0/appsettings.json), [NpgsqlRest 3.21 AOT · functions](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/npgsqlrest-routine-aot-v3.21.0/appsettings.json), [NpgsqlRest 3.21 JIT · functions](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/npgsqlrest-routine-jit-v3.21.0/appsettings.json), [NpgsqlRest 3.21 AOT · SQL files](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/npgsqlrest-file-aot-v3.21.0/appsettings.json), [NpgsqlRest 3.21 JIT · SQL files](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/npgsqlrest-file-jit-v3.21.0/appsettings.json) | generated from functions, generated from SQL files |
| **.NET** | [.NET 11 · plain Npgsql](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/net11-minapi-npgsql-jit/Program.cs), [.NET 11 · Dapper](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/net11-minapi-dapper-jit/Program.cs), [.NET 11 · EF Core](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/net11-minapi-ef-jit/Program.cs), [.NET 10 · plain Npgsql](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/net10-minapi-npgsql-jit/Program.cs), [.NET 10 · Dapper](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/net10-minapi-dapper-jit/Program.cs), [.NET 10 · EF Core](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/net10-minapi-ef-jit/Program.cs) | hand-written, Minimal API |
| **Go** | [Go 1.27 · net/http](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/go-app-v1.27/main.go), [Gin 1.12 (Go)](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/gin-app-v1.12.0/main.go) | hand-written, pgx |
| **Rust** | [Actix-web 4.20 (Rust)](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/rust-app-v1.100.0/src/main.rs), [Axum 0.8 (Rust)](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/axum-app-v0.8.9/src/main.rs) | hand-written, tokio-postgres |
| **Java** | [Spring Boot 4.2 (Java 25)](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/java25-spring-boot-v4.2.0/src/main/java/com/example/demo/Application.java) | hand-written, JDBC |
| **Node.js** | [Fastify 5.12](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/fastify-app-v5.12.8/app.js), [Express 5.3](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/express-app-v5.3.0/app.js), [NestJS 12.6](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/nestjs-app-v12.6.0/src/perf.controller.ts) | hand-written, pg |
| **Bun & Deno** | [Bun 1.4](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/bun-app-v1.4.5/app.ts), [Deno 2.9](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/deno-app-v2.9.8/app.ts) | hand-written, postgres.js |
| **Python** | [Django 6.1](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/django-app-v6.1.3/app/views.py), [FastAPI 0.165](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/fastapi-app-v0.165.0/app.py) | hand-written, psycopg, hand-written, asyncpg |
| **PHP** | [Swoole 6.2 (PHP)](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/swoole-php-app-v6.2.6/server.php), [Laravel Octane 13.43](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/laravel-v13.43.0-octane-app/routes/api.php) | hand-written, PDO, hand-written, on Swoole |
| **PostgREST** | [PostgREST 16.6](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/postgrest-v16.6/postgrest.conf) | generated from the schema |
| **GraphQL** | [Hasura 2.50 (GraphQL)](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/hasura-v2.50.10/metadata/databases/databases.yaml), [PostGraphile 5.2 (GraphQL)](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/postgraphile-v5.2.1/graphile.config.mjs) | generated, GraphQL |

**Every name above links to the code that ran.** Each service is in its own directory in the [repository](https://github.com/NpgsqlRest/pg_function_load_tests/tree/202611241439/src), with a Dockerfile, at the version named. The whole source of a hand-written service is one file of 100 to 400 lines; for the generated APIs it is a configuration file of 12 to 86 lines ([the counts](/blog/benchmarks-2026-11/overall#code-you-write)). Read them, compare them, and if one is set up unfairly or could be written better, open a pull request: the next round runs whatever is in the repository. The [scorecard page](/blog/benchmarks-2026-11/services#the-code-that-ran) lists all of them in one table, and [anyone can run the round](/blog/benchmarks-2026-11/data#run-it-yourself).

Three groups in this lineup are worth a word:

- **Generated APIs.** NpgsqlRest, PostgREST, Hasura and PostGraphile need no endpoint code. They are compared with each other and with the hand-written services on equal terms: the same functions, the same requests.
- **GraphQL.** Hasura and PostGraphile answer the same nine operations over GraphQL, as a `POST` with a query document and variables. It is the same data, asked for the way those products are used.
- **Pairs.** .NET 10 and .NET 11 run the same source code. NpgsqlRest 3.21 and 4.1 are the previous and the current version. Go and Gin, Actix-web and Axum, Express, Fastify and NestJS, Bun and Deno, Swoole and Laravel Octane share a language and a driver, so each pair shows what the framework costs.

## How it was tested

**One server, three roles, separate cores.** A Hetzner CCX63 with 48 dedicated vCPUs (AMD EPYC-Milan Processor) and 192 GB of memory, Ubuntu 26.04.1 LTS, PostgreSQL 19.0, k6 2.4.0. Each role is pinned to its own cores:

| Role | CPU cores |
|:---|---:|
| PostgreSQL | 16 |
| The load generator (k6) | 12 |
| The service under test | 4 |
| Operating system, Docker, the resource collector | 16 |

The service gets 4 cores, as in the previous round. PostgreSQL and the load generator get far more than they got then (2 each), for a reason: a benchmark measures whichever part runs out first. With 2 cores, the database ran out before the service in almost every test of July. The aim of this split is that the service is the part that runs out.

**One service at a time.** The 31 services are all started, and all but the one under test are paused. Each test is: a 10-second warm-up of the same test that is not measured, a 10-second ramp to the target number of users at the same time, a hold of 60 seconds (30 in the minimal request test), and a 30-second pause. 1,364 tests took 60.7 hours.

**The same resources for every service.** About 100 database connections per service (Laravel Octane has one per worker, which is how it works). Services that run one process per CPU core run 4. No service has a cache in front of it.

**Everything is measured, every second.** CPU and memory of the service, of PostgreSQL and of the load generator, from the kernel's own counters. PostgreSQL counts the statements of each test and the time it spent on them. Each service's startup time, idle memory and image size were measured before the first test.

**For every test, the report says what was out of CPU.** The service was in 558 of 1,364 tests, the load generator in 380, PostgreSQL in 55, and nothing in 371. A throughput number says how much a service can carry only in the first group. The charts mark results where the load generator or PostgreSQL was the limit and the service was not. [More on this](/blog/benchmarks-2026-11/overall#what-limited-the-tests).

## What to keep in mind

A benchmark is a measurement of one setup. These are the things about this one that a careful reader should know. They are also listed, with the evidence, on the [data and method](/blog/benchmarks-2026-11/data) page.

- **The author of NpgsqlRest runs this benchmark.** That is a conflict of interest, and the answer to it is that the code of every service, the test scripts, the raw data of every test and the script that produced these pages are public. If a service is set up badly, a pull request fixes it for the next round.
- **193 of the 1,364 tests were run twice.** During the first run PostgreSQL ran out of connection slots: the limit was set for the 20 services of the previous round, and 31 services hold more connections than that. The tests that ran while connections were being refused were repeated on the same server with a higher limit, and the repeated results are the ones used. The original results are in the dataset.
- **The load generator was the limit in 27% of the tests.** Even with 12 cores, parsing and checking large responses costs k6 more than producing them costs a fast service. Those results are marked, and they understate the fastest services.
- **Eight services return JSON columns as strings** in two kinds of test ([POST body](/blog/benchmarks-2026-11/post-body), [nested JSON](/blog/benchmarks-2026-11/nested-json)), which is less work than returning nested JSON. They did the same in July. It is left as it was and marked in the tables ([issue 9](https://github.com/NpgsqlRest/pg_function_load_tests/issues/9)).
- **Two services were set up wrongly in the first run and were corrected.** PostgREST had 10 database connections instead of 100, and the Swoole service answered four requests at a time. Both were fixed, and all 88 of their tests were run again on a second server of the same type; two unchanged services ran with them and came out within 2% of their first numbers. The pages show the corrected results ([what happened](/blog/benchmarks-2026-11/data#two-services-were-corrected-and-run-again)).
- **The two Rust services build their SQL as text** instead of preparing statements with parameters. A Rust service written for speed would prepare them ([issue 10](https://github.com/NpgsqlRest/pg_function_load_tests/issues/10)).
- **Every test ran once.** There is no measure of run-to-run noise; treat differences of a few percent as a tie.
- **Latency is measured in a closed loop**: a slow service is sent fewer requests. Compare latency between services with similar throughput.
- **10 tests missed their latency objective**, and in none did more than 1% of the requests fail.

## The series

- [Overall Results](/blog/benchmarks-2026-11/overall)
- [Data Types](/blog/benchmarks-2026-11/data-types)
- [Minimal Request](/blog/benchmarks-2026-11/minimal)
- [POST Body](/blog/benchmarks-2026-11/post-body)
- [Nested JSON](/blog/benchmarks-2026-11/nested-json)
- [Large Payload](/blog/benchmarks-2026-11/large-payload)
- [Many Parameters](/blog/benchmarks-2026-11/many-parameters)
- [Tables](/blog/benchmarks-2026-11/tables)
- [Resources](/blog/benchmarks-2026-11/resources)
- [Every Service, One Scorecard](/blog/benchmarks-2026-11/services)
- [.NET 10 and .NET 11](/blog/benchmarks-2026-11/dotnet)
- [NpgsqlRest](/blog/benchmarks-2026-11/npgsqlrest)
- [Compare Any Two](/blog/benchmarks-2026-11/compare)
- [Data and Method](/blog/benchmarks-2026-11/data)

**Source and data:** [the benchmark repository, branch 202611241439](https://github.com/NpgsqlRest/pg_function_load_tests/tree/202611241439) · [the report generated with the round](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/_k6/results/202611241439/report.md) · [the dataset](https://github.com/NpgsqlRest/pg_function_load_tests/tree/202611241439/src/_k6/results/202611241439)

**Earlier rounds:** [July 2026](/blog/benchmarks-2026-07/) · [January 2026](/blog/postgresql-rest-api-benchmark-2026) · [2025](/blog/postgresql-rest-api-benchmark-2025)


---

**Next:** [Overall Results →](/blog/benchmarks-2026-11/overall)
