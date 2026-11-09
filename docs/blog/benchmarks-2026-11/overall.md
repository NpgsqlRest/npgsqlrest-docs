---
layout: doc
outline: [2, 3]
pageClass: bench-page
date: "2026-11-28"
title: "Overall Results — PostgreSQL REST API Benchmark, November 2026"
titleTemplate: NpgsqlRest
description: "The leaderboard of the November 2026 benchmark: 31 services over 44 tests, with efficiency, memory, latency and what limited each test."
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

# Overall Results: 31 Services, 44 Tests Each

<p class="blog-meta">
<span class="tag">Benchmark</span> · <span class="tag">November 2026</span> · <span class="tag">Overall Results</span>
</p>

::: warning Before you trust these numbers
- **The author of NpgsqlRest runs this benchmark**, and NpgsqlRest is one of the services in it.
- **The analysis was written with AI assistance** from the raw data, then reviewed and edited.
- **Every test ran once, on one machine.** Treat differences of a few percent as a tie.
- **Everything is public so you can check it:** [the code of every service](/blog/benchmarks-2026-11/services#the-code-that-ran), [the data, and everything that went wrong](/blog/benchmarks-2026-11/data), and how to [run it yourself](/blog/benchmarks-2026-11/data#run-it-yourself). Corrections and pull requests are welcome.
:::

<BenchFilter />

## The short version

- **Go is the fastest.** Gin 1.12 (Go) and Go 1.27 · net/http reach 93% and 91% of the best possible score, and one of the two was the fastest service in 17 of the 44 tests.
- **Behind Go there is a close group of 17 services** between 71% and 84%: Bun, Deno, NpgsqlRest, the two Rust services, Swoole, and .NET with plain Npgsql or Dapper.
- **NpgsqlRest 4.1 is in that group with no endpoint code written.** Its four variants score 75% to 82% (positions 4, 6, 9, 14 of 31). The API is generated from PostgreSQL functions or SQL files.
- **The three other generated APIs are far behind**: PostgREST 33%, Hasura 26%, PostGraphile 20%.
- **Laravel Octane and Django are last** (20% and 17%), with FastAPI at 29%.
- **No test failed.** In none of the 1,364 tests did more than 1% of the requests fail.

## The leaderboard

::: tip How the score works
Every service ran the same **44 tests**. In each test, the service that answered the most requests per second gets **100%**, and every other service gets its own requests per second as a percentage of that. A service half as fast as the winner of a test gets 50% for that test.

**The score is the average of a service's 44 percentages.** A service that was the fastest in every single test would score 100%.

Example: **NpgsqlRest 4.1 JIT · SQL files** scores **82%**. Averaged over all 44 tests, it answered 82 requests for every 100 that the fastest service of each test answered.
:::

<BenchChart :rows='[["Gin 1.12 (Go)",92.64,"Go"],["Go 1.27 · net/http",90.75,"Go"],["Bun 1.4",83.61,"Bun & Deno"],["NpgsqlRest 4.1 JIT · SQL files",82.23,"NpgsqlRest"],["Deno 2.9",82.02,"Bun & Deno"],["NpgsqlRest 4.1 JIT · functions",79.11,"NpgsqlRest"],["NpgsqlRest 3.21 JIT · SQL files",77.38,"NpgsqlRest"],[".NET 10 · plain Npgsql",77.23,".NET"],["NpgsqlRest 4.1 AOT · SQL files",77.08,"NpgsqlRest"],["Axum 0.8 (Rust)",76.32,"Rust"],[".NET 10 · Dapper",76.03,".NET"],["Actix-web 4.20 (Rust)",75.56,"Rust"],[".NET 11 · plain Npgsql",75.11,".NET"],["NpgsqlRest 4.1 AOT · functions",74.98,"NpgsqlRest"],["NpgsqlRest 3.21 JIT · functions",74.75,"NpgsqlRest"],[".NET 11 · Dapper",73.86,".NET"],["NpgsqlRest 3.21 AOT · SQL files",73.33,"NpgsqlRest"],["Swoole 6.2 (PHP)",72.85,"PHP"],["NpgsqlRest 3.21 AOT · functions",70.91,"NpgsqlRest"],["Fastify 5.12",67.3,"Node.js"],["Spring Boot 4.2 (Java 25)",60.86,"Java"],["NestJS 12.6",55.82,"Node.js"],["Express 5.3",55.62,"Node.js"],[".NET 11 · EF Core",50.25,".NET"],[".NET 10 · EF Core",49.3,".NET"],["PostgREST 16.6",33.41,"PostgREST"],["FastAPI 0.165",29.04,"Python"],["Hasura 2.50 (GraphQL)",26.36,"GraphQL"],["PostGraphile 5.2 (GraphQL)",20.21,"GraphQL"],["Laravel Octane 13.43",19.86,"PHP"],["Django 6.1",17.21,"Python"]]' unit="%" title="Speed score: how fast each service is, compared with the fastest (average of 44 tests)" note="100% would mean: the fastest service in every test. 50% means: on average, half as fast as the fastest." />

The score shows how far apart services are, which a plain ranking hides: positions 3 to 19 are all within 13 percentage points of each other. In many tests the tool that sends the requests ran out of CPU before the fastest services did (see [what limited the tests](#what-limited-the-tests)), which pulls the fast services closer together than they really are.

### How often each service was the fastest

For each of the 44 tests, the 31 services are put in order by requests per second. This table counts how often each service finished first, second or third.

**How to read a row:** Go 1.27 · net/http was the fastest of all 31 services in **14** of the 44 tests, the second fastest in 9, and the third fastest in 7. So it was among the three fastest in 30 of 44 tests.

| Service | Was the fastest in … tests | Was second in … tests | Was third in … tests | Among the three fastest |
|:---|---:|---:|---:|---:|
| Go 1.27 · net/http | 14 | 9 | 7 | 30 of 44 |
| Swoole 6.2 (PHP) | 8 | 0 | 5 | 13 of 44 |
| NpgsqlRest 4.1 JIT · SQL files | 6 | 6 | 2 | 14 of 44 |
| Bun 1.4 | 5 | 3 | 4 | 12 of 44 |
| Gin 1.12 (Go) | 3 | 17 | 7 | 27 of 44 |
| NpgsqlRest 3.21 JIT · SQL files | 3 | 0 | 2 | 5 of 44 |
| Deno 2.9 | 2 | 3 | 2 | 7 of 44 |
| FastAPI 0.165 | 2 | 0 | 0 | 2 of 44 |
| NpgsqlRest 4.1 JIT · functions | 1 | 1 | 4 | 6 of 44 |
| NpgsqlRest 4.1 AOT · SQL files | 0 | 2 | 2 | 4 of 44 |
| Axum 0.8 (Rust) | 0 | 1 | 2 | 3 of 44 |
| NpgsqlRest 3.21 AOT · SQL files | 0 | 1 | 2 | 3 of 44 |
| Fastify 5.12 | 0 | 1 | 1 | 2 of 44 |
| .NET 10 · plain Npgsql | 0 | 0 | 3 | 3 of 44 |
| Actix-web 4.20 (Rust) | 0 | 0 | 1 | 1 of 44 |

Services that are not listed were never among the three fastest. Swoole's 8 first places are all in the [data types](/blog/benchmarks-2026-11/data-types) tests, most of them with 100 or 500 rows, where the load generator is the limit; that page explains why those say little.

::: info Two services were corrected and run again
In the first run, **PostgREST** and **Swoole** were held back by how they were set up in this benchmark, not by what they can do: PostgREST had 10 database connections where the others had 100, and the Swoole service answered only four requests at a time. Both were corrected and all their tests were run again on a second server of the same type. The numbers on these pages are the corrected ones. [What happened, and how the two runs were checked against each other](/blog/benchmarks-2026-11/data#two-services-were-corrected-and-run-again).
:::

### The best of each platform

For each platform, its service with the highest speed score, and where its other services are.

| Platform | Its fastest service | Position | Speed score | Its other services (position) |
|:---|:---|---:|---:|:---|
| Go | Gin 1.12 (Go) | 1 of 31 | 93% | Go 1.27 · net/http (2) |
| Bun & Deno | Bun 1.4 | 3 of 31 | 84% | Deno 2.9 (5) |
| NpgsqlRest | NpgsqlRest 4.1 JIT · SQL files | 4 of 31 | 82% | NpgsqlRest 4.1 JIT · functions (6), NpgsqlRest 3.21 JIT · SQL files (7), NpgsqlRest 4.1 AOT · SQL files (9), NpgsqlRest 4.1 AOT · functions (14), NpgsqlRest 3.21 JIT · functions (15), NpgsqlRest 3.21 AOT · SQL files (17), NpgsqlRest 3.21 AOT · functions (19) |
| .NET | .NET 10 · plain Npgsql | 8 of 31 | 77% | .NET 10 · Dapper (11), .NET 11 · plain Npgsql (13), .NET 11 · Dapper (16), .NET 11 · EF Core (24), .NET 10 · EF Core (25) |
| Rust | Axum 0.8 (Rust) | 10 of 31 | 76% | Actix-web 4.20 (Rust) (12) |
| PHP | Swoole 6.2 (PHP) | 18 of 31 | 73% | Laravel Octane 13.43 (30) |
| Node.js | Fastify 5.12 | 20 of 31 | 67% | NestJS 12.6 (22), Express 5.3 (23) |
| Java | Spring Boot 4.2 (Java 25) | 21 of 31 | 61% | — |
| PostgREST | PostgREST 16.6 | 26 of 31 | 33% | — |
| Python | FastAPI 0.165 | 27 of 31 | 29% | Django 6.1 (31) |
| GraphQL | Hasura 2.50 (GraphQL) | 28 of 31 | 26% | PostGraphile 5.2 (GraphQL) (29) |

Every service, with its position in each kind of test, is in [Every Service, One Scorecard](/blog/benchmarks-2026-11/services).

## Who is first, by kind of test

| Kind of test | Its main test | Fastest | Requests/s | Second | Third | Fastest generated API (its place) |
|:---|:---|:---|---:|:---|:---|:---|
| [Data types](/blog/benchmarks-2026-11/data-types) | 100 users, 10 rows | NpgsqlRest 4.1 JIT · SQL files | 16,948 | Gin 1.12 (Go) | NpgsqlRest 4.1 JIT · functions | NpgsqlRest 4.1 JIT · SQL files (1) |
| [Minimal request](/blog/benchmarks-2026-11/minimal) | 100 users | Go 1.27 · net/http | 61,391 | Gin 1.12 (Go) | Bun 1.4 | NpgsqlRest 3.21 JIT · SQL files (4) |
| [POST body](/blog/benchmarks-2026-11/post-body) | 50 users, 10 rows | Go 1.27 · net/http | 39,402 | Bun 1.4 | Gin 1.12 (Go) | NpgsqlRest 4.1 JIT · SQL files (6) |
| [Nested JSON](/blog/benchmarks-2026-11/nested-json) | 50 users, depth 1 | Go 1.27 · net/http | 20,264 | Gin 1.12 (Go) | Axum 0.8 (Rust) | NpgsqlRest 4.1 JIT · SQL files (6) |
| [Large payload](/blog/benchmarks-2026-11/large-payload) | 25 users, 100 KB | NpgsqlRest 4.1 JIT · SQL files | 8,786 | NpgsqlRest 4.1 AOT · SQL files | Fastify 5.12 | NpgsqlRest 4.1 JIT · SQL files (1) |
| [Many parameters](/blog/benchmarks-2026-11/many-parameters) | 50 users | Gin 1.12 (Go) | 50,908 | Go 1.27 · net/http | Bun 1.4 | NpgsqlRest 4.1 JIT · SQL files (5) |
| [Table lookup](/blog/benchmarks-2026-11/tables) | 50 users | Go 1.27 · net/http | 54,910 | Gin 1.12 (Go) | NpgsqlRest 4.1 JIT · SQL files | NpgsqlRest 4.1 JIT · SQL files (3) |
| [Table list page](/blog/benchmarks-2026-11/tables) | 50 users | NpgsqlRest 4.1 JIT · SQL files | 38,217 | NpgsqlRest 4.1 JIT · functions | .NET 10 · plain Npgsql | NpgsqlRest 4.1 JIT · SQL files (1) |
| [Table insert](/blog/benchmarks-2026-11/tables) | 50 users | Bun 1.4 | 34,440 | Go 1.27 · net/http | Axum 0.8 (Rust) | NpgsqlRest 3.21 JIT · functions (5) |

"Generated API" is a service where no endpoint code is written: NpgsqlRest, PostgREST, Hasura and PostGraphile.

## What limited the tests

CPU was measured every second for the service, for PostgreSQL and for the load generator, each on its own cores (4, 16 and 12). A part is counted as "out of CPU" in a test when its average was at least 85% of what it may use.

A throughput number is a statement about a service only when the service was the part that ran out. Where the load generator ran out first, the number is a floor: the service could have done more. The charts in this series mark those results.

| Kind of test | Tests | Service out of CPU | Load generator | PostgreSQL | Nothing |
|:---|---:|---:|---:|---:|---:|
| [Data types](/blog/benchmarks-2026-11/data-types) | 496 | 131 | 170 | 41 | 154 |
| [Minimal request](/blog/benchmarks-2026-11/minimal) | 93 | 65 | 0 | 0 | 28 |
| [POST body](/blog/benchmarks-2026-11/post-body) | 186 | 81 | 88 | 0 | 17 |
| [Nested JSON](/blog/benchmarks-2026-11/nested-json) | 186 | 39 | 120 | 0 | 27 |
| [Large payload](/blog/benchmarks-2026-11/large-payload) | 124 | 24 | 0 | 14 | 86 |
| [Many parameters](/blog/benchmarks-2026-11/many-parameters) | 93 | 84 | 0 | 0 | 9 |
| [Table lookup](/blog/benchmarks-2026-11/tables) | 62 | 50 | 0 | 0 | 12 |
| [Table list page](/blog/benchmarks-2026-11/tables) | 62 | 51 | 2 | 0 | 9 |
| [Table insert](/blog/benchmarks-2026-11/tables) | 62 | 33 | 0 | 0 | 29 |
| **All** | **1,364** | **558** | **380** | **55** | **371** |

In the previous round (July 2026, on 8 cores) the service was the part out of CPU in 18 of 760 tests. Giving PostgreSQL and the load generator far more cores than the service raised that to 558 of 1,364. The load generator is still the limit in 27% of the tests, mostly where responses are large to parse ([data types](/blog/benchmarks-2026-11/data-types) with 100 and 500 rows, [nested JSON](/blog/benchmarks-2026-11/nested-json), [POST body](/blog/benchmarks-2026-11/post-body)).

## Efficiency: requests per CPU core

Throughput divided by the CPU the service actually used, averaged over all tests. It is not capped by the load generator the way throughput is: a service that is held back uses less CPU too. This is the cost of a request, and for a hosted service, the size of the bill.

<BenchChart :rows='[["NpgsqlRest 4.1 JIT · SQL files",4131.34,"NpgsqlRest"],["NpgsqlRest 4.1 JIT · functions",4079.24,"NpgsqlRest"],["Actix-web 4.20 (Rust)",3949.34,"Rust"],["Axum 0.8 (Rust)",3860.54,"Rust"],["Gin 1.12 (Go)",3846.24,"Go"],["Go 1.27 · net/http",3674.13,"Go"],["Bun 1.4",3629.62,"Bun & Deno"],[".NET 11 · plain Npgsql",3568.85,".NET"],["NpgsqlRest 4.1 AOT · SQL files",3557.16,"NpgsqlRest"],["Deno 2.9",3548.69,"Bun & Deno"],["NpgsqlRest 4.1 AOT · functions",3538.79,"NpgsqlRest"],[".NET 11 · Dapper",3474.27,".NET"],[".NET 10 · plain Npgsql",2959.99,".NET"],[".NET 10 · Dapper",2876.11,".NET"],["Swoole 6.2 (PHP)",2861.12,"PHP"],["NpgsqlRest 3.21 AOT · SQL files",2842.19,"NpgsqlRest"],["NpgsqlRest 3.21 JIT · SQL files",2828.93,"NpgsqlRest"],["NpgsqlRest 3.21 AOT · functions",2827.56,"NpgsqlRest"],["NpgsqlRest 3.21 JIT · functions",2779.12,"NpgsqlRest"],["Fastify 5.12",2611.88,"Node.js"],["Spring Boot 4.2 (Java 25)",2470.49,"Java"],["NestJS 12.6",2008.31,"Node.js"],["Express 5.3",2005.11,"Node.js"],[".NET 11 · EF Core",1757.78,".NET"],[".NET 10 · EF Core",1603.77,".NET"],["PostgREST 16.6",1507.75,"PostgREST"],["Hasura 2.50 (GraphQL)",942.2,"GraphQL"],["PostGraphile 5.2 (GraphQL)",831.7,"GraphQL"],["FastAPI 0.165",782.57,"Python"],["Django 6.1",431.75,"Python"],["Laravel Octane 13.43",366.09,"PHP"]]' unit="req/s per core" title="Requests per second for each CPU core the service used (average of all tests)" note="How much work a service gets out of one CPU core. A service with twice the number needs half the processor for the same traffic." />

## Memory

The highest memory of each service container in any of its 44 tests. Lower is better.

<BenchChart :rows='[["Go 1.27 · net/http",80.01,"Go"],["Gin 1.12 (Go)",98.46,"Go"],["NpgsqlRest 4.1 AOT · functions",132.99,"NpgsqlRest"],["Axum 0.8 (Rust)",133.18,"Rust"],["Actix-web 4.20 (Rust)",137.46,"Rust"],["PostgREST 16.6",141.99,"PostgREST"],["Swoole 6.2 (PHP)",146.01,"PHP"],["NpgsqlRest 4.1 AOT · SQL files",190.36,"NpgsqlRest"],["NpgsqlRest 4.1 JIT · functions",204.5,"NpgsqlRest"],["NpgsqlRest 4.1 JIT · SQL files",223.91,"NpgsqlRest"],[".NET 10 · Dapper",288.71,".NET"],["Bun 1.4",292.14,"Bun & Deno"],["FastAPI 0.165",303.19,"Python"],[".NET 10 · EF Core",311.57,".NET"],[".NET 10 · plain Npgsql",316.96,".NET"],[".NET 11 · Dapper",319.0,".NET"],[".NET 11 · plain Npgsql",340.9,".NET"],[".NET 11 · EF Core",348.4,".NET"],["NpgsqlRest 3.21 AOT · functions",364.8,"NpgsqlRest"],["NpgsqlRest 3.21 JIT · functions",421.51,"NpgsqlRest"],["NpgsqlRest 3.21 AOT · SQL files",435.64,"NpgsqlRest"],["NpgsqlRest 3.21 JIT · SQL files",541.56,"NpgsqlRest"],["Deno 2.9",552.88,"Bun & Deno"],["Express 5.3",745.59,"Node.js"],["Django 6.1",769.33,"Python"],["Fastify 5.12",773.53,"Node.js"],["NestJS 12.6",809.82,"Node.js"],["Laravel Octane 13.43",977.46,"PHP"],["PostGraphile 5.2 (GraphQL)",1309.23,"GraphQL"],["Spring Boot 4.2 (Java 25)",1619.58,"Java"],["Hasura 2.50 (GraphQL)",2571.4,"GraphQL"]]' unit="MB" title="The most memory each service used in any test" :lower="true" note="Megabytes of memory at the worst moment of all 44 tests." />

Memory per kind of test, idle memory, startup time and image size are on the [Resources](/blog/benchmarks-2026-11/resources) page.

## Code you write

Speed is one cost of an API; the code somebody has to write, review and keep working is another. This counts the non-blank lines a person wrote for the nine endpoints of each service: its own code and configuration, plus the SQL it needs. For most services the SQL is the 205 lines of PostgreSQL functions that everyone calls. The NpgsqlRest SQL file services need no functions: their endpoints are 135 lines of plain `.sql` files. Dockerfiles, package manifests and the table definitions are not counted; they are the same kind of thing for all.

<BenchChart :rows='[["NpgsqlRest 4.1 AOT · SQL files",164,"NpgsqlRest"],["NpgsqlRest 4.1 JIT · SQL files",164,"NpgsqlRest"],["NpgsqlRest 3.21 AOT · SQL files",164,"NpgsqlRest"],["NpgsqlRest 3.21 JIT · SQL files",164,"NpgsqlRest"],["PostgREST 16.6",221,"PostgREST"],["NpgsqlRest 4.1 AOT · functions",226,"NpgsqlRest"],["NpgsqlRest 4.1 JIT · functions",226,"NpgsqlRest"],["NpgsqlRest 3.21 AOT · functions",226,"NpgsqlRest"],["NpgsqlRest 3.21 JIT · functions",226,"NpgsqlRest"],["PostGraphile 5.2 (GraphQL)",249,"GraphQL"],["Laravel Octane 13.43",304,"PHP"],[".NET 11 · EF Core",321,".NET"],[".NET 10 · EF Core",321,".NET"],["Fastify 5.12",334,"Node.js"],["Express 5.3",335,"Node.js"],["NestJS 12.6",340,"Node.js"],["FastAPI 0.165",357,"Python"],[".NET 11 · Dapper",360,".NET"],[".NET 10 · Dapper",360,".NET"],["Hasura 2.50 (GraphQL)",363,"GraphQL"],["Bun 1.4",378,"Bun & Deno"],["Deno 2.9",381,"Bun & Deno"],["Spring Boot 4.2 (Java 25)",394,"Java"],["Django 6.1",457,"Python"],[".NET 11 · plain Npgsql",486,".NET"],[".NET 10 · plain Npgsql",486,".NET"],["Swoole 6.2 (PHP)",500,"PHP"],["Axum 0.8 (Rust)",539,"Rust"],["Actix-web 4.20 (Rust)",550,"Rust"],["Gin 1.12 (Go)",573,"Go"],["Go 1.27 · net/http",613,"Go"]]' unit="lines" title="Lines somebody had to write for the nine endpoints" :lower="true" note="The service's own code and configuration plus the SQL it needs, in non-blank lines." />

::: details The count for every service, with its position in the leaderboard

| Service | Own code and configuration | SQL | Total | Position of 31 | Its code |
|:---|---:|---:|---:|---:|:---|
| NpgsqlRest 4.1 AOT · SQL files | 29 | 135 (SQL files) | **164** | 9 | [appsettings.json](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/npgsqlrest-file-aot-v4.1.0/appsettings.json) |
| NpgsqlRest 4.1 JIT · SQL files | 29 | 135 (SQL files) | **164** | 4 | [appsettings.json](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/npgsqlrest-file-jit-v4.1.0/appsettings.json) |
| NpgsqlRest 3.21 AOT · SQL files | 29 | 135 (SQL files) | **164** | 17 | [appsettings.json](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/npgsqlrest-file-aot-v3.21.0/appsettings.json) |
| NpgsqlRest 3.21 JIT · SQL files | 29 | 135 (SQL files) | **164** | 7 | [appsettings.json](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/npgsqlrest-file-jit-v3.21.0/appsettings.json) |
| PostgREST 16.6 | 16 | 205 (functions) | **221** | 26 | [postgrest.conf](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/postgrest-v16.6/postgrest.conf) |
| NpgsqlRest 4.1 AOT · functions | 21 | 205 (functions) | **226** | 14 | [appsettings.json](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/npgsqlrest-routine-aot-v4.1.0/appsettings.json) |
| NpgsqlRest 4.1 JIT · functions | 21 | 205 (functions) | **226** | 6 | [appsettings.json](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/npgsqlrest-routine-jit-v4.1.0/appsettings.json) |
| NpgsqlRest 3.21 AOT · functions | 21 | 205 (functions) | **226** | 19 | [appsettings.json](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/npgsqlrest-routine-aot-v3.21.0/appsettings.json) |
| NpgsqlRest 3.21 JIT · functions | 21 | 205 (functions) | **226** | 15 | [appsettings.json](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/npgsqlrest-routine-jit-v3.21.0/appsettings.json) |
| PostGraphile 5.2 (GraphQL) | 44 | 205 (functions) | **249** | 29 | [graphile.config.mjs](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/postgraphile-v5.2.1/graphile.config.mjs) |
| Laravel Octane 13.43 | 99 | 205 (functions) | **304** | 30 | [api.php](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/laravel-v13.43.0-octane-app/routes/api.php) |
| .NET 11 · EF Core | 116 | 205 (functions) | **321** | 24 | [Program.cs](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/net11-minapi-ef-jit/Program.cs) |
| .NET 10 · EF Core | 116 | 205 (functions) | **321** | 25 | [Program.cs](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/net10-minapi-ef-jit/Program.cs) |
| Fastify 5.12 | 129 | 205 (functions) | **334** | 20 | [app.js](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/fastify-app-v5.12.8/app.js) |
| Express 5.3 | 130 | 205 (functions) | **335** | 23 | [app.js](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/express-app-v5.3.0/app.js) |
| NestJS 12.6 | 135 | 205 (functions) | **340** | 22 | [perf.controller.ts](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/nestjs-app-v12.6.0/src/perf.controller.ts) |
| FastAPI 0.165 | 152 | 205 (functions) | **357** | 27 | [app.py](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/fastapi-app-v0.165.0/app.py) |
| .NET 11 · Dapper | 155 | 205 (functions) | **360** | 16 | [Program.cs](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/net11-minapi-dapper-jit/Program.cs) |
| .NET 10 · Dapper | 155 | 205 (functions) | **360** | 11 | [Program.cs](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/net10-minapi-dapper-jit/Program.cs) |
| Hasura 2.50 (GraphQL) | 86 | 277 (functions and wrappers) | **363** | 28 | [databases.yaml](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/hasura-v2.50.10/metadata/databases/databases.yaml) |
| Bun 1.4 | 173 | 205 (functions) | **378** | 3 | [app.ts](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/bun-app-v1.4.5/app.ts) |
| Deno 2.9 | 176 | 205 (functions) | **381** | 5 | [app.ts](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/deno-app-v2.9.8/app.ts) |
| Spring Boot 4.2 (Java 25) | 189 | 205 (functions) | **394** | 21 | [Application.java](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/java25-spring-boot-v4.2.0/src/main/java/com/example/demo/Application.java) |
| Django 6.1 | 252 | 205 (functions) | **457** | 31 | [views.py](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/django-app-v6.1.3/app/views.py) |
| .NET 11 · plain Npgsql | 281 | 205 (functions) | **486** | 13 | [Program.cs](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/net11-minapi-npgsql-jit/Program.cs) |
| .NET 10 · plain Npgsql | 281 | 205 (functions) | **486** | 8 | [Program.cs](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/net10-minapi-npgsql-jit/Program.cs) |
| Swoole 6.2 (PHP) | 295 | 205 (functions) | **500** | 18 | [server.php](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/swoole-php-app-v6.2.6/server.php) |
| Axum 0.8 (Rust) | 334 | 205 (functions) | **539** | 10 | [main.rs](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/axum-app-v0.8.9/src/main.rs) |
| Actix-web 4.20 (Rust) | 345 | 205 (functions) | **550** | 12 | [main.rs](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/rust-app-v1.100.0/src/main.rs) |
| Gin 1.12 (Go) | 368 | 205 (functions) | **573** | 1 | [main.go](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/gin-app-v1.12.0/main.go) |
| Go 1.27 · net/http | 408 | 205 (functions) | **613** | 2 | [main.go](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/go-app-v1.27/main.go) |

:::

- **The generated APIs need 12 to 86 lines of their own**, all of it configuration. A hand-written service needs 99 to 408 lines of code for the same nine endpoints.
- **NpgsqlRest with SQL files is the least to write in total**: 164 lines, because the statement is the endpoint and there is no function around it.
- **The fastest services are the longest.** Go (408 lines), Gin and the two Rust services are at the top of the leaderboard and at the bottom of this chart: every type conversion and every row mapping is written out by hand. NpgsqlRest is the one group that is near the top of both.
- **Fewer lines is also fewer tokens.** Code that an AI assistant has to read, write and keep consistent is priced by its length, and a nine-endpoint API that is 21 lines of configuration leaves little to get wrong.

## Latency objectives

Every test has an objective for the 99th percentile of the response time: 100 ms in the minimal request test, 500 ms with many parameters, 5 s for large payloads and 1 s in the others. **1354 of 1,364 tests met it.** The 10 that did not:

| Service | Kind of test | Test | p99 (ms) |
|:---|:---|:---|---:|
| Django 6.1 | Minimal request | 500 users | 249 |
| Django 6.1 | Data types | 200 users, 500 rows | 1,141 |
| FastAPI 0.165 | Minimal request | 500 users | 135 |
| FastAPI 0.165 | Data types | 100 users, 500 rows | 1,243 |
| FastAPI 0.165 | Data types | 200 users, 500 rows | 2,454 |
| Hasura 2.50 (GraphQL) | Minimal request | 500 users | 154 |
| Laravel Octane 13.43 | Minimal request | 200 users | 445 |
| Laravel Octane 13.43 | Minimal request | 500 users | 696 |
| Laravel Octane 13.43 | Many parameters | 200 users | 501 |
| PostGraphile 5.2 (GraphQL) | Data types | 200 users, 500 rows | 1,474 |

All tests are closed-loop: a virtual user sends its next request when the previous one is answered. A slow service is therefore sent fewer requests, and its latency looks better than it would under the load a fast service handled. Compare latency between services with similar throughput.

## How to read all of this

- **Positions hide distances; the score shows them.** Many services in the middle of the leaderboard are within a few percentage points of each other.
- **Marked results are floors.** Where a chart says **k6 limit**, the service was faster than the tool measuring it.
- **This is one machine and one database design.** Every service calls the same PostgreSQL functions on a 48-core server, with 4 cores for the service. Other hardware and other workloads move the numbers.
- **Some services do less work in two kinds of test.** Eight of them return JSON columns as strings; see [POST body](/blog/benchmarks-2026-11/post-body) and [nested JSON](/blog/benchmarks-2026-11/nested-json).
- **Everything is in the open.** The [dataset](https://github.com/NpgsqlRest/pg_function_load_tests/tree/202611241439/src/_k6/results/202611241439) has every measurement of every test.


---

**Previous:** [← Introduction](/blog/benchmarks-2026-11/) · **Next:** [Data Types →](/blog/benchmarks-2026-11/data-types)
