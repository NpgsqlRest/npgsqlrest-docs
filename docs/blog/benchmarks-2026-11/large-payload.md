---
layout: doc
outline: [2, 3]
pageClass: bench-page
date: "2026-11-28"
title: "Large Payload: 100 KB and 500 KB Responses — Benchmark, November 2026"
titleTemplate: NpgsqlRest
description: "Large payload: all 31 services ranked in the November 2026 PostgreSQL REST API benchmark, with latency, CPU, memory and time in PostgreSQL."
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

# Large Payload: 100 KB and 500 KB Responses

<p class="blog-meta">
<span class="tag">Benchmark</span> · <span class="tag">November 2026</span> · <span class="tag">Large payload</span>
</p>

::: warning Before you trust these numbers
- **The author of NpgsqlRest runs this benchmark**, and NpgsqlRest is one of the services in it.
- **The analysis was written with AI assistance** from the raw data, then reviewed and edited.
- **Every test ran once, on one machine.** Treat differences of a few percent as a tie.
- **Everything is public so you can check it:** [the code of every service](/blog/benchmarks-2026-11/services#the-code-that-ran), [the data, and everything that went wrong](/blog/benchmarks-2026-11/data), and how to [run it yourself](/blog/benchmarks-2026-11/data#run-it-yourself). Corrections and pull requests are welcome.
:::

<BenchFilter />

## What this test does

The service calls a function that returns one row with a text column of 100 KB or 500 KB. One response is as large as hundreds of ordinary ones, so this measures how a service moves a lot of bytes: whether it streams them to the client as they arrive from the database or builds the whole response in memory first.

It is run at 25 and 50 users at the same time. This is the kind of test with the largest differences between versions of the same software, and the one where memory use tells as much as throughput (see [Resources](./resources)).

**The code that ran:** the load script [scenarios/large-payload.js](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/_k6/scripts/scenarios/large-payload.js), the PostgreSQL function in [init.sql](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/_postgres/init.sql) (for the NpgsqlRest SQL file services: [perf-large-payload.sql](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/_sql_files/perf-large-payload.sql)), and each service's own source, linked from [Every Service, One Scorecard](/blog/benchmarks-2026-11/services#the-code-that-ran).

::: tip How to read the charts
- **A bar is requests answered per second.** Longer is faster. The fastest service is at the top.
- **A "k6 limit" or "PG limit" tag** means the load generator (k6, the tool that sends the requests) or the database ran out of CPU before the service did. That service could have gone faster than its bar shows.
- **The Highlight buttons** above keep one platform highlighted in every chart of the series.
:::

## What the numbers say

- **NpgsqlRest 4.1 takes the first two places in the main test**, and four of the first five. Version 4.1 streams the response to the client as it arrives from PostgreSQL; version 3.21 built it in memory first.
- **The same software, 3.3 times faster.** NpgsqlRest 3.21 (AOT, functions) does 2,574 requests per second here and 4.1 does 8,371. It is the largest change between two versions of any service in this round.
- **At 500 KB PostgreSQL becomes the limit** for the fastest services (the **PG limit** tag): producing half a megabyte of text costs the database more than forwarding it costs the service.
- **FastAPI is first at 500 KB**, its best result in the series by far.


Of the 124 tests on this page, the service was out of CPU in **24**, the load generator in **0**, PostgreSQL in **14**, and nothing in **86** (in those, the number of users set the pace, not a lack of CPU). A throughput number says how much a service can carry only where the service itself was out of CPU.

## Compare the services

**Pick a test with the buttons.** Choose the number of users and the size, and what to look at: requests per second, how slow the slowest requests are, memory, or requests per CPU core. The chart starts on the main test of this kind (25 users, 100 KB), which the summary tables of the series use.

<BenchExplorer :tests='[{"u":25,"p":100,"rows":[["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","",8786,4.4,131,3639],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","",8617,4.4,64,3512],["Fastify 5.12","Node.js","",8584,4.6,639,3670],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","",8528,4.5,121,3835],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","",8371,4.5,52,3690],["Axum 0.8 (Rust)","Rust","",8289,4.4,37,3140],["Deno 2.9","Bun & Deno","",8273,4.6,464,2946],["Go 1.27 · net/http","Go","",8251,5.1,34,2728],["Actix-web 4.20 (Rust)","Rust","",8118,4.4,49,3438],["NestJS 12.6","Node.js","",7891,4.8,746,2632],["Gin 1.12 (Go)","Go","",7670,5.7,39,2498],["Express 5.3","Node.js","",7575,6.8,659,2547],["FastAPI 0.165","Python","",6860,4.4,218,1924],["Bun 1.4","Bun & Deno","",6840,6.7,207,2268],[".NET 10 · Dapper",".NET","",6565,9.1,130,2131],["Swoole 6.2 (PHP)","PHP","",6419,5.4,94,2310],[".NET 10 · plain Npgsql",".NET","",6163,9.1,113,2285],[".NET 11 · plain Npgsql",".NET","",5762,9.6,135,2484],[".NET 11 · Dapper",".NET","",5747,9.6,125,2426],["PostGraphile 5.2 (GraphQL)","GraphQL","",5549,14.7,1309,1557],["Hasura 2.50 (GraphQL)","GraphQL","",4439,8.5,624,1450],[".NET 10 · EF Core",".NET","",4309,12.2,164,1432],["PostgREST 16.6","PostgREST","",4211,8.8,88,1693],[".NET 11 · EF Core",".NET","",4009,13.4,157,1512],["Spring Boot 4.2 (Java 25)","Java","",3342,11.2,1280,1016],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","",3289,17.0,177,1165],["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","",3210,17.5,167,1127],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","",2574,19.6,100,1191],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","",2446,20.4,102,1169],["Django 6.1","Python","",2039,18.5,288,592],["Laravel Octane 13.43","PHP","",1374,32.3,845,362]]},{"u":25,"p":500,"rows":[["FastAPI 0.165","Python","",2441,12.3,296,1069],["Go 1.27 · net/http","Go","",2283,15.7,56,746],["Actix-web 4.20 (Rust)","Rust","",2262,15.1,136,1284],["Axum 0.8 (Rust)","Rust","",2253,15.5,130,973],["Gin 1.12 (Go)","Go","",2235,16.6,67,754],["Fastify 5.12","Node.js","",2127,21.2,625,845],[".NET 11 · plain Npgsql",".NET","",2065,17.8,243,881],[".NET 11 · Dapper",".NET","",2017,18.8,202,825],["Deno 2.9","Bun & Deno","",2016,21.7,406,740],[".NET 11 · EF Core",".NET","",1996,18.3,266,758],[".NET 10 · Dapper",".NET","",1992,18.7,223,722],[".NET 10 · plain Npgsql",".NET","",1981,18.7,238,720],["Bun 1.4","Bun & Deno","",1963,22.0,292,689],["Swoole 6.2 (PHP)","PHP","",1840,20.6,143,765],[".NET 10 · EF Core",".NET","",1809,20.4,239,607],["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","",1790,25.0,182,659],["Hasura 2.50 (GraphQL)","GraphQL","",1787,18.7,2571,863],["Express 5.3","Node.js","",1754,27.4,663,576],["NestJS 12.6","Node.js","",1591,34.7,741,505],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","",1558,24.9,170,619],["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","",1391,33.4,366,448],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","",1387,32.2,326,457],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","",1253,29.8,97,638],["PostGraphile 5.2 (GraphQL)","GraphQL","",1252,49.8,896,372],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","",1251,29.8,99,638],["PostgREST 16.6","PostgREST","",1227,26.4,132,782],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","",988,44.1,223,406],["Django 6.1","Python","",865,39.0,509,260],["Laravel Octane 13.43","PHP","",853,47.7,889,241],["Spring Boot 4.2 (Java 25)","Java","",722,53.5,1296,226],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","",673,50.0,207,359]]},{"u":50,"p":100,"rows":[["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","p",10765,8.6,131,4195],["Fastify 5.12","Node.js","p",10754,8.5,658,3749],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","p",10678,8.7,128,4070],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","p",10604,8.7,65,3994],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","p",10522,8.6,70,4166],["Go 1.27 · net/http","Go","",10086,9.8,52,2894],["Axum 0.8 (Rust)","Rust","p",10074,9.2,35,3338],["NestJS 12.6","Node.js","",10019,8.1,747,2809],["Actix-web 4.20 (Rust)","Rust","p",9954,9.0,54,3643],["Deno 2.9","Bun & Deno","",9821,8.7,464,2866],["Gin 1.12 (Go)","Go","",9421,12.6,58,2731],["Express 5.3","Node.js","",9306,16.1,677,2643],["Swoole 6.2 (PHP)","PHP","",8525,7.9,95,2322],["Bun 1.4","Bun & Deno","",8281,11.2,230,2283],[".NET 10 · plain Npgsql",".NET","",8045,12.8,146,2509],[".NET 11 · plain Npgsql",".NET","",7892,14.2,179,2667],[".NET 11 · Dapper",".NET","",7828,14.6,174,2608],["FastAPI 0.165","Python","",7688,7.7,285,2047],[".NET 10 · Dapper",".NET","",7534,12.9,156,2429],["PostGraphile 5.2 (GraphQL)","GraphQL","",5920,34.7,1270,1543],[".NET 11 · EF Core",".NET","",5397,19.2,203,1713],[".NET 10 · EF Core",".NET","",5348,16.5,207,1635],["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","",4802,33.2,269,1462],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","",4750,32.7,254,1418],["PostgREST 16.6","PostgREST","",4700,15.7,91,1590],["Spring Boot 4.2 (Java 25)","Java","",3770,21.3,1288,1033],["Hasura 2.50 (GraphQL)","GraphQL","",3270,19.9,365,1320],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","",3262,40.8,151,1297],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","",3241,39.2,140,1281],["Django 6.1","Python","",2021,46.9,497,588],["Laravel Octane 13.43","PHP","",1399,60.3,858,373]]},{"u":50,"p":500,"rows":[["FastAPI 0.165","Python","p",2780,26.7,299,1000],["Go 1.27 · net/http","Go","",2635,33.6,80,764],["Gin 1.12 (Go)","Go","",2589,38.2,98,757],["Actix-web 4.20 (Rust)","Rust","p",2476,35.9,137,1265],["Axum 0.8 (Rust)","Rust","p",2472,36.4,133,1004],[".NET 11 · Dapper",".NET","p",2385,36.2,319,856],[".NET 11 · plain Npgsql",".NET","p",2377,36.3,341,845],["Fastify 5.12","Node.js","",2338,42.4,761,772],[".NET 10 · plain Npgsql",".NET","",2325,36.5,317,802],["Bun 1.4","Bun & Deno","",2300,35.7,282,670],[".NET 11 · EF Core",".NET","",2284,38.5,348,725],[".NET 10 · Dapper",".NET","",2279,37.8,289,741],["Swoole 6.2 (PHP)","PHP","",2256,36.8,146,701],["Deno 2.9","Bun & Deno","",2170,47.5,460,681],["Express 5.3","Node.js","",2004,48.9,724,593],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","",1905,58.1,179,675],["Hasura 2.50 (GraphQL)","GraphQL","p",1890,40.1,1306,826],[".NET 10 · EF Core",".NET","",1831,44.7,312,638],["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","",1791,48.7,224,640],["NestJS 12.6","Node.js","",1763,58.3,810,494],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","",1752,49.7,204,625],["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","",1576,64.1,542,476],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","",1467,58.4,133,591],["PostGraphile 5.2 (GraphQL)","GraphQL","",1406,80.4,965,382],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","",1346,59.1,422,507],["PostgREST 16.6","PostgREST","p",1316,62.7,137,745],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","",1275,81.2,436,448],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","",1135,65.5,365,474],["Django 6.1","Python","",895,96.5,601,254],["Laravel Octane 13.43","PHP","",884,100.8,898,245],["Spring Boot 4.2 (Java 25)","Java","",757,113.4,1313,229]]}]' :users="25" code-for="Large payload" id="large" param="Size of the response" param-unit="KB" :size="100" />

At 25 users at the same time, 100 KB, **NpgsqlRest 4.1 JIT · SQL files** is first with 8,786 requests per second, 2.0% ahead of NpgsqlRest 4.1 AOT · SQL files. 9 of the 31 services are within 10% of the leader, and the slowest does 1,374.

### The best of each platform

The fastest service of every platform in the main test (25 users, 100 KB). "Compared with the fastest" is its requests per second as a percentage of the service in first place.

| Platform | Its fastest service | Place among the 31 | Requests per second | Compared with the fastest | Its code |
|:---|:---|---:|---:|---:|:---|
| NpgsqlRest | NpgsqlRest 4.1 JIT · SQL files | 1 | 8,786 | 100% | [appsettings.json](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/npgsqlrest-file-jit-v4.1.0/appsettings.json) |
| Node.js | Fastify 5.12 | 3 | 8,584 | 98% | [app.js](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/fastify-app-v5.12.8/app.js) |
| Rust | Axum 0.8 (Rust) | 6 | 8,289 | 94% | [main.rs](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/axum-app-v0.8.9/src/main.rs) |
| Bun & Deno | Deno 2.9 | 7 | 8,273 | 94% | [app.ts](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/deno-app-v2.9.8/app.ts) |
| Go | Go 1.27 · net/http | 8 | 8,251 | 94% | [main.go](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/go-app-v1.27/main.go) |
| Python | FastAPI 0.165 | 13 | 6,860 | 78% | [app.py](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/fastapi-app-v0.165.0/app.py) |
| .NET | .NET 10 · Dapper | 15 | 6,565 | 75% | [Program.cs](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/net10-minapi-dapper-jit/Program.cs) |
| PHP | Swoole 6.2 (PHP) | 16 | 6,419 | 73% | [server.php](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/swoole-php-app-v6.2.6/server.php) |
| GraphQL | PostGraphile 5.2 (GraphQL) | 20 | 5,549 | 63% | [graphile.config.mjs](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/postgraphile-v5.2.1/graphile.config.mjs) |
| PostgREST | PostgREST 16.6 | 23 | 4,211 | 48% | [postgrest.conf](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/postgrest-v16.6/postgrest.conf) |
| Java | Spring Boot 4.2 (Java 25) | 25 | 3,342 | 38% | [Application.java](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/java25-spring-boot-v4.2.0/src/main/java/com/example/demo/Application.java) |

### Every measurement of the main test

::: details Latency, CPU, memory and time in PostgreSQL for all 31 services

| # | Service | Requests/s | Median ms | p99 ms | CPU cores used | Requests/s per core | Peak memory MB | Time in PostgreSQL | Out of CPU |
|---:|:---|---:|---:|---:|---:|---:|---:|---:|:---|
| 1 | NpgsqlRest 4.1 JIT · SQL files | 8,786 | 1.86 | 4.4 | 2.41 | 3,639 | 131 | 12% | — |
| 2 | NpgsqlRest 4.1 AOT · SQL files | 8,617 | 1.92 | 4.4 | 2.45 | 3,512 | 64 | 12% | — |
| 3 | Fastify 5.12 | 8,584 | 1.97 | 4.6 | 2.34 | 3,670 | 639 | 11% | — |
| 4 | NpgsqlRest 4.1 JIT · functions | 8,528 | 1.96 | 4.5 | 2.22 | 3,835 | 121 | 59% | — |
| 5 | NpgsqlRest 4.1 AOT · functions | 8,371 | 2.02 | 4.5 | 2.27 | 3,690 | 52 | 57% | — |
| 6 | Axum 0.8 (Rust) | 8,289 | 2.09 | 4.4 | 2.64 | 3,140 | 37 | 11% | — |
| 7 | Deno 2.9 | 8,273 | 2.19 | 4.6 | 2.81 | 2,946 | 464 | 43% | — |
| 8 | Go 1.27 · net/http | 8,251 | 2.09 | 5.1 | 3.02 | 2,728 | 34 | 43% | — |
| 9 | Actix-web 4.20 (Rust) | 8,118 | 2.22 | 4.4 | 2.36 | 3,438 | 49 | 10% | — |
| 10 | NestJS 12.6 | 7,891 | 2.32 | 4.8 | 3.00 | 2,632 | 746 | 10% | — |
| 11 | Gin 1.12 (Go) | 7,670 | 2.30 | 5.7 | 3.07 | 2,498 | 39 | 39% | — |
| 12 | Express 5.3 | 7,575 | 2.29 | 6.8 | 2.97 | 2,547 | 659 | 9% | — |
| 13 | FastAPI 0.165 | 6,860 | 2.85 | 4.4 | 3.57 | 1,924 | 218 | 7% | service |
| 14 | Bun 1.4 | 6,840 | 2.77 | 6.7 | 3.02 | 2,268 | 207 | 33% | — |
| 15 | .NET 10 · Dapper | 6,565 | 2.57 | 9.1 | 3.08 | 2,131 | 130 | 4% | — |
| 16 | Swoole 6.2 (PHP) | 6,419 | 3.17 | 5.4 | 2.78 | 2,310 | 94 | 8% | — |
| 17 | .NET 10 · plain Npgsql | 6,163 | 2.76 | 9.1 | 2.70 | 2,285 | 113 | 4% | — |
| 18 | .NET 11 · plain Npgsql | 5,762 | 2.81 | 9.6 | 2.32 | 2,484 | 135 | 3% | — |
| 19 | .NET 11 · Dapper | 5,747 | 2.82 | 9.6 | 2.37 | 2,426 | 125 | 3% | — |
| 20 | PostGraphile 5.2 (GraphQL) | 5,549 | 2.94 | 14.7 | 3.56 | 1,557 | 1,309 | 34% | service |
| 21 | Hasura 2.50 (GraphQL) | 4,439 | 4.25 | 8.5 | 3.06 | 1,450 | 624 | 32% | — |
| 22 | .NET 10 · EF Core | 4,309 | 4.03 | 12.2 | 3.01 | 1,432 | 164 | 3% | — |
| 23 | PostgREST 16.6 | 4,211 | 4.39 | 8.8 | 2.49 | 1,693 | 88 | 24% | — |
| 24 | .NET 11 · EF Core | 4,009 | 4.24 | 13.4 | 2.65 | 1,512 | 157 | 3% | — |
| 25 | Spring Boot 4.2 (Java 25) | 3,342 | 6.27 | 11.2 | 3.29 | 1,016 | 1,280 | 34% | — |
| 26 | NpgsqlRest 3.21 JIT · functions | 3,289 | 4.89 | 17.0 | 2.82 | 1,165 | 177 | 37% | — |
| 27 | NpgsqlRest 3.21 JIT · SQL files | 3,210 | 4.98 | 17.5 | 2.85 | 1,127 | 167 | 7% | — |
| 28 | NpgsqlRest 3.21 AOT · functions | 2,574 | 6.51 | 19.6 | 2.16 | 1,191 | 100 | 36% | — |
| 29 | NpgsqlRest 3.21 AOT · SQL files | 2,446 | 6.88 | 20.4 | 2.09 | 1,169 | 102 | 7% | — |
| 30 | Django 6.1 | 2,039 | 9.87 | 18.5 | 3.45 | 592 | 288 | 5% | service |
| 31 | Laravel Octane 13.43 | 1,374 | 14.66 | 32.3 | 3.79 | 362 | 845 | 3% | service |

"CPU cores used" is the average CPU of the service during the test (it may use 4). "Time in PostgreSQL" is the share of an average request that PostgreSQL spent executing the statement.

:::

## All tests of this kind

Requests per second of every service in every test of this kind. Each column is one test; a higher number is better.

| Service | 25 users, 100 KB | 25 users, 500 KB | 50 users, 100 KB | 50 users, 500 KB |
|:---|---:|---:|---:|---:|
| NpgsqlRest 4.1 JIT · SQL files | **8,786** | 1,790 | **10,765**ᵖ | 1,791 |
| NpgsqlRest 4.1 AOT · SQL files | 8,617 | 1,253 | 10,522ᵖ | 1,905 |
| Fastify 5.12 | 8,584 | 2,127 | 10,754ᵖ | 2,338 |
| NpgsqlRest 4.1 JIT · functions | 8,528 | 1,558 | 10,678ᵖ | 1,752 |
| NpgsqlRest 4.1 AOT · functions | 8,371 | 1,251 | 10,604ᵖ | 1,467 |
| Axum 0.8 (Rust) | 8,289 | 2,253 | 10,074ᵖ | 2,472ᵖ |
| Deno 2.9 | 8,273 | 2,016 | 9,821 | 2,170 |
| Go 1.27 · net/http | 8,251 | 2,283 | 10,086 | 2,635 |
| Actix-web 4.20 (Rust) | 8,118 | 2,262 | 9,954ᵖ | 2,476ᵖ |
| NestJS 12.6 | 7,891 | 1,591 | 10,019 | 1,763 |
| Gin 1.12 (Go) | 7,670 | 2,235 | 9,421 | 2,589 |
| Express 5.3 | 7,575 | 1,754 | 9,306 | 2,004 |
| FastAPI 0.165 | 6,860 | **2,441** | 7,688 | **2,780**ᵖ |
| Bun 1.4 | 6,840 | 1,963 | 8,281 | 2,300 |
| .NET 10 · Dapper | 6,565 | 1,992 | 7,534 | 2,279 |
| Swoole 6.2 (PHP) | 6,419 | 1,840 | 8,525 | 2,256 |
| .NET 10 · plain Npgsql | 6,163 | 1,981 | 8,045 | 2,325 |
| .NET 11 · plain Npgsql | 5,762 | 2,065 | 7,892 | 2,377ᵖ |
| .NET 11 · Dapper | 5,747 | 2,017 | 7,828 | 2,385ᵖ |
| PostGraphile 5.2 (GraphQL) | 5,549 | 1,252 | 5,920 | 1,406 |
| Hasura 2.50 (GraphQL) | 4,439 | 1,787 | 3,270 | 1,890ᵖ |
| .NET 10 · EF Core | 4,309 | 1,809 | 5,348 | 1,831 |
| PostgREST 16.6 | 4,211 | 1,227 | 4,700 | 1,316ᵖ |
| .NET 11 · EF Core | 4,009 | 1,996 | 5,397 | 2,284 |
| Spring Boot 4.2 (Java 25) | 3,342 | 722 | 3,770 | 757 |
| NpgsqlRest 3.21 JIT · functions | 3,289 | 1,387 | 4,750 | 1,346 |
| NpgsqlRest 3.21 JIT · SQL files | 3,210 | 1,391 | 4,802 | 1,576 |
| NpgsqlRest 3.21 AOT · functions | 2,574 | 673 | 3,262 | 1,135 |
| NpgsqlRest 3.21 AOT · SQL files | 2,446 | 988 | 3,241 | 1,275 |
| Django 6.1 | 2,039 | 865 | 2,021 | 895 |
| Laravel Octane 13.43 | 1,374 | 853 | 1,399 | 884 |

**Bold** is the best of the column. ᵏ the load generator was out of CPU in that test and the service was not; ᵖ the same for PostgreSQL.


---

**Previous:** [← Nested JSON](/blog/benchmarks-2026-11/nested-json) · **Next:** [Many Parameters →](/blog/benchmarks-2026-11/many-parameters)
