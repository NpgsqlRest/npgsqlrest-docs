---
layout: doc
outline: [2, 3]
pageClass: bench-page
date: "2026-11-28"
title: "Many Parameters: Twenty Values in the Query String — Benchmark, November 2026"
titleTemplate: NpgsqlRest
description: "Many parameters: all 31 services ranked in the November 2026 PostgreSQL REST API benchmark, with latency, CPU, memory and time in PostgreSQL."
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

# Many Parameters: Twenty Values in the Query String

<p class="blog-meta">
<span class="tag">Benchmark</span> · <span class="tag">November 2026</span> · <span class="tag">Many parameters</span>
</p>

::: warning Before you trust these numbers
- **The author of NpgsqlRest runs this benchmark**, and NpgsqlRest is one of the services in it.
- **The analysis was written with AI assistance** from the raw data, then reviewed and edited.
- **Every test ran once, on one machine.** Treat differences of a few percent as a tie.
- **Everything is public so you can check it:** [the code of every service](/blog/benchmarks-2026-11/services#the-code-that-ran), [the data, and everything that went wrong](/blog/benchmarks-2026-11/data), and how to [run it yourself](/blog/benchmarks-2026-11/data#run-it-yourself). Corrections and pull requests are welcome.
:::

<BenchFilter />

## What this test does

The service receives 20 parameters in the query string (texts, integers, booleans and numerics, five of each kind in turn), passes them to a function and returns a count and a checksum. The response is tiny; the work is in parsing, converting and binding twenty values.

It is run at 50, 100 and 200 users at the same time.

**The code that ran:** the load script [scenarios/many-params.js](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/_k6/scripts/scenarios/many-params.js), the PostgreSQL function in [init.sql](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/_postgres/init.sql) (for the NpgsqlRest SQL file services: [perf-many-params.sql](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/_sql_files/perf-many-params.sql)), and each service's own source, linked from [Every Service, One Scorecard](/blog/benchmarks-2026-11/services#the-code-that-ran).

::: tip How to read the charts
- **A bar is requests answered per second.** Longer is faster. The fastest service is at the top.
- **A "k6 limit" or "PG limit" tag** means the load generator (k6, the tool that sends the requests) or the database ran out of CPU before the service did. That service could have gone faster than its bar shows.
- **The Highlight buttons** above keep one platform highlighted in every chart of the series.
:::

## What the numbers say

- **Go or Gin is first in every test**, about 12% ahead of Bun in third place.
- **The service is the limit in almost every test here**, so this is one of the cleanest comparisons of the series: twenty conversions per request is work that stays in the service.
- **Parsing parameters is where the generated APIs differ most from each other.** NpgsqlRest 4.1 (JIT, SQL files) does 43,266 requests per second, PostgREST 4,143, Hasura 2,873.


Of the 93 tests on this page, the service was out of CPU in **84**, the load generator in **0**, PostgreSQL in **0**, and nothing in **9** (in those, the number of users set the pace, not a lack of CPU). A throughput number says how much a service can carry only where the service itself was out of CPU.

## Compare the services

**Pick a test with the buttons.** Choose the number of users, and what to look at: requests per second, how slow the slowest requests are, memory, or requests per CPU core. The chart starts on the main test of this kind (50 users), which the summary tables of the series use.

<BenchExplorer :tests='[{"u":50,"p":null,"rows":[["Gin 1.12 (Go)","Go","",50908,2.8,32,14467],["Go 1.27 · net/http","Go","",50754,2.9,34,14439],["Bun 1.4","Bun & Deno","",45455,2.9,162,12618],[".NET 10 · plain Npgsql",".NET","",43925,2.6,254,11887],["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","",43266,4.6,191,13267],["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","",41444,2.6,394,11072],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","",41129,4.5,194,12498],["Actix-web 4.20 (Rust)","Rust","",40688,1.9,82,11116],["Axum 0.8 (Rust)","Rust","",40309,1.8,37,11379],["Deno 2.9","Bun & Deno","",40023,2.2,390,10765],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","",39809,2.6,367,10684],[".NET 11 · plain Npgsql",".NET","",39344,4.5,281,11892],[".NET 10 · Dapper",".NET","",38647,7.0,275,10270],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","",37220,7.9,347,9923],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","",37165,2.9,118,10146],["Fastify 5.12","Node.js","",37037,2.2,541,9933],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","",37022,2.7,305,10106],[".NET 11 · Dapper",".NET","",37020,3.3,280,10522],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","",36158,6.7,190,10427],["Express 5.3","Node.js","",26353,2.9,613,6964],["NestJS 12.6","Node.js","",24009,3.0,672,6465],["Swoole 6.2 (PHP)","PHP","",21563,2.7,140,5807],["Spring Boot 4.2 (Java 25)","Java","",17658,6.1,1302,4663],[".NET 11 · EF Core",".NET","",13653,7.0,294,3639],[".NET 10 · EF Core",".NET","",12934,12.5,290,3381],["PostGraphile 5.2 (GraphQL)","GraphQL","",9483,10.4,1120,2474],["FastAPI 0.165","Python","",6776,9.0,296,1733],["PostgREST 16.6","PostgREST","",4143,16.9,65,1597],["Hasura 2.50 (GraphQL)","GraphQL","",2873,23.7,203,1251],["Django 6.1","Python","",2403,32.4,472,689],["Laravel Octane 13.43","PHP","",1639,58.2,883,429]]},{"u":100,"p":null,"rows":[["Go 1.27 · net/http","Go","",52709,5.7,46,14669],["Gin 1.12 (Go)","Go","",52254,5.8,45,14649],["Bun 1.4","Bun & Deno","",47042,5.0,169,12640],["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","",46733,5.1,133,13013],[".NET 10 · plain Npgsql",".NET","",46445,6.1,226,12349],["Deno 2.9","Bun & Deno","",44255,4.8,395,12006],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","",43952,7.0,197,12378],["Actix-web 4.20 (Rust)","Rust","",43327,4.3,83,11751],[".NET 11 · plain Npgsql",".NET","",43314,5.2,127,12305],["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","",42990,5.0,365,11864],["Axum 0.8 (Rust)","Rust","",41837,4.4,20,11343],[".NET 10 · Dapper",".NET","",41816,5.0,164,11258],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","",40181,10.9,394,10547],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","",39869,5.2,129,10660],["Fastify 5.12","Node.js","",39294,4.5,544,10367],[".NET 11 · Dapper",".NET","",39239,5.3,202,10711],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","",39038,10.1,167,10367],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","",38136,8.0,203,10199],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","",37864,5.5,110,10088],["Express 5.3","Node.js","",27431,5.4,615,7165],["NestJS 12.6","Node.js","",25019,5.8,480,6683],["Swoole 6.2 (PHP)","PHP","",21640,5.8,140,5584],["Spring Boot 4.2 (Java 25)","Java","",17796,13.2,1308,4621],[".NET 11 · EF Core",".NET","",13914,13.3,229,3659],[".NET 10 · EF Core",".NET","",13431,11.7,227,3557],["PostGraphile 5.2 (GraphQL)","GraphQL","",8770,41.4,768,2273],["FastAPI 0.165","Python","",7143,22.3,296,1858],["PostgREST 16.6","PostgREST","",4126,29.3,71,1586],["Hasura 2.50 (GraphQL)","GraphQL","",2769,43.5,202,1218],["Django 6.1","Python","",2311,57.6,481,652],["Laravel Octane 13.43","PHP","",1638,116.2,897,427]]},{"u":200,"p":null,"rows":[["Go 1.27 · net/http","Go","",51700,10.1,50,14457],["Gin 1.12 (Go)","Go","",51464,10.2,48,14246],[".NET 10 · plain Npgsql",".NET","",48111,9.5,125,13323],["Bun 1.4","Bun & Deno","",47048,9.8,168,12584],["Deno 2.9","Bun & Deno","",46601,9.5,401,12231],["Axum 0.8 (Rust)","Rust","",46533,9.1,22,12610],["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","",45912,9.8,141,13021],["Actix-web 4.20 (Rust)","Rust","",45528,9.2,83,12124],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","",43811,12.4,196,12498],["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","",43278,9.8,323,11455],[".NET 11 · plain Npgsql",".NET","",43100,10.1,133,12148],[".NET 10 · Dapper",".NET","",43027,9.9,112,11550],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","",41578,10.0,381,11018],["Fastify 5.12","Node.js","",40165,9.8,524,10839],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","",39583,12.7,163,10470],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","",39553,10.3,131,10936],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","",39484,10.1,206,10540],[".NET 11 · Dapper",".NET","",38777,10.4,202,10783],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","",38522,10.4,128,10657],["Express 5.3","Node.js","",28117,10.6,415,7480],["NestJS 12.6","Node.js","",25184,11.2,486,6361],["Swoole 6.2 (PHP)","PHP","",21835,10.8,142,5655],["Spring Boot 4.2 (Java 25)","Java","",17830,24.6,1589,4631],[".NET 11 · EF Core",".NET","",13804,35.0,230,3615],[".NET 10 · EF Core",".NET","",13516,27.2,244,3526],["PostGraphile 5.2 (GraphQL)","GraphQL","",8792,68.4,786,2276],["FastAPI 0.165","Python","",7245,64.5,298,1874],["PostgREST 16.6","PostgREST","",4066,54.9,86,1554],["Hasura 2.50 (GraphQL)","GraphQL","",2674,83.9,206,1150],["Django 6.1","Python","",2283,106.6,507,650],["Laravel Octane 13.43","PHP","",1650,500.9,910,426]]}]' :users="50" code-for="Many parameters" id="maams" />

At 50 users at the same time, **Gin 1.12 (Go)** is first with 50,908 requests per second, 0.3% ahead of Go 1.27 · net/http. 2 of the 31 services are within 10% of the leader, and the slowest does 1,639.

### The best of each platform

The fastest service of every platform in the main test (50 users). "Compared with the fastest" is its requests per second as a percentage of the service in first place.

| Platform | Its fastest service | Place among the 31 | Requests per second | Compared with the fastest | Its code |
|:---|:---|---:|---:|---:|:---|
| Go | Gin 1.12 (Go) | 1 | 50,908 | 100% | [main.go](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/gin-app-v1.12.0/main.go) |
| Bun & Deno | Bun 1.4 | 3 | 45,455 | 89% | [app.ts](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/bun-app-v1.4.5/app.ts) |
| .NET | .NET 10 · plain Npgsql | 4 | 43,925 | 86% | [Program.cs](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/net10-minapi-npgsql-jit/Program.cs) |
| NpgsqlRest | NpgsqlRest 4.1 JIT · SQL files | 5 | 43,266 | 85% | [appsettings.json](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/npgsqlrest-file-jit-v4.1.0/appsettings.json) |
| Rust | Actix-web 4.20 (Rust) | 8 | 40,688 | 80% | [main.rs](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/rust-app-v1.100.0/src/main.rs) |
| Node.js | Fastify 5.12 | 16 | 37,037 | 73% | [app.js](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/fastify-app-v5.12.8/app.js) |
| PHP | Swoole 6.2 (PHP) | 22 | 21,563 | 42% | [server.php](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/swoole-php-app-v6.2.6/server.php) |
| Java | Spring Boot 4.2 (Java 25) | 23 | 17,658 | 35% | [Application.java](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/java25-spring-boot-v4.2.0/src/main/java/com/example/demo/Application.java) |
| GraphQL | PostGraphile 5.2 (GraphQL) | 26 | 9,483 | 19% | [graphile.config.mjs](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/postgraphile-v5.2.1/graphile.config.mjs) |
| Python | FastAPI 0.165 | 27 | 6,776 | 13% | [app.py](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/fastapi-app-v0.165.0/app.py) |
| PostgREST | PostgREST 16.6 | 28 | 4,143 | 8% | [postgrest.conf](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/postgrest-v16.6/postgrest.conf) |

### Every measurement of the main test

::: details Latency, CPU, memory and time in PostgreSQL for all 31 services

| # | Service | Requests/s | Median ms | p99 ms | CPU cores used | Requests/s per core | Peak memory MB | Time in PostgreSQL | Out of CPU |
|---:|:---|---:|---:|---:|---:|---:|---:|---:|:---|
| 1 | Gin 1.12 (Go) | 50,908 | 0.70 | 2.8 | 3.52 | 14,467 | 32 | 3% | service |
| 2 | Go 1.27 · net/http | 50,754 | 0.70 | 2.9 | 3.52 | 14,439 | 34 | 4% | service |
| 3 | Bun 1.4 | 45,455 | 0.87 | 2.9 | 3.60 | 12,618 | 162 | 3% | service |
| 4 | .NET 10 · plain Npgsql | 43,925 | 0.90 | 2.6 | 3.70 | 11,887 | 254 | 0% | service |
| 5 | NpgsqlRest 4.1 JIT · SQL files | 43,266 | 0.79 | 4.6 | 3.26 | 13,267 | 191 | 0% | — |
| 6 | NpgsqlRest 3.21 JIT · SQL files | 41,444 | 0.98 | 2.6 | 3.74 | 11,072 | 394 | 0% | service |
| 7 | NpgsqlRest 4.1 JIT · functions | 41,129 | 0.85 | 4.5 | 3.29 | 12,498 | 194 | 0% | — |
| 8 | Actix-web 4.20 (Rust) | 40,688 | 1.01 | 1.9 | 3.66 | 11,116 | 82 | 0% | service |
| 9 | Axum 0.8 (Rust) | 40,309 | 1.06 | 1.8 | 3.54 | 11,379 | 37 | 0% | service |
| 10 | Deno 2.9 | 40,023 | 1.06 | 2.2 | 3.72 | 10,765 | 390 | 3% | service |
| 11 | NpgsqlRest 3.21 JIT · functions | 39,809 | 1.02 | 2.6 | 3.73 | 10,684 | 367 | 0% | service |
| 12 | .NET 11 · plain Npgsql | 39,344 | 0.91 | 4.5 | 3.31 | 11,892 | 281 | 0% | — |
| 13 | .NET 10 · Dapper | 38,647 | 0.90 | 7.0 | 3.76 | 10,270 | 275 | 0% | service |
| 14 | NpgsqlRest 3.21 AOT · SQL files | 37,220 | 0.92 | 7.9 | 3.75 | 9,923 | 347 | 0% | service |
| 15 | NpgsqlRest 4.1 AOT · functions | 37,165 | 1.08 | 2.9 | 3.66 | 10,146 | 118 | 0% | service |
| 16 | Fastify 5.12 | 37,037 | 1.21 | 2.2 | 3.73 | 9,933 | 541 | 0% | service |
| 17 | NpgsqlRest 3.21 AOT · functions | 37,022 | 1.11 | 2.7 | 3.66 | 10,106 | 305 | 0% | service |
| 18 | .NET 11 · Dapper | 37,020 | 1.08 | 3.3 | 3.52 | 10,522 | 280 | 0% | service |
| 19 | NpgsqlRest 4.1 AOT · SQL files | 36,158 | 0.93 | 6.7 | 3.47 | 10,427 | 190 | 0% | service |
| 20 | Express 5.3 | 26,353 | 1.63 | 2.9 | 3.78 | 6,964 | 613 | 0% | service |
| 21 | NestJS 12.6 | 24,009 | 1.73 | 3.0 | 3.71 | 6,465 | 672 | 0% | service |
| 22 | Swoole 6.2 (PHP) | 21,563 | 2.09 | 2.7 | 3.71 | 5,807 | 140 | 0% | service |
| 23 | Spring Boot 4.2 (Java 25) | 17,658 | 2.47 | 6.1 | 3.79 | 4,663 | 1,302 | 2% | service |
| 24 | .NET 11 · EF Core | 13,653 | 3.05 | 7.0 | 3.75 | 3,639 | 294 | 0% | service |
| 25 | .NET 10 · EF Core | 12,934 | 2.82 | 12.5 | 3.83 | 3,381 | 290 | 0% | service |
| 26 | PostGraphile 5.2 (GraphQL) | 9,483 | 4.26 | 10.4 | 3.83 | 2,474 | 1,120 | 1% | service |
| 27 | FastAPI 0.165 | 6,776 | 6.89 | 9.0 | 3.91 | 1,733 | 296 | 0% | service |
| 28 | PostgREST 16.6 | 4,143 | 11.09 | 16.9 | 2.59 | 1,597 | 65 | 1% | — |
| 29 | Hasura 2.50 (GraphQL) | 2,873 | 16.91 | 23.7 | 2.30 | 1,251 | 203 | 0% | — |
| 30 | Django 6.1 | 2,403 | 19.32 | 32.4 | 3.49 | 689 | 472 | 0% | service |
| 31 | Laravel Octane 13.43 | 1,639 | 25.69 | 58.2 | 3.82 | 429 | 883 | 0% | service |

"CPU cores used" is the average CPU of the service during the test (it may use 4). "Time in PostgreSQL" is the share of an average request that PostgreSQL spent executing the statement.

:::

## All tests of this kind

Requests per second of every service in every test of this kind. Each column is one test; a higher number is better.

| Service | 50 users | 100 users | 200 users |
|:---|---:|---:|---:|
| Gin 1.12 (Go) | **50,908** | 52,254 | 51,464 |
| Go 1.27 · net/http | 50,754 | **52,709** | **51,700** |
| Bun 1.4 | 45,455 | 47,042 | 47,048 |
| .NET 10 · plain Npgsql | 43,925 | 46,445 | 48,111 |
| NpgsqlRest 4.1 JIT · SQL files | 43,266 | 46,733 | 45,912 |
| NpgsqlRest 3.21 JIT · SQL files | 41,444 | 42,990 | 43,278 |
| NpgsqlRest 4.1 JIT · functions | 41,129 | 43,952 | 43,811 |
| Actix-web 4.20 (Rust) | 40,688 | 43,327 | 45,528 |
| Axum 0.8 (Rust) | 40,309 | 41,837 | 46,533 |
| Deno 2.9 | 40,023 | 44,255 | 46,601 |
| NpgsqlRest 3.21 JIT · functions | 39,809 | 40,181 | 41,578 |
| .NET 11 · plain Npgsql | 39,344 | 43,314 | 43,100 |
| .NET 10 · Dapper | 38,647 | 41,816 | 43,027 |
| NpgsqlRest 3.21 AOT · SQL files | 37,220 | 39,038 | 39,583 |
| NpgsqlRest 4.1 AOT · functions | 37,165 | 37,864 | 38,522 |
| Fastify 5.12 | 37,037 | 39,294 | 40,165 |
| NpgsqlRest 3.21 AOT · functions | 37,022 | 38,136 | 39,484 |
| .NET 11 · Dapper | 37,020 | 39,239 | 38,777 |
| NpgsqlRest 4.1 AOT · SQL files | 36,158 | 39,869 | 39,553 |
| Express 5.3 | 26,353 | 27,431 | 28,117 |
| NestJS 12.6 | 24,009 | 25,019 | 25,184 |
| Swoole 6.2 (PHP) | 21,563 | 21,640 | 21,835 |
| Spring Boot 4.2 (Java 25) | 17,658 | 17,796 | 17,830 |
| .NET 11 · EF Core | 13,653 | 13,914 | 13,804 |
| .NET 10 · EF Core | 12,934 | 13,431 | 13,516 |
| PostGraphile 5.2 (GraphQL) | 9,483 | 8,770 | 8,792 |
| FastAPI 0.165 | 6,776 | 7,143 | 7,245 |
| PostgREST 16.6 | 4,143 | 4,126 | 4,066 |
| Hasura 2.50 (GraphQL) | 2,873 | 2,769 | 2,674 |
| Django 6.1 | 2,403 | 2,311 | 2,283 |
| Laravel Octane 13.43 | 1,639 | 1,638 | 1,650 |

**Bold** is the best of the column. ᵏ the load generator was out of CPU in that test and the service was not; ᵖ the same for PostgreSQL.


---

**Previous:** [← Large Payload](/blog/benchmarks-2026-11/large-payload) · **Next:** [Tables →](/blog/benchmarks-2026-11/tables)
