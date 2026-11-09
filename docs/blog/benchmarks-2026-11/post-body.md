---
layout: doc
outline: [2, 3]
pageClass: bench-page
date: "2026-11-28"
title: "POST Body: Reading JSON In, Writing JSON Out — Benchmark, November 2026"
titleTemplate: NpgsqlRest
description: "POST body: all 31 services ranked in the November 2026 PostgreSQL REST API benchmark, with latency, CPU, memory and time in PostgreSQL."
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

# POST Body: Reading JSON In, Writing JSON Out

<p class="blog-meta">
<span class="tag">Benchmark</span> · <span class="tag">November 2026</span> · <span class="tag">POST body</span>
</p>

::: warning Before you trust these numbers
- **The author of NpgsqlRest runs this benchmark**, and NpgsqlRest is one of the services in it.
- **The analysis was written with AI assistance** from the raw data, then reviewed and edited.
- **Every test ran once, on one machine.** Treat differences of a few percent as a tie.
- **Everything is public so you can check it:** [the code of every service](/blog/benchmarks-2026-11/services#the-code-that-ran), [the data, and everything that went wrong](/blog/benchmarks-2026-11/data), and how to [run it yourself](/blog/benchmarks-2026-11/data#run-it-yourself). Corrections and pull requests are welcome.
:::

<BenchFilter />

## What this test does

The service receives a `POST` with a JSON body (a row count and a small JSON document), passes the document to a function as `jsonb`, and returns 10 or 100 rows that each echo it back. It measures reading and parsing a request body, sending JSON to the database, and writing JSON that contains JSON.

It is run at 50, 100 and 200 users at the same time.

**The code that ran:** the load script [scenarios/post-body.js](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/_k6/scripts/scenarios/post-body.js), the PostgreSQL function in [init.sql](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/_postgres/init.sql) (for the NpgsqlRest SQL file services: [perf-post.sql](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/_sql_files/perf-post.sql)), and each service's own source, linked from [Every Service, One Scorecard](/blog/benchmarks-2026-11/services#the-code-that-ran).

::: tip How to read the charts
- **A bar is requests answered per second.** Longer is faster. The fastest service is at the top.
- **A "k6 limit" or "PG limit" tag** means the load generator (k6, the tool that sends the requests) or the database ran out of CPU before the service did. That service could have gone faster than its bar shows.
- **The Highlight buttons** above keep one platform highlighted in every chart of the series.
:::

::: info Eight services return the JSON document as a string
Go, Gin, Django, FastAPI, Swoole, Laravel Octane, Bun and Deno return the echoed `jsonb` value as a JSON string (`"{\"key\": \"value\"}"`), not as a nested object. Their numbers are measured correctly, but they do a little less work in this kind of test, and a client has to parse the value a second time. They are marked with † in the tables.
:::

## What the numbers say

- **Go, Bun, Gin and Deno lead**, and all four are among the eight services that return the document as a string (see the box above). Of the services that return it as JSON, the first is .NET 10 · plain Npgsql.
- **NpgsqlRest and hand-written .NET are level**: NpgsqlRest 4.1 (JIT, SQL files) does 34,124 requests per second and .NET 10 with Dapper 33,933.
- **With 100 rows the load generator is the limit** for most services, and the numbers at the top converge.


Of the 186 tests on this page, the service was out of CPU in **81**, the load generator in **88**, PostgreSQL in **0**, and nothing in **17** (in those, the number of users set the pace, not a lack of CPU). A throughput number says how much a service can carry only where the service itself was out of CPU.

## Compare the services

**Pick a test with the buttons.** Choose the number of users and the size, and what to look at: requests per second, how slow the slowest requests are, memory, or requests per CPU core. The chart starts on the main test of this kind (50 users, 10 rows), which the summary tables of the series use.

<BenchExplorer :tests='[{"u":50,"p":10,"rows":[["Go 1.27 · net/http","Go","",39402,3.5,32,11431],["Bun 1.4","Bun & Deno","",38924,3.3,164,11086],["Gin 1.12 (Go)","Go","",37428,3.7,35,10763],["Deno 2.9","Bun & Deno","",35710,2.8,331,9872],[".NET 10 · plain Npgsql",".NET","",35111,4.0,105,9987],["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","k",34124,4.2,128,11833],["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","",33986,4.0,139,9468],[".NET 10 · Dapper",".NET","",33933,4.7,118,9354],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","k",33662,4.2,138,11864],[".NET 11 · plain Npgsql",".NET","k",33516,4.2,111,10937],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","",32818,5.0,151,8757],[".NET 11 · Dapper",".NET","",31563,4.7,116,11009],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","",31539,4.2,72,9642],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","",31318,4.0,85,8797],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","",30669,4.3,77,9548],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","",29965,5.2,83,8781],["Actix-web 4.20 (Rust)","Rust","",29474,3.8,31,8626],["Axum 0.8 (Rust)","Rust","",29197,4.0,20,8519],["Fastify 5.12","Node.js","",25634,4.3,404,7126],["Spring Boot 4.2 (Java 25)","Java","",23782,5.0,1218,6808],["Swoole 6.2 (PHP)","PHP","",22415,2.8,78,6093],["Express 5.3","Node.js","",20002,4.2,438,5300],["NestJS 12.6","Node.js","",18721,4.3,499,4964],[".NET 11 · EF Core",".NET","",13657,10.3,160,3670],[".NET 10 · EF Core",".NET","",13442,5.6,153,3572],["PostGraphile 5.2 (GraphQL)","GraphQL","",8782,14.7,907,2323],["FastAPI 0.165","Python","",7645,7.8,287,2005],["PostgREST 16.6","PostgREST","",6730,9.1,101,2286],["Hasura 2.50 (GraphQL)","GraphQL","",3376,20.4,211,1439],["Django 6.1","Python","",2466,32.0,363,711],["Laravel Octane 13.43","PHP","",1842,50.5,674,481]]},{"u":50,"p":100,"rows":[["Deno 2.9","Bun & Deno","k",14009,8.4,347,4787],["Bun 1.4","Bun & Deno","k",13609,8.7,172,4227],["Go 1.27 · net/http","Go","k",13252,9.4,30,4339],["Gin 1.12 (Go)","Go","k",12893,9.6,38,3956],["Swoole 6.2 (PHP)","PHP","",11978,8.5,82,3408],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","k",6046,18.7,127,3828],["Axum 0.8 (Rust)","Rust","k",6039,18.6,21,2508],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","k",6028,19.1,56,3499],[".NET 10 · plain Npgsql",".NET","k",6025,19.3,103,2479],["Actix-web 4.20 (Rust)","Rust","k",6013,18.6,31,2812],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","k",6012,19.2,57,3496],["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","k",6012,19.2,117,3894],[".NET 10 · Dapper",".NET","k",6011,19.3,101,2404],[".NET 11 · plain Npgsql",".NET","k",5992,19.5,102,3513],[".NET 11 · Dapper",".NET","k",5981,19.6,116,3282],["NestJS 12.6","Node.js","k",5980,19.0,504,2324],["Express 5.3","Node.js","k",5974,19.1,419,2427],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","k",5972,19.4,95,2719],["Fastify 5.12","Node.js","k",5969,19.4,304,2865],["Spring Boot 4.2 (Java 25)","Java","k",5965,19.8,1233,3206],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","k",5960,19.2,139,2474],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","k",5950,19.0,100,2676],["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","k",5947,19.4,142,2474],[".NET 10 · EF Core",".NET","k",5904,19.0,151,1913],[".NET 11 · EF Core",".NET","k",5889,19.0,145,2108],["PostgREST 16.6","PostgREST","",5624,14.9,77,2055],["Hasura 2.50 (GraphQL)","GraphQL","",3006,21.1,221,1273],["FastAPI 0.165","Python","",3001,17.6,287,788],["Django 6.1","Python","",2208,38.5,386,639],["PostGraphile 5.2 (GraphQL)","GraphQL","k",1716,39.1,873,945],["Laravel Octane 13.43","PHP","",1653,54.5,717,439]]},{"u":100,"p":10,"rows":[["Bun 1.4","Bun & Deno","",40867,6.7,159,11657],["Go 1.27 · net/http","Go","",40296,7.5,44,11463],["Gin 1.12 (Go)","Go","",38686,7.7,44,11229],["Deno 2.9","Bun & Deno","",38643,6.6,384,10791],[".NET 10 · plain Npgsql",".NET","",34671,9.3,101,9626],[".NET 10 · Dapper",".NET","",34621,10.5,118,9585],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","",34569,9.3,166,9331],["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","k",34287,9.3,142,11566],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","k",34217,9.4,144,11914],[".NET 11 · plain Npgsql",".NET","k",33722,9.7,111,11291],["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","",33718,10.6,146,9092],[".NET 11 · Dapper",".NET","k",33018,10.0,131,10869],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","",32073,9.5,107,9080],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","",31935,9.4,67,9997],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","",31825,9.6,102,9028],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","",31245,9.5,83,9594],["Actix-web 4.20 (Rust)","Rust","",30905,9.2,32,8927],["Axum 0.8 (Rust)","Rust","",29870,9.5,21,8514],["Fastify 5.12","Node.js","",26855,9.3,424,7501],["Spring Boot 4.2 (Java 25)","Java","",24312,13.1,1223,6662],["Swoole 6.2 (PHP)","PHP","",22699,6.1,80,6110],["Express 5.3","Node.js","",20621,8.2,441,5384],["NestJS 12.6","Node.js","",19265,8.4,479,5018],[".NET 11 · EF Core",".NET","",14261,11.9,169,3688],[".NET 10 · EF Core",".NET","",13674,10.8,175,3591],["PostGraphile 5.2 (GraphQL)","GraphQL","",8408,43.4,764,2183],["FastAPI 0.165","Python","",7887,24.1,288,2053],["PostgREST 16.6","PostgREST","",6657,17.9,85,2307],["Hasura 2.50 (GraphQL)","GraphQL","",3107,38.7,192,1357],["Django 6.1","Python","",2394,55.3,383,684],["Laravel Octane 13.43","PHP","",1827,107.5,586,468]]},{"u":100,"p":100,"rows":[["Bun 1.4","Bun & Deno","k",14083,20.6,186,4329],["Deno 2.9","Bun & Deno","k",14053,20.5,377,4774],["Go 1.27 · net/http","Go","k",13574,22.4,45,4459],["Gin 1.12 (Go)","Go","k",13497,21.9,47,4101],["Swoole 6.2 (PHP)","PHP","",12693,18.7,84,3479],[".NET 10 · Dapper",".NET","k",6029,57.3,104,2358],["Actix-web 4.20 (Rust)","Rust","k",5954,57.4,32,2826],["Axum 0.8 (Rust)","Rust","k",5948,56.9,22,2505],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","k",5947,58.1,146,3850],["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","k",5942,57.9,142,3820],["Express 5.3","Node.js","k",5939,58.0,444,2463],[".NET 10 · plain Npgsql",".NET","k",5927,57.0,104,2467],[".NET 11 · plain Npgsql",".NET","k",5926,57.5,105,3418],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","k",5925,58.4,57,3424],[".NET 11 · Dapper",".NET","k",5922,57.6,107,3260],["Fastify 5.12","Node.js","k",5922,58.5,318,2865],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","k",5920,58.1,62,3507],["NestJS 12.6","Node.js","k",5918,58.7,507,2339],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","k",5905,57.4,140,2420],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","k",5905,57.7,108,2646],["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","k",5898,58.2,140,2240],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","k",5882,58.4,106,2679],["Spring Boot 4.2 (Java 25)","Java","k",5878,58.3,1239,3173],[".NET 10 · EF Core",".NET","k",5873,54.9,150,1857],[".NET 11 · EF Core",".NET","k",5856,52.9,145,2067],["PostgREST 16.6","PostgREST","",5558,41.0,80,2042],["FastAPI 0.165","Python","",3060,53.9,287,799],["Hasura 2.50 (GraphQL)","GraphQL","",2805,41.6,207,1215],["Django 6.1","Python","",2135,67.4,404,613],["PostGraphile 5.2 (GraphQL)","GraphQL","k",1794,128.1,748,911],["Laravel Octane 13.43","PHP","",1652,120.7,734,427]]},{"u":200,"p":10,"rows":[["Bun 1.4","Bun & Deno","",40889,13.0,152,11414],["Deno 2.9","Bun & Deno","",40461,13.3,389,11380],["Go 1.27 · net/http","Go","",39636,14.1,47,11655],["Gin 1.12 (Go)","Go","",38707,13.8,51,11202],[".NET 10 · Dapper",".NET","",33452,16.9,123,9524],[".NET 10 · plain Npgsql",".NET","",33314,17.3,116,9253],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","",33302,17.6,164,9337],["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","",33134,17.8,153,9406],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","k",32911,17.7,163,11742],["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","k",32805,17.5,140,11669],[".NET 11 · plain Npgsql",".NET","k",32544,17.8,118,10469],["Actix-web 4.20 (Rust)","Rust","",32407,17.5,18,9432],[".NET 11 · Dapper",".NET","k",32016,18.5,147,10402],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","",31468,18.5,97,9031],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","",31189,18.7,101,9063],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","k",30766,19.1,74,9673],["Axum 0.8 (Rust)","Rust","",30495,17.3,18,8897],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","k",30437,19.5,75,9662],["Fastify 5.12","Node.js","",27688,17.9,411,7689],["Spring Boot 4.2 (Java 25)","Java","",23975,28.2,1121,6495],["Swoole 6.2 (PHP)","PHP","",22661,11.7,83,5824],["Express 5.3","Node.js","",21207,17.4,414,5534],["NestJS 12.6","Node.js","",19459,16.9,483,5037],[".NET 11 · EF Core",".NET","",14272,29.7,178,3635],[".NET 10 · EF Core",".NET","",13796,23.3,170,3585],["PostGraphile 5.2 (GraphQL)","GraphQL","",8375,66.5,775,2159],["FastAPI 0.165","Python","",7813,85.0,213,2018],["PostgREST 16.6","PostgREST","",5991,40.2,88,2185],["Hasura 2.50 (GraphQL)","GraphQL","",2994,74.5,199,1330],["Django 6.1","Python","",2326,107.1,277,668],["Laravel Octane 13.43","PHP","",1843,457.9,603,477]]},{"u":200,"p":100,"rows":[["Bun 1.4","Bun & Deno","k",13674,41.8,184,4289],["Deno 2.9","Bun & Deno","k",13565,38.5,360,4686],["Go 1.27 · net/http","Go","k",13177,44.3,48,4381],["Gin 1.12 (Go)","Go","k",13107,44.4,50,4117],["Swoole 6.2 (PHP)","PHP","",12486,33.4,86,3264],[".NET 11 · plain Npgsql",".NET","k",5829,150.2,117,3265],["Actix-web 4.20 (Rust)","Rust","k",5827,148.6,33,2833],["Fastify 5.12","Node.js","k",5806,149.3,397,2878],["Axum 0.8 (Rust)","Rust","k",5803,149.7,22,2578],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","k",5798,149.9,59,3423],[".NET 11 · Dapper",".NET","k",5786,151.3,120,3138],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","k",5783,151.8,57,3362],[".NET 10 · Dapper",".NET","k",5783,154.1,103,2352],["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","k",5782,147.8,142,3836],["Express 5.3","Node.js","k",5780,153.5,447,2442],["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","k",5777,152.8,140,2279],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","k",5777,151.7,148,3899],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","k",5769,147.6,145,2364],[".NET 10 · EF Core",".NET","k",5768,153.0,144,1876],[".NET 10 · plain Npgsql",".NET","k",5767,155.5,99,2375],["Spring Boot 4.2 (Java 25)","Java","k",5757,148.7,1244,3186],[".NET 11 · EF Core",".NET","k",5755,147.7,144,2083],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","k",5754,149.8,125,2618],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","k",5752,150.1,110,2630],["NestJS 12.6","Node.js","k",5735,153.5,485,2420],["PostgREST 16.6","PostgREST","",5207,62.3,91,1879],["FastAPI 0.165","Python","",3059,163.3,286,787],["Hasura 2.50 (GraphQL)","GraphQL","",2659,83.2,219,1141],["Django 6.1","Python","",2084,122.9,435,589],["PostGraphile 5.2 (GraphQL)","GraphQL","k",1823,356.1,817,911],["Laravel Octane 13.43","PHP","",1662,488.0,748,430]]}]' :users="50" code-for="POST body" id="poost" param="Rows in the response" param-unit="rows" :size="10" />

At 50 users at the same time, 10 rows, **Go 1.27 · net/http** is first with 39,402 requests per second, 1.2% ahead of Bun 1.4. 4 of the 31 services are within 10% of the leader, and the slowest does 1,842.

### The best of each platform

The fastest service of every platform in the main test (50 users, 10 rows). "Compared with the fastest" is its requests per second as a percentage of the service in first place.

| Platform | Its fastest service | Place among the 31 | Requests per second | Compared with the fastest | Its code |
|:---|:---|---:|---:|---:|:---|
| Go | Go 1.27 · net/http | 1 | 39,402 | 100% | [main.go](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/go-app-v1.27/main.go) |
| Bun & Deno | Bun 1.4 | 2 | 38,924 | 99% | [app.ts](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/bun-app-v1.4.5/app.ts) |
| .NET | .NET 10 · plain Npgsql | 5 | 35,111 | 89% | [Program.cs](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/net10-minapi-npgsql-jit/Program.cs) |
| NpgsqlRest | NpgsqlRest 4.1 JIT · SQL files | 6 | 34,124 | 87% | [appsettings.json](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/npgsqlrest-file-jit-v4.1.0/appsettings.json) |
| Rust | Actix-web 4.20 (Rust) | 17 | 29,474 | 75% | [main.rs](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/rust-app-v1.100.0/src/main.rs) |
| Node.js | Fastify 5.12 | 19 | 25,634 | 65% | [app.js](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/fastify-app-v5.12.8/app.js) |
| Java | Spring Boot 4.2 (Java 25) | 20 | 23,782 | 60% | [Application.java](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/java25-spring-boot-v4.2.0/src/main/java/com/example/demo/Application.java) |
| PHP | Swoole 6.2 (PHP) | 21 | 22,415 | 57% | [server.php](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/swoole-php-app-v6.2.6/server.php) |
| GraphQL | PostGraphile 5.2 (GraphQL) | 26 | 8,782 | 22% | [graphile.config.mjs](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/postgraphile-v5.2.1/graphile.config.mjs) |
| Python | FastAPI 0.165 | 27 | 7,645 | 19% | [app.py](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/fastapi-app-v0.165.0/app.py) |
| PostgREST | PostgREST 16.6 | 28 | 6,730 | 17% | [postgrest.conf](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/postgrest-v16.6/postgrest.conf) |

### Every measurement of the main test

::: details Latency, CPU, memory and time in PostgreSQL for all 31 services

| # | Service | Requests/s | Median ms | p99 ms | CPU cores used | Requests/s per core | Peak memory MB | Time in PostgreSQL | Out of CPU |
|---:|:---|---:|---:|---:|---:|---:|---:|---:|:---|
| 1 | Go 1.27 · net/http † | 39,402 | 0.87 | 3.5 | 3.45 | 11,431 | 32 | 1% | service |
| 2 | Bun 1.4 † | 38,924 | 0.99 | 3.3 | 3.51 | 11,086 | 164 | 2% | service |
| 3 | Gin 1.12 (Go) † | 37,428 | 0.92 | 3.7 | 3.48 | 10,763 | 35 | 1% | service |
| 4 | Deno 2.9 † | 35,710 | 1.09 | 2.8 | 3.62 | 9,872 | 331 | 2% | service |
| 5 | .NET 10 · plain Npgsql | 35,111 | 0.86 | 4.0 | 3.52 | 9,987 | 105 | 1% | service |
| 6 | NpgsqlRest 4.1 JIT · SQL files | 34,124 | 0.91 | 4.2 | 2.88 | 11,833 | 128 | 2% | k6 |
| 7 | NpgsqlRest 3.21 JIT · SQL files | 33,986 | 0.92 | 4.0 | 3.59 | 9,468 | 139 | 2% | service |
| 8 | .NET 10 · Dapper | 33,933 | 0.86 | 4.7 | 3.63 | 9,354 | 118 | 1% | service |
| 9 | NpgsqlRest 4.1 JIT · functions | 33,662 | 0.93 | 4.2 | 2.84 | 11,864 | 138 | 2% | k6 |
| 10 | .NET 11 · plain Npgsql | 33,516 | 0.95 | 4.2 | 3.06 | 10,937 | 111 | 1% | k6 |
| 11 | NpgsqlRest 3.21 JIT · functions | 32,818 | 0.88 | 5.0 | 3.75 | 8,757 | 151 | 2% | service |
| 12 | .NET 11 · Dapper | 31,563 | 0.99 | 4.7 | 2.87 | 11,009 | 116 | 1% | — |
| 13 | NpgsqlRest 4.1 AOT · SQL files | 31,539 | 1.04 | 4.2 | 3.27 | 9,642 | 72 | 2% | — |
| 14 | NpgsqlRest 3.21 AOT · SQL files | 31,318 | 1.07 | 4.0 | 3.56 | 8,797 | 85 | 2% | service |
| 15 | NpgsqlRest 4.1 AOT · functions | 30,669 | 1.08 | 4.3 | 3.21 | 9,548 | 77 | 2% | — |
| 16 | NpgsqlRest 3.21 AOT · functions | 29,965 | 1.04 | 5.2 | 3.41 | 8,781 | 83 | 2% | service |
| 17 | Actix-web 4.20 (Rust) | 29,474 | 1.25 | 3.8 | 3.42 | 8,626 | 31 | 1% | service |
| 18 | Axum 0.8 (Rust) | 29,197 | 1.28 | 4.0 | 3.43 | 8,519 | 20 | 1% | service |
| 19 | Fastify 5.12 | 25,634 | 1.57 | 4.3 | 3.60 | 7,126 | 404 | 1% | service |
| 20 | Spring Boot 4.2 (Java 25) | 23,782 | 1.51 | 5.0 | 3.49 | 6,808 | 1,218 | 2% | service |
| 21 | Swoole 6.2 (PHP) † | 22,415 | 1.98 | 2.8 | 3.68 | 6,093 | 78 | 1% | service |
| 22 | Express 5.3 | 20,002 | 2.08 | 4.2 | 3.77 | 5,300 | 438 | 1% | service |
| 23 | NestJS 12.6 | 18,721 | 2.27 | 4.3 | 3.77 | 4,964 | 499 | 1% | service |
| 24 | .NET 11 · EF Core | 13,657 | 2.61 | 10.3 | 3.72 | 3,670 | 160 | 0% | service |
| 25 | .NET 10 · EF Core | 13,442 | 3.21 | 5.6 | 3.76 | 3,572 | 153 | 0% | service |
| 26 | PostGraphile 5.2 (GraphQL) | 8,782 | 4.12 | 14.7 | 3.78 | 2,323 | 907 | 0% | service |
| 27 | FastAPI 0.165 † | 7,645 | 5.93 | 7.8 | 3.81 | 2,005 | 287 | 0% | service |
| 28 | PostgREST 16.6 | 6,730 | 6.67 | 9.1 | 2.94 | 2,286 | 101 | 1% | — |
| 29 | Hasura 2.50 (GraphQL) | 3,376 | 14.40 | 20.4 | 2.35 | 1,439 | 211 | 0% | — |
| 30 | Django 6.1 † | 2,466 | 18.78 | 32.0 | 3.47 | 711 | 363 | 0% | service |
| 31 | Laravel Octane 13.43 † | 1,842 | 22.78 | 50.5 | 3.83 | 481 | 674 | 0% | service |

"CPU cores used" is the average CPU of the service during the test (it may use 4). "Time in PostgreSQL" is the share of an average request that PostgreSQL spent executing the statement.

:::

## All tests of this kind

Requests per second of every service in every test of this kind. Each column is one test; a higher number is better.

| Service | 50 users, 10 rows | 50 users, 100 rows | 100 users, 10 rows | 100 users, 100 rows | 200 users, 10 rows | 200 users, 100 rows |
|:---|---:|---:|---:|---:|---:|---:|
| Go 1.27 · net/http † | **39,402** | 13,252ᵏ | 40,296 | 13,574ᵏ | 39,636 | 13,177ᵏ |
| Bun 1.4 † | 38,924 | 13,609ᵏ | **40,867** | **14,083**ᵏ | **40,889** | **13,674**ᵏ |
| Gin 1.12 (Go) † | 37,428 | 12,893ᵏ | 38,686 | 13,497ᵏ | 38,707 | 13,107ᵏ |
| Deno 2.9 † | 35,710 | **14,009**ᵏ | 38,643 | 14,053ᵏ | 40,461 | 13,565ᵏ |
| .NET 10 · plain Npgsql | 35,111 | 6,025ᵏ | 34,671 | 5,927ᵏ | 33,314 | 5,767ᵏ |
| NpgsqlRest 4.1 JIT · SQL files | 34,124ᵏ | 6,012ᵏ | 34,287ᵏ | 5,942ᵏ | 32,805ᵏ | 5,782ᵏ |
| NpgsqlRest 3.21 JIT · SQL files | 33,986 | 5,947ᵏ | 33,718 | 5,898ᵏ | 33,134 | 5,777ᵏ |
| .NET 10 · Dapper | 33,933 | 6,011ᵏ | 34,621 | 6,029ᵏ | 33,452 | 5,783ᵏ |
| NpgsqlRest 4.1 JIT · functions | 33,662ᵏ | 6,046ᵏ | 34,217ᵏ | 5,947ᵏ | 32,911ᵏ | 5,777ᵏ |
| .NET 11 · plain Npgsql | 33,516ᵏ | 5,992ᵏ | 33,722ᵏ | 5,926ᵏ | 32,544ᵏ | 5,829ᵏ |
| NpgsqlRest 3.21 JIT · functions | 32,818 | 5,960ᵏ | 34,569 | 5,905ᵏ | 33,302 | 5,769ᵏ |
| .NET 11 · Dapper | 31,563 | 5,981ᵏ | 33,018ᵏ | 5,922ᵏ | 32,016ᵏ | 5,786ᵏ |
| NpgsqlRest 4.1 AOT · SQL files | 31,539 | 6,012ᵏ | 31,935 | 5,925ᵏ | 30,766ᵏ | 5,798ᵏ |
| NpgsqlRest 3.21 AOT · SQL files | 31,318 | 5,972ᵏ | 32,073 | 5,905ᵏ | 31,468 | 5,752ᵏ |
| NpgsqlRest 4.1 AOT · functions | 30,669 | 6,028ᵏ | 31,245 | 5,920ᵏ | 30,437ᵏ | 5,783ᵏ |
| NpgsqlRest 3.21 AOT · functions | 29,965 | 5,950ᵏ | 31,825 | 5,882ᵏ | 31,189 | 5,754ᵏ |
| Actix-web 4.20 (Rust) | 29,474 | 6,013ᵏ | 30,905 | 5,954ᵏ | 32,407 | 5,827ᵏ |
| Axum 0.8 (Rust) | 29,197 | 6,039ᵏ | 29,870 | 5,948ᵏ | 30,495 | 5,803ᵏ |
| Fastify 5.12 | 25,634 | 5,969ᵏ | 26,855 | 5,922ᵏ | 27,688 | 5,806ᵏ |
| Spring Boot 4.2 (Java 25) | 23,782 | 5,965ᵏ | 24,312 | 5,878ᵏ | 23,975 | 5,757ᵏ |
| Swoole 6.2 (PHP) † | 22,415 | 11,978 | 22,699 | 12,693 | 22,661 | 12,486 |
| Express 5.3 | 20,002 | 5,974ᵏ | 20,621 | 5,939ᵏ | 21,207 | 5,780ᵏ |
| NestJS 12.6 | 18,721 | 5,980ᵏ | 19,265 | 5,918ᵏ | 19,459 | 5,735ᵏ |
| .NET 11 · EF Core | 13,657 | 5,889ᵏ | 14,261 | 5,856ᵏ | 14,272 | 5,755ᵏ |
| .NET 10 · EF Core | 13,442 | 5,904ᵏ | 13,674 | 5,873ᵏ | 13,796 | 5,768ᵏ |
| PostGraphile 5.2 (GraphQL) | 8,782 | 1,716ᵏ | 8,408 | 1,794ᵏ | 8,375 | 1,823ᵏ |
| FastAPI 0.165 † | 7,645 | 3,001 | 7,887 | 3,060 | 7,813 | 3,059 |
| PostgREST 16.6 | 6,730 | 5,624 | 6,657 | 5,558 | 5,991 | 5,207 |
| Hasura 2.50 (GraphQL) | 3,376 | 3,006 | 3,107 | 2,805 | 2,994 | 2,659 |
| Django 6.1 † | 2,466 | 2,208 | 2,394 | 2,135 | 2,326 | 2,084 |
| Laravel Octane 13.43 † | 1,842 | 1,653 | 1,827 | 1,652 | 1,843 | 1,662 |

**Bold** is the best of the column. ᵏ the load generator was out of CPU in that test and the service was not; ᵖ the same for PostgreSQL. † returns JSON columns as a string.


---

**Previous:** [← Minimal Request](/blog/benchmarks-2026-11/minimal) · **Next:** [Nested JSON →](/blog/benchmarks-2026-11/nested-json)
