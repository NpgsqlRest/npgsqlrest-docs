---
layout: doc
outline: [2, 3]
pageClass: bench-page
date: "2026-11-28"
title: "Minimal Request: The Cost of Doing Almost Nothing — Benchmark, November 2026"
titleTemplate: NpgsqlRest
description: "Minimal request: all 31 services ranked in the November 2026 PostgreSQL REST API benchmark, with latency, CPU, memory and time in PostgreSQL."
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

# Minimal Request: The Cost of Doing Almost Nothing

<p class="blog-meta">
<span class="tag">Benchmark</span> · <span class="tag">November 2026</span> · <span class="tag">Minimal request</span>
</p>

::: warning Before you trust these numbers
- **The author of NpgsqlRest runs this benchmark**, and NpgsqlRest is one of the services in it.
- **The analysis was written with AI assistance** from the raw data, then reviewed and edited.
- **Every test ran once, on one machine.** Treat differences of a few percent as a tie.
- **Everything is public so you can check it:** [the code of every service](/blog/benchmarks-2026-11/services#the-code-that-ran), [the data, and everything that went wrong](/blog/benchmarks-2026-11/data), and how to [run it yourself](/blog/benchmarks-2026-11/data#run-it-yourself). Corrections and pull requests are welcome.
:::

<BenchFilter />

## What this test does

The service calls a function that returns one row with a status text and a timestamp. There are no parameters. Almost nothing is serialized, so what is measured is everything a request costs before any real work: accepting the connection, routing, getting a database connection from the pool, one round trip to PostgreSQL, and writing a small response.

It is run at 100, 200 and 500 users at the same time. This is the kind of test where the raw speed of a runtime shows most, and the one that matters least for choosing a tool, because no real endpoint does this little.

**The code that ran:** the load script [scenarios/minimal-baseline.js](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/_k6/scripts/scenarios/minimal-baseline.js), the PostgreSQL function in [init.sql](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/_postgres/init.sql) (for the NpgsqlRest SQL file services: [perf-minimal.sql](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/_sql_files/perf-minimal.sql)), and each service's own source, linked from [Every Service, One Scorecard](/blog/benchmarks-2026-11/services#the-code-that-ran).

::: tip How to read the charts
- **A bar is requests answered per second.** Longer is faster. The fastest service is at the top.
- **A "k6 limit" or "PG limit" tag** means the load generator (k6, the tool that sends the requests) or the database ran out of CPU before the service did. That service could have gone faster than its bar shows.
- **The Highlight buttons** above keep one platform highlighted in every chart of the series.
:::

## What the numbers say

- **Go is first at 100 and 200 users, Deno at 500.** The top of this chart is a list of runtimes with cheap request handling: Go, Bun, Deno, .NET (as NpgsqlRest or hand-written with plain Npgsql) and Rust.
- **NpgsqlRest is within 7% of the leader** with its JIT builds, on both versions. For a request this small, version 4.1 changes nothing: there was nothing left to remove.
- **This is where generated GraphQL costs most.** Hasura does 3,824 requests per second and PostGraphile 11,505: parsing and planning a GraphQL document is most of a request that does nothing else.
- **Nothing held the services back here**: in no test of this kind of test was the load generator or PostgreSQL out of CPU.


Of the 93 tests on this page, the service was out of CPU in **65**, the load generator in **0**, PostgreSQL in **0**, and nothing in **28** (in those, the number of users set the pace, not a lack of CPU). A throughput number says how much a service can carry only where the service itself was out of CPU.

## Compare the services

**Pick a test with the buttons.** Choose the number of users, and what to look at: requests per second, how slow the slowest requests are, memory, or requests per CPU core. The chart starts on the main test of this kind (100 users), which the summary tables of the series use.

<BenchExplorer :tests='[{"u":100,"p":null,"rows":[["Go 1.27 · net/http","Go","",61391,5.0,43,18329],["Gin 1.12 (Go)","Go","",60090,5.1,43,18096],["Bun 1.4","Bun & Deno","",58354,4.4,161,16680],["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","",57336,5.2,134,15983],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","",57280,4.5,131,16230],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","",57264,4.7,93,18142],["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","",57187,4.6,101,18352],["Deno 2.9","Bun & Deno","",56615,4.1,317,16006],[".NET 10 · plain Npgsql",".NET","",56471,4.4,90,15774],[".NET 10 · Dapper",".NET","",54262,4.5,108,15396],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","",53859,4.4,72,14975],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","",51786,5.0,48,14955],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","",51417,7.6,81,14437],[".NET 11 · Dapper",".NET","",50728,4.8,114,14484],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","",49846,8.2,61,14856],[".NET 11 · plain Npgsql",".NET","",49416,7.6,91,15438],["Actix-web 4.20 (Rust)","Rust","",45486,4.0,31,12795],["Axum 0.8 (Rust)","Rust","",44570,4.2,19,12628],["Fastify 5.12","Node.js","",41679,4.3,402,11507],["Spring Boot 4.2 (Java 25)","Java","",36662,12.0,1161,10212],["Express 5.3","Node.js","",29164,5.2,433,7617],["Swoole 6.2 (PHP)","PHP","",26918,4.5,72,7357],["NestJS 12.6","Node.js","",26905,5.4,471,7169],[".NET 11 · EF Core",".NET","",15730,11.6,153,4165],[".NET 10 · EF Core",".NET","",15376,10.5,143,4017],["FastAPI 0.165","Python","",11629,14.8,291,3038],["PostGraphile 5.2 (GraphQL)","GraphQL","",11505,24.8,851,2994],["PostgREST 16.6","PostgREST","",7655,14.5,83,2511],["Hasura 2.50 (GraphQL)","GraphQL","",3824,32.8,194,1746],["Django 6.1","Python","",2573,52.2,354,761],["Laravel Octane 13.43","PHP","",1991,92.9,561,542]]},{"u":200,"p":null,"rows":[["Go 1.27 · net/http","Go","",60527,9.1,46,17897],["Gin 1.12 (Go)","Go","",59671,9.2,49,18460],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","",58886,8.6,102,18015],["Deno 2.9","Bun & Deno","",58540,8.6,387,16528],["Bun 1.4","Bun & Deno","",57420,8.9,175,16321],["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","",56831,11.4,126,17840],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","",56451,11.6,139,15647],["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","",55997,11.9,148,15535],[".NET 10 · Dapper",".NET","",55823,8.8,112,14983],[".NET 10 · plain Npgsql",".NET","",55478,11.2,100,14658],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","",54789,8.9,67,15511],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","",54475,8.9,94,14512],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","",52300,9.1,69,14900],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","",51613,11.8,60,15897],[".NET 11 · plain Npgsql",".NET","",51353,9.2,102,15477],["Axum 0.8 (Rust)","Rust","",50384,8.7,21,14803],[".NET 11 · Dapper",".NET","",49848,11.8,122,15054],["Actix-web 4.20 (Rust)","Rust","",48081,8.8,30,13331],["Fastify 5.12","Node.js","",43180,9.2,403,11366],["Spring Boot 4.2 (Java 25)","Java","",35337,29.2,1167,9671],["Express 5.3","Node.js","",29808,10.0,403,7718],["Swoole 6.2 (PHP)","PHP","",27390,9.1,72,7152],["NestJS 12.6","Node.js","",27050,10.5,475,7287],[".NET 11 · EF Core",".NET","",15962,33.6,170,4156],[".NET 10 · EF Core",".NET","",15701,20.9,165,4059],["FastAPI 0.165","Python","",11815,47.7,290,3172],["PostGraphile 5.2 (GraphQL)","GraphQL","",11233,52.6,780,2874],["PostgREST 16.6","PostgREST","",7261,35.1,91,2536],["Hasura 2.50 (GraphQL)","GraphQL","",3665,62.1,200,1624],["Django 6.1","Python","",2477,99.7,382,706],["Laravel Octane 13.43","PHP","",1993,445.4,571,512]]},{"u":500,"p":null,"rows":[["Deno 2.9","Bun & Deno","",61197,19.7,395,17698],["Bun 1.4","Bun & Deno","",58259,19.9,176,16200],["Go 1.27 · net/http","Go","",57275,20.1,60,17030],["Gin 1.12 (Go)","Go","",56625,20.4,63,16955],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","",54156,20.5,167,16977],["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","",53733,20.5,161,16660],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","",53431,20.8,179,15203],[".NET 10 · plain Npgsql",".NET","",53188,22.1,129,15008],["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","",53114,21.1,163,15132],[".NET 10 · Dapper",".NET","",50779,23.6,131,14360],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","",50419,20.9,115,13878],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","",50341,23.2,109,13807],["Axum 0.8 (Rust)","Rust","",49728,21.0,29,14249],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","",49539,22.6,108,15180],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","",49187,22.8,104,14490],[".NET 11 · plain Npgsql",".NET","",48841,22.0,125,14554],["Actix-web 4.20 (Rust)","Rust","",47664,21.0,34,13190],[".NET 11 · Dapper",".NET","",46909,21.8,135,13567],["Fastify 5.12","Node.js","",39824,22.7,410,10478],["Spring Boot 4.2 (Java 25)","Java","",32348,59.9,1188,8778],["Express 5.3","Node.js","",28517,23.9,411,7685],["Swoole 6.2 (PHP)","PHP","",27246,24.1,89,7287],["NestJS 12.6","Node.js","",26022,23.8,521,7015],[".NET 10 · EF Core",".NET","",15672,46.8,189,4247],[".NET 11 · EF Core",".NET","",15132,47.8,181,3925],["FastAPI 0.165","Python","",11556,134.6,291,3102],["PostGraphile 5.2 (GraphQL)","GraphQL","",11188,93.5,994,2863],["PostgREST 16.6","PostgREST","",6807,82.5,125,2380],["Hasura 2.50 (GraphQL)","GraphQL","",3483,154.3,231,1447],["Django 6.1","Python","",2416,249.4,443,718],["Laravel Octane 13.43","PHP","",2006,695.6,663,536]]}]' :users="100" code-for="Minimal request" id="mimal" />

At 100 users at the same time, **Go 1.27 · net/http** is first with 61,391 requests per second, 2.2% ahead of Gin 1.12 (Go). 9 of the 31 services are within 10% of the leader, and the slowest does 1,991.

### The best of each platform

The fastest service of every platform in the main test (100 users). "Compared with the fastest" is its requests per second as a percentage of the service in first place.

| Platform | Its fastest service | Place among the 31 | Requests per second | Compared with the fastest | Its code |
|:---|:---|---:|---:|---:|:---|
| Go | Go 1.27 · net/http | 1 | 61,391 | 100% | [main.go](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/go-app-v1.27/main.go) |
| Bun & Deno | Bun 1.4 | 3 | 58,354 | 95% | [app.ts](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/bun-app-v1.4.5/app.ts) |
| NpgsqlRest | NpgsqlRest 3.21 JIT · SQL files | 4 | 57,336 | 93% | [appsettings.json](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/npgsqlrest-file-jit-v3.21.0/appsettings.json) |
| .NET | .NET 10 · plain Npgsql | 9 | 56,471 | 92% | [Program.cs](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/net10-minapi-npgsql-jit/Program.cs) |
| Rust | Actix-web 4.20 (Rust) | 17 | 45,486 | 74% | [main.rs](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/rust-app-v1.100.0/src/main.rs) |
| Node.js | Fastify 5.12 | 19 | 41,679 | 68% | [app.js](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/fastify-app-v5.12.8/app.js) |
| Java | Spring Boot 4.2 (Java 25) | 20 | 36,662 | 60% | [Application.java](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/java25-spring-boot-v4.2.0/src/main/java/com/example/demo/Application.java) |
| PHP | Swoole 6.2 (PHP) | 22 | 26,918 | 44% | [server.php](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/swoole-php-app-v6.2.6/server.php) |
| Python | FastAPI 0.165 | 26 | 11,629 | 19% | [app.py](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/fastapi-app-v0.165.0/app.py) |
| GraphQL | PostGraphile 5.2 (GraphQL) | 27 | 11,505 | 19% | [graphile.config.mjs](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/postgraphile-v5.2.1/graphile.config.mjs) |
| PostgREST | PostgREST 16.6 | 28 | 7,655 | 12% | [postgrest.conf](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/postgrest-v16.6/postgrest.conf) |

### Every measurement of the main test

::: details Latency, CPU, memory and time in PostgreSQL for all 31 services

| # | Service | Requests/s | Median ms | p99 ms | CPU cores used | Requests/s per core | Peak memory MB | Time in PostgreSQL | Out of CPU |
|---:|:---|---:|---:|---:|---:|---:|---:|---:|:---|
| 1 | Go 1.27 · net/http | 61,391 | 1.12 | 5.0 | 3.35 | 18,329 | 43 | 0% | — |
| 2 | Gin 1.12 (Go) | 60,090 | 1.14 | 5.1 | 3.32 | 18,096 | 43 | 0% | — |
| 3 | Bun 1.4 | 58,354 | 1.30 | 4.4 | 3.50 | 16,680 | 161 | 0% | service |
| 4 | NpgsqlRest 3.21 JIT · SQL files | 57,336 | 1.31 | 5.2 | 3.59 | 15,983 | 134 | 0% | service |
| 5 | NpgsqlRest 3.21 JIT · functions | 57,280 | 1.37 | 4.5 | 3.53 | 16,230 | 131 | 0% | service |
| 6 | NpgsqlRest 4.1 JIT · functions | 57,264 | 1.32 | 4.7 | 3.16 | 18,142 | 93 | 0% | — |
| 7 | NpgsqlRest 4.1 JIT · SQL files | 57,187 | 1.35 | 4.6 | 3.12 | 18,352 | 101 | 0% | — |
| 8 | Deno 2.9 | 56,615 | 1.36 | 4.1 | 3.54 | 16,006 | 317 | 0% | service |
| 9 | .NET 10 · plain Npgsql | 56,471 | 1.40 | 4.4 | 3.58 | 15,774 | 90 | 0% | service |
| 10 | .NET 10 · Dapper | 54,262 | 1.45 | 4.5 | 3.52 | 15,396 | 108 | 0% | service |
| 11 | NpgsqlRest 3.21 AOT · functions | 53,859 | 1.49 | 4.4 | 3.60 | 14,975 | 72 | 0% | service |
| 12 | NpgsqlRest 4.1 AOT · functions | 51,786 | 1.52 | 5.0 | 3.46 | 14,955 | 48 | 0% | service |
| 13 | NpgsqlRest 3.21 AOT · SQL files | 51,417 | 1.37 | 7.6 | 3.56 | 14,437 | 81 | 0% | service |
| 14 | .NET 11 · Dapper | 50,728 | 1.59 | 4.8 | 3.50 | 14,484 | 114 | 0% | service |
| 15 | NpgsqlRest 4.1 AOT · SQL files | 49,846 | 1.36 | 8.2 | 3.36 | 14,856 | 61 | 0% | — |
| 16 | .NET 11 · plain Npgsql | 49,416 | 1.42 | 7.6 | 3.20 | 15,438 | 91 | 0% | — |
| 17 | Actix-web 4.20 (Rust) | 45,486 | 1.82 | 4.0 | 3.55 | 12,795 | 31 | 0% | service |
| 18 | Axum 0.8 (Rust) | 44,570 | 1.90 | 4.2 | 3.53 | 12,628 | 19 | 0% | service |
| 19 | Fastify 5.12 | 41,679 | 1.96 | 4.3 | 3.62 | 11,507 | 402 | 0% | service |
| 20 | Spring Boot 4.2 (Java 25) | 36,662 | 1.87 | 12.0 | 3.59 | 10,212 | 1,161 | 0% | service |
| 21 | Express 5.3 | 29,164 | 2.90 | 5.2 | 3.83 | 7,617 | 433 | 0% | service |
| 22 | Swoole 6.2 (PHP) | 26,918 | 3.47 | 4.5 | 3.66 | 7,357 | 72 | 0% | service |
| 23 | NestJS 12.6 | 26,905 | 3.19 | 5.4 | 3.75 | 7,169 | 471 | 0% | service |
| 24 | .NET 11 · EF Core | 15,730 | 5.52 | 11.6 | 3.78 | 4,165 | 153 | 0% | service |
| 25 | .NET 10 · EF Core | 15,376 | 5.77 | 10.5 | 3.83 | 4,017 | 143 | 0% | service |
| 26 | FastAPI 0.165 | 11,629 | 7.42 | 14.8 | 3.83 | 3,038 | 291 | 0% | service |
| 27 | PostGraphile 5.2 (GraphQL) | 11,505 | 6.99 | 24.8 | 3.84 | 2,994 | 851 | 0% | service |
| 28 | PostgREST 16.6 | 7,655 | 12.67 | 14.5 | 3.05 | 2,511 | 83 | 0% | — |
| 29 | Hasura 2.50 (GraphQL) | 3,824 | 25.61 | 32.8 | 2.19 | 1,746 | 194 | 0% | — |
| 30 | Django 6.1 | 2,573 | 36.61 | 52.2 | 3.38 | 761 | 354 | 0% | — |
| 31 | Laravel Octane 13.43 | 1,991 | 41.92 | 92.9 | 3.67 | 542 | 561 | 0% | service |

"CPU cores used" is the average CPU of the service during the test (it may use 4). "Time in PostgreSQL" is the share of an average request that PostgreSQL spent executing the statement.

:::

## All tests of this kind

Requests per second of every service in every test of this kind. Each column is one test; a higher number is better.

| Service | 100 users | 200 users | 500 users |
|:---|---:|---:|---:|
| Go 1.27 · net/http | **61,391** | **60,527** | 57,275 |
| Gin 1.12 (Go) | 60,090 | 59,671 | 56,625 |
| Bun 1.4 | 58,354 | 57,420 | 58,259 |
| NpgsqlRest 3.21 JIT · SQL files | 57,336 | 55,997 | 53,114 |
| NpgsqlRest 3.21 JIT · functions | 57,280 | 56,451 | 53,431 |
| NpgsqlRest 4.1 JIT · functions | 57,264 | 58,886 | 54,156 |
| NpgsqlRest 4.1 JIT · SQL files | 57,187 | 56,831 | 53,733 |
| Deno 2.9 | 56,615 | 58,540 | **61,197** |
| .NET 10 · plain Npgsql | 56,471 | 55,478 | 53,188 |
| .NET 10 · Dapper | 54,262 | 55,823 | 50,779 |
| NpgsqlRest 3.21 AOT · functions | 53,859 | 54,789 | 50,341 |
| NpgsqlRest 4.1 AOT · functions | 51,786 | 51,613 | 49,187 |
| NpgsqlRest 3.21 AOT · SQL files | 51,417 | 54,475 | 50,419 |
| .NET 11 · Dapper | 50,728 | 49,848 | 46,909 |
| NpgsqlRest 4.1 AOT · SQL files | 49,846 | 52,300 | 49,539 |
| .NET 11 · plain Npgsql | 49,416 | 51,353 | 48,841 |
| Actix-web 4.20 (Rust) | 45,486 | 48,081 | 47,664 |
| Axum 0.8 (Rust) | 44,570 | 50,384 | 49,728 |
| Fastify 5.12 | 41,679 | 43,180 | 39,824 |
| Spring Boot 4.2 (Java 25) | 36,662 | 35,337 | 32,348 |
| Express 5.3 | 29,164 | 29,808 | 28,517 |
| Swoole 6.2 (PHP) | 26,918 | 27,390 | 27,246 |
| NestJS 12.6 | 26,905 | 27,050 | 26,022 |
| .NET 11 · EF Core | 15,730 | 15,962 | 15,132 |
| .NET 10 · EF Core | 15,376 | 15,701 | 15,672 |
| FastAPI 0.165 | 11,629 | 11,815 | 11,556 |
| PostGraphile 5.2 (GraphQL) | 11,505 | 11,233 | 11,188 |
| PostgREST 16.6 | 7,655 | 7,261 | 6,807 |
| Hasura 2.50 (GraphQL) | 3,824 | 3,665 | 3,483 |
| Django 6.1 | 2,573 | 2,477 | 2,416 |
| Laravel Octane 13.43 | 1,991 | 1,993 | 2,006 |

**Bold** is the best of the column. ᵏ the load generator was out of CPU in that test and the service was not; ᵖ the same for PostgreSQL.


---

**Previous:** [← Data Types](/blog/benchmarks-2026-11/data-types) · **Next:** [POST Body →](/blog/benchmarks-2026-11/post-body)
