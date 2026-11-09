---
layout: doc
outline: [2, 3]
pageClass: bench-page
date: "2026-11-28"
title: "Nested JSON: Objects Inside Objects — Benchmark, November 2026"
titleTemplate: NpgsqlRest
description: "Nested JSON: all 31 services ranked in the November 2026 PostgreSQL REST API benchmark, with latency, CPU, memory and time in PostgreSQL."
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

# Nested JSON: Objects Inside Objects

<p class="blog-meta">
<span class="tag">Benchmark</span> · <span class="tag">November 2026</span> · <span class="tag">Nested JSON</span>
</p>

::: warning Before you trust these numbers
- **The author of NpgsqlRest runs this benchmark**, and NpgsqlRest is one of the services in it.
- **The analysis was written with AI assistance** from the raw data, then reviewed and edited.
- **Every test ran once, on one machine.** Treat differences of a few percent as a tie.
- **Everything is public so you can check it:** [the code of every service](/blog/benchmarks-2026-11/services#the-code-that-ran), [the data, and everything that went wrong](/blog/benchmarks-2026-11/data), and how to [run it yourself](/blog/benchmarks-2026-11/data#run-it-yourself). Corrections and pull requests are welcome.
:::

<BenchFilter />

## What this test does

The service calls a function that returns 100 rows, each with a `jsonb` column holding an object nested 1, 2 or 3 levels deep. The work is in getting JSON out of the database and into the response without damaging it or paying for it twice.

It is run at 50 and 100 users at the same time.

**The code that ran:** the load script [scenarios/nested-json.js](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/_k6/scripts/scenarios/nested-json.js), the PostgreSQL function in [init.sql](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/_postgres/init.sql) (for the NpgsqlRest SQL file services: [perf-nested.sql](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/_sql_files/perf-nested.sql)), and each service's own source, linked from [Every Service, One Scorecard](/blog/benchmarks-2026-11/services#the-code-that-ran).

::: tip How to read the charts
- **A bar is requests answered per second.** Longer is faster. The fastest service is at the top.
- **A "k6 limit" or "PG limit" tag** means the load generator (k6, the tool that sends the requests) or the database ran out of CPU before the service did. That service could have gone faster than its bar shows.
- **The Highlight buttons** above keep one platform highlighted in every chart of the series.
:::

::: info Six services return the nested object as a string
Go, Gin, Django, FastAPI, Swoole and Laravel Octane return the `jsonb` column as a JSON string, not as a nested object: PostgreSQL's text is passed through instead of being written as JSON. Their numbers are measured correctly, but they do less work here than the others, which is a large part of the lead of Go and Gin in this kind of test. They are marked with † in the tables.

In most of these tests the load generator was the limit (the **k6 limit** tag), which is why so many services sit at almost the same number.
:::

## What the numbers say

- **Go and Gin are first in all six tests**, by a wide margin at depth 2 and 3. They pass PostgreSQL's JSON text through as a string; the box above says what that means.
- **Behind them, about twenty services are at the same number.** That is the load generator's limit, not theirs.
- **Read this page for the bottom half**, where the services are the limit: PostgREST, the GraphQL servers, Django and Laravel Octane.


Of the 186 tests on this page, the service was out of CPU in **39**, the load generator in **120**, PostgreSQL in **0**, and nothing in **27** (in those, the number of users set the pace, not a lack of CPU). A throughput number says how much a service can carry only where the service itself was out of CPU.

## Compare the services

**Pick a test with the buttons.** Choose the number of users and the size, and what to look at: requests per second, how slow the slowest requests are, memory, or requests per CPU core. The chart starts on the main test of this kind (50 users, depth 1), which the summary tables of the series use.

<BenchExplorer :tests='[{"u":50,"p":1,"rows":[["Go 1.27 · net/http","Go","k",20264,6.2,32,7443],["Gin 1.12 (Go)","Go","",19865,6.3,34,7157],["Axum 0.8 (Rust)","Rust","k",16355,7.4,19,5901],["Bun 1.4","Bun & Deno","k",16267,7.6,161,6364],["Actix-web 4.20 (Rust)","Rust","k",16231,7.7,29,5920],["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","k",16220,7.1,119,7421],[".NET 10 · plain Npgsql",".NET","k",16206,7.2,103,5146],["Swoole 6.2 (PHP)","PHP","",16160,6.3,81,4582],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","k",16129,7.2,124,7361],[".NET 10 · Dapper",".NET","k",16053,7.1,102,5184],["Deno 2.9","Bun & Deno","k",16042,7.8,299,5939],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","k",16021,7.3,54,6486],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","k",15994,7.2,57,6535],[".NET 11 · Dapper",".NET","k",15947,7.4,113,6313],[".NET 11 · plain Npgsql",".NET","k",15926,7.4,117,6810],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","k",15829,7.4,130,5062],["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","k",15827,7.2,137,5272],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","k",15822,7.3,79,5606],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","k",15792,7.3,92,5654],["Spring Boot 4.2 (Java 25)","Java","k",15766,7.8,1250,5392],["Fastify 5.12","Node.js","",14749,7.5,407,4513],["Express 5.3","Node.js","",13368,7.3,443,3711],["NestJS 12.6","Node.js","",12977,7.1,506,3581],[".NET 11 · EF Core",".NET","",10873,8.5,160,2971],[".NET 10 · EF Core",".NET","",10842,7.8,149,2837],["PostgREST 16.6","PostgREST","",6267,9.7,73,2120],["FastAPI 0.165","Python","",3692,15.5,212,964],["Hasura 2.50 (GraphQL)","GraphQL","",3543,17.9,212,1482],["PostGraphile 5.2 (GraphQL)","GraphQL","k",2640,31.5,844,1267],["Django 6.1","Python","",2328,35.6,401,674],["Laravel Octane 13.43","PHP","",1723,51.8,758,450]]},{"u":50,"p":2,"rows":[["Go 1.27 · net/http","Go","k",18986,6.5,29,7092],["Gin 1.12 (Go)","Go","k",18608,6.6,33,6812],["Swoole 6.2 (PHP)","PHP","",15582,6.7,83,4499],[".NET 10 · Dapper",".NET","k",12250,9.4,101,4078],["Axum 0.8 (Rust)","Rust","k",12210,9.4,22,4972],["Actix-web 4.20 (Rust)","Rust","k",12206,9.5,31,4991],["Bun 1.4","Bun & Deno","k",12206,9.5,163,5690],["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","k",12153,9.5,120,6128],["Deno 2.9","Bun & Deno","k",12097,9.5,269,5247],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","k",12097,9.6,113,6057],[".NET 10 · plain Npgsql",".NET","k",12087,9.5,101,4309],[".NET 11 · Dapper",".NET","k",12067,9.5,112,5357],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","k",12050,9.3,56,5545],[".NET 11 · plain Npgsql",".NET","k",12044,9.5,110,5501],["Spring Boot 4.2 (Java 25)","Java","k",12040,9.8,1259,4952],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","k",12035,9.5,59,5464],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","k",11988,9.6,74,4670],["Fastify 5.12","Node.js","k",11958,9.2,404,4179],["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","k",11953,9.7,119,4204],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","k",11951,9.7,121,4076],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","k",11932,9.7,91,4762],["Express 5.3","Node.js","",11427,9.0,444,3531],["NestJS 12.6","Node.js","",11141,8.9,504,3308],[".NET 10 · EF Core",".NET","",9788,11.0,162,2592],[".NET 11 · EF Core",".NET","",9640,10.2,150,2873],["PostgREST 16.6","PostgREST","",6170,10.0,74,2164],["FastAPI 0.165","Python","",3675,15.4,211,969],["Hasura 2.50 (GraphQL)","GraphQL","",3552,18.0,205,1531],["PostGraphile 5.2 (GraphQL)","GraphQL","k",2479,32.9,771,1157],["Django 6.1","Python","",2270,36.8,253,658],["Laravel Octane 13.43","PHP","",1721,54.1,787,453]]},{"u":50,"p":3,"rows":[["Go 1.27 · net/http","Go","k",18250,6.7,30,6872],["Gin 1.12 (Go)","Go","k",17897,6.8,33,6466],["Swoole 6.2 (PHP)","PHP","",14826,6.7,83,4219],["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","k",9420,12.1,124,3515],["Deno 2.9","Bun & Deno","k",9310,11.9,266,4688],[".NET 10 · plain Npgsql",".NET","",9307,12.0,103,3457],["Bun 1.4","Bun & Deno","k",9303,11.8,161,5032],[".NET 11 · plain Npgsql",".NET","",9302,11.9,113,4772],["Actix-web 4.20 (Rust)","Rust","",9286,11.9,32,4468],[".NET 10 · Dapper",".NET","",9281,12.0,103,3370],["Express 5.3","Node.js","k",9276,10.9,442,3301],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","",9275,11.9,55,4927],[".NET 11 · Dapper",".NET","",9258,12.0,111,4771],["Axum 0.8 (Rust)","Rust","k",9254,12.1,21,4288],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","k",9252,12.1,111,5292],["NestJS 12.6","Node.js","k",9247,10.5,499,3058],["Fastify 5.12","Node.js","k",9243,11.6,405,3846],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","k",9236,12.2,123,3555],["Spring Boot 4.2 (Java 25)","Java","",9230,12.2,1270,4608],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","k",9225,11.8,56,4964],["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","",9224,12.0,119,5522],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","",9210,12.3,81,4212],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","k",9202,12.2,79,4160],[".NET 10 · EF Core",".NET","",8537,11.3,153,2464],[".NET 11 · EF Core",".NET","",8410,11.0,142,2671],["PostgREST 16.6","PostgREST","",6044,10.3,73,2091],["FastAPI 0.165","Python","",3702,15.5,285,949],["Hasura 2.50 (GraphQL)","GraphQL","",3438,18.6,207,1457],["PostGraphile 5.2 (GraphQL)","GraphQL","k",2349,34.7,758,1106],["Django 6.1","Python","",2264,37.6,260,638],["Laravel Octane 13.43","PHP","",1708,55.4,815,446]]},{"u":100,"p":1,"rows":[["Go 1.27 · net/http","Go","k",20589,14.6,40,7399],["Gin 1.12 (Go)","Go","k",20297,14.9,42,7205],["Swoole 6.2 (PHP)","PHP","",16687,13.5,83,4544],["Actix-web 4.20 (Rust)","Rust","k",15905,20.8,30,5973],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","k",15880,20.2,129,7268],["Axum 0.8 (Rust)","Rust","k",15852,20.8,20,5899],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","k",15841,20.1,140,5070],["Bun 1.4","Bun & Deno","k",15807,20.7,166,6317],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","k",15804,20.5,82,6296],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","k",15721,20.8,65,6374],[".NET 11 · Dapper",".NET","k",15715,20.7,112,6265],[".NET 10 · Dapper",".NET","k",15699,21.2,111,4918],[".NET 10 · plain Npgsql",".NET","k",15673,21.0,100,4979],["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","k",15669,20.9,118,7150],["Deno 2.9","Bun & Deno","k",15613,20.3,279,5972],["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","k",15574,20.6,149,4998],[".NET 11 · plain Npgsql",".NET","k",15570,20.9,120,6280],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","k",15564,20.2,96,5616],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","k",15524,20.3,101,5519],["Spring Boot 4.2 (Java 25)","Java","k",15524,20.6,1256,5380],["Fastify 5.12","Node.js","",15444,18.6,428,4507],["Express 5.3","Node.js","",14067,16.0,450,3713],["NestJS 12.6","Node.js","",13501,14.9,487,3600],[".NET 11 · EF Core",".NET","",11140,22.7,166,2999],[".NET 10 · EF Core",".NET","",10985,24.0,172,2823],["PostgREST 16.6","PostgREST","",6186,21.1,80,2142],["FastAPI 0.165","Python","",3818,47.7,288,981],["Hasura 2.50 (GraphQL)","GraphQL","",3206,37.9,193,1409],["PostGraphile 5.2 (GraphQL)","GraphQL","k",2714,88.5,831,1241],["Django 6.1","Python","",2283,62.9,420,643],["Laravel Octane 13.43","PHP","",1720,112.9,614,445]]},{"u":100,"p":2,"rows":[["Go 1.27 · net/http","Go","k",19105,15.7,42,7327],["Gin 1.12 (Go)","Go","k",18968,15.8,39,6922],["Swoole 6.2 (PHP)","PHP","",16324,14.3,84,4473],["Axum 0.8 (Rust)","Rust","k",11742,31.3,22,4936],["Actix-web 4.20 (Rust)","Rust","k",11685,31.6,32,5019],[".NET 10 · Dapper",".NET","k",11662,31.3,114,3945],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","k",11660,30.8,62,5714],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","k",11659,31.2,118,6090],["Bun 1.4","Bun & Deno","k",11641,31.6,172,5638],["Express 5.3","Node.js","k",11602,28.1,449,3435],["Fastify 5.12","Node.js","k",11598,30.2,406,4061],["Spring Boot 4.2 (Java 25)","Java","k",11592,31.9,1265,4941],[".NET 11 · plain Npgsql",".NET","k",11588,30.9,115,5547],["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","k",11582,31.5,109,5839],[".NET 11 · Dapper",".NET","k",11579,31.7,119,5162],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","k",11564,31.1,81,4688],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","k",11562,31.4,129,4092],["Deno 2.9","Bun & Deno","k",11557,30.9,273,5319],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","k",11555,31.3,56,5456],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","k",11536,31.2,94,4691],["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","k",11530,31.3,129,4097],[".NET 10 · plain Npgsql",".NET","k",11493,32.0,104,3869],["NestJS 12.6","Node.js","",11398,27.6,486,3291],[".NET 11 · EF Core",".NET","",10438,22.7,167,2837],[".NET 10 · EF Core",".NET","",10345,21.3,172,2708],["PostgREST 16.6","PostgREST","",6213,20.8,77,2132],["FastAPI 0.165","Python","",3812,40.5,286,968],["Hasura 2.50 (GraphQL)","GraphQL","",3148,39.8,203,1358],["PostGraphile 5.2 (GraphQL)","GraphQL","k",2568,95.7,831,1167],["Django 6.1","Python","",2262,65.6,433,644],["Laravel Octane 13.43","PHP","",1703,115.2,629,438]]},{"u":100,"p":3,"rows":[["Go 1.27 · net/http","Go","k",18543,16.2,41,6905],["Gin 1.12 (Go)","Go","k",18455,16.2,39,6564],["Swoole 6.2 (PHP)","PHP","",15542,14.2,84,4230],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","k",8968,39.0,63,4849],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","k",8948,39.6,119,5273],["Actix-web 4.20 (Rust)","Rust","k",8932,39.4,32,4396],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","k",8924,39.7,70,4820],[".NET 11 · plain Npgsql",".NET","k",8917,39.6,111,4505],["Bun 1.4","Bun & Deno","k",8917,39.8,167,5140],["Axum 0.8 (Rust)","Rust","k",8908,39.4,22,4346],[".NET 10 · Dapper",".NET","k",8900,39.5,111,3218],["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","k",8897,39.6,130,5308],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","k",8897,39.4,128,3487],[".NET 10 · plain Npgsql",".NET","k",8890,39.8,106,3335],["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","k",8886,39.2,121,3486],[".NET 11 · Dapper",".NET","k",8883,39.7,115,4390],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","k",8869,39.0,82,4121],["Spring Boot 4.2 (Java 25)","Java","k",8866,39.6,1275,4536],["Fastify 5.12","Node.js","k",8861,39.3,410,3925],[".NET 10 · EF Core",".NET","",8852,32.8,159,2448],["Express 5.3","Node.js","k",8851,38.3,442,3352],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","k",8839,39.7,93,4115],[".NET 11 · EF Core",".NET","k",8817,31.6,160,2735],["NestJS 12.6","Node.js","k",8809,38.4,480,3202],["Deno 2.9","Bun & Deno","k",8809,39.5,268,4807],["PostgREST 16.6","PostgREST","",6178,20.1,77,2126],["FastAPI 0.165","Python","",3799,42.9,287,974],["Hasura 2.50 (GraphQL)","GraphQL","",3110,38.2,202,1370],["PostGraphile 5.2 (GraphQL)","GraphQL","k",2430,103.3,832,1161],["Django 6.1","Python","",2225,67.5,447,631],["Laravel Octane 13.43","PHP","",1702,115.6,643,434]]}]' :users="50" code-for="Nested JSON" id="neted" param="Levels of nesting" param-unit="levels" :size="1" />

At 50 users at the same time, depth 1, **Go 1.27 · net/http** is first with 20,264 requests per second, 2.0% ahead of Gin 1.12 (Go). 2 of the 31 services are within 10% of the leader, and the slowest does 1,723.

### The best of each platform

The fastest service of every platform in the main test (50 users, depth 1). "Compared with the fastest" is its requests per second as a percentage of the service in first place.

| Platform | Its fastest service | Place among the 31 | Requests per second | Compared with the fastest | Its code |
|:---|:---|---:|---:|---:|:---|
| Go | Go 1.27 · net/http | 1 | 20,264 | 100% | [main.go](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/go-app-v1.27/main.go) |
| Rust | Axum 0.8 (Rust) | 3 | 16,355 | 81% | [main.rs](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/axum-app-v0.8.9/src/main.rs) |
| Bun & Deno | Bun 1.4 | 4 | 16,267 | 80% | [app.ts](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/bun-app-v1.4.5/app.ts) |
| NpgsqlRest | NpgsqlRest 4.1 JIT · SQL files | 6 | 16,220 | 80% | [appsettings.json](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/npgsqlrest-file-jit-v4.1.0/appsettings.json) |
| .NET | .NET 10 · plain Npgsql | 7 | 16,206 | 80% | [Program.cs](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/net10-minapi-npgsql-jit/Program.cs) |
| PHP | Swoole 6.2 (PHP) | 8 | 16,160 | 80% | [server.php](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/swoole-php-app-v6.2.6/server.php) |
| Java | Spring Boot 4.2 (Java 25) | 20 | 15,766 | 78% | [Application.java](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/java25-spring-boot-v4.2.0/src/main/java/com/example/demo/Application.java) |
| Node.js | Fastify 5.12 | 21 | 14,749 | 73% | [app.js](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/fastify-app-v5.12.8/app.js) |
| PostgREST | PostgREST 16.6 | 26 | 6,267 | 31% | [postgrest.conf](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/postgrest-v16.6/postgrest.conf) |
| Python | FastAPI 0.165 | 27 | 3,692 | 18% | [app.py](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/fastapi-app-v0.165.0/app.py) |
| GraphQL | Hasura 2.50 (GraphQL) | 28 | 3,543 | 17% | [databases.yaml](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/hasura-v2.50.10/metadata/databases/databases.yaml) |

### Every measurement of the main test

::: details Latency, CPU, memory and time in PostgreSQL for all 31 services

| # | Service | Requests/s | Median ms | p99 ms | CPU cores used | Requests/s per core | Peak memory MB | Time in PostgreSQL | Out of CPU |
|---:|:---|---:|---:|---:|---:|---:|---:|---:|:---|
| 1 | Go 1.27 · net/http † | 20,264 | 1.41 | 6.2 | 2.72 | 7,443 | 32 | 11% | k6 |
| 2 | Gin 1.12 (Go) † | 19,865 | 1.46 | 6.3 | 2.78 | 7,157 | 34 | 11% | — |
| 3 | Axum 0.8 (Rust) | 16,355 | 1.56 | 7.4 | 2.77 | 5,901 | 19 | 6% | k6 |
| 4 | Bun 1.4 | 16,267 | 1.61 | 7.6 | 2.56 | 6,364 | 161 | 10% | k6 |
| 5 | Actix-web 4.20 (Rust) | 16,231 | 1.65 | 7.7 | 2.74 | 5,920 | 29 | 6% | k6 |
| 6 | NpgsqlRest 4.1 JIT · SQL files | 16,220 | 1.60 | 7.1 | 2.19 | 7,421 | 119 | 11% | k6 |
| 7 | .NET 10 · plain Npgsql | 16,206 | 1.58 | 7.2 | 3.15 | 5,146 | 103 | 5% | k6 |
| 8 | Swoole 6.2 (PHP) † | 16,160 | 2.36 | 6.3 | 3.53 | 4,582 | 81 | 4% | service |
| 9 | NpgsqlRest 4.1 JIT · functions | 16,129 | 1.60 | 7.2 | 2.19 | 7,361 | 124 | 10% | k6 |
| 10 | .NET 10 · Dapper | 16,053 | 1.65 | 7.1 | 3.10 | 5,184 | 102 | 5% | k6 |
| 11 | Deno 2.9 | 16,042 | 1.72 | 7.8 | 2.70 | 5,939 | 299 | 10% | k6 |
| 12 | NpgsqlRest 4.1 AOT · functions | 16,021 | 1.65 | 7.3 | 2.47 | 6,486 | 54 | 10% | k6 |
| 13 | NpgsqlRest 4.1 AOT · SQL files | 15,994 | 1.66 | 7.2 | 2.45 | 6,535 | 57 | 11% | k6 |
| 14 | .NET 11 · Dapper | 15,947 | 1.69 | 7.4 | 2.53 | 6,313 | 113 | 5% | k6 |
| 15 | .NET 11 · plain Npgsql | 15,926 | 1.70 | 7.4 | 2.34 | 6,810 | 117 | 5% | k6 |
| 16 | NpgsqlRest 3.21 JIT · functions | 15,829 | 1.71 | 7.4 | 3.13 | 5,062 | 130 | 10% | k6 |
| 17 | NpgsqlRest 3.21 JIT · SQL files | 15,827 | 1.72 | 7.2 | 3.00 | 5,272 | 137 | 11% | k6 |
| 18 | NpgsqlRest 3.21 AOT · functions | 15,822 | 1.72 | 7.3 | 2.82 | 5,606 | 79 | 10% | k6 |
| 19 | NpgsqlRest 3.21 AOT · SQL files | 15,792 | 1.73 | 7.3 | 2.79 | 5,654 | 92 | 11% | k6 |
| 20 | Spring Boot 4.2 (Java 25) | 15,766 | 1.74 | 7.8 | 2.92 | 5,392 | 1,250 | 10% | k6 |
| 21 | Fastify 5.12 | 14,749 | 2.22 | 7.5 | 3.27 | 4,513 | 407 | 9% | — |
| 22 | Express 5.3 | 13,368 | 2.78 | 7.3 | 3.60 | 3,711 | 443 | 8% | service |
| 23 | NestJS 12.6 | 12,977 | 2.96 | 7.1 | 3.62 | 3,581 | 506 | 8% | service |
| 24 | .NET 11 · EF Core | 10,873 | 3.44 | 8.5 | 3.66 | 2,971 | 160 | 3% | service |
| 25 | .NET 10 · EF Core | 10,842 | 3.54 | 7.8 | 3.82 | 2,837 | 149 | 3% | service |
| 26 | PostgREST 16.6 | 6,267 | 7.09 | 9.7 | 2.96 | 2,120 | 73 | 3% | — |
| 27 | FastAPI 0.165 † | 3,692 | 12.12 | 15.5 | 3.83 | 964 | 212 | 0% | service |
| 28 | Hasura 2.50 (GraphQL) | 3,543 | 13.22 | 17.9 | 2.39 | 1,482 | 212 | 3% | — |
| 29 | PostGraphile 5.2 (GraphQL) | 2,640 | 3.12 | 31.5 | 2.08 | 1,267 | 844 | 4% | k6 |
| 30 | Django 6.1 † | 2,328 | 19.18 | 35.6 | 3.45 | 674 | 401 | 1% | service |
| 31 | Laravel Octane 13.43 † | 1,723 | 23.97 | 51.8 | 3.82 | 450 | 758 | 1% | service |

"CPU cores used" is the average CPU of the service during the test (it may use 4). "Time in PostgreSQL" is the share of an average request that PostgreSQL spent executing the statement.

:::

## All tests of this kind

Requests per second of every service in every test of this kind. Each column is one test; a higher number is better.

| Service | 50 users, depth 1 | 50 users, depth 2 | 50 users, depth 3 | 100 users, depth 1 | 100 users, depth 2 | 100 users, depth 3 |
|:---|---:|---:|---:|---:|---:|---:|
| Go 1.27 · net/http † | **20,264**ᵏ | **18,986**ᵏ | **18,250**ᵏ | **20,589**ᵏ | **19,105**ᵏ | **18,543**ᵏ |
| Gin 1.12 (Go) † | 19,865 | 18,608ᵏ | 17,897ᵏ | 20,297ᵏ | 18,968ᵏ | 18,455ᵏ |
| Axum 0.8 (Rust) | 16,355ᵏ | 12,210ᵏ | 9,254ᵏ | 15,852ᵏ | 11,742ᵏ | 8,908ᵏ |
| Bun 1.4 | 16,267ᵏ | 12,206ᵏ | 9,303ᵏ | 15,807ᵏ | 11,641ᵏ | 8,917ᵏ |
| Actix-web 4.20 (Rust) | 16,231ᵏ | 12,206ᵏ | 9,286 | 15,905ᵏ | 11,685ᵏ | 8,932ᵏ |
| NpgsqlRest 4.1 JIT · SQL files | 16,220ᵏ | 12,153ᵏ | 9,224 | 15,669ᵏ | 11,582ᵏ | 8,897ᵏ |
| .NET 10 · plain Npgsql | 16,206ᵏ | 12,087ᵏ | 9,307 | 15,673ᵏ | 11,493ᵏ | 8,890ᵏ |
| Swoole 6.2 (PHP) † | 16,160 | 15,582 | 14,826 | 16,687 | 16,324 | 15,542 |
| NpgsqlRest 4.1 JIT · functions | 16,129ᵏ | 12,097ᵏ | 9,252ᵏ | 15,880ᵏ | 11,659ᵏ | 8,948ᵏ |
| .NET 10 · Dapper | 16,053ᵏ | 12,250ᵏ | 9,281 | 15,699ᵏ | 11,662ᵏ | 8,900ᵏ |
| Deno 2.9 | 16,042ᵏ | 12,097ᵏ | 9,310ᵏ | 15,613ᵏ | 11,557ᵏ | 8,809ᵏ |
| NpgsqlRest 4.1 AOT · functions | 16,021ᵏ | 12,050ᵏ | 9,225ᵏ | 15,721ᵏ | 11,660ᵏ | 8,968ᵏ |
| NpgsqlRest 4.1 AOT · SQL files | 15,994ᵏ | 12,035ᵏ | 9,275 | 15,804ᵏ | 11,555ᵏ | 8,924ᵏ |
| .NET 11 · Dapper | 15,947ᵏ | 12,067ᵏ | 9,258 | 15,715ᵏ | 11,579ᵏ | 8,883ᵏ |
| .NET 11 · plain Npgsql | 15,926ᵏ | 12,044ᵏ | 9,302 | 15,570ᵏ | 11,588ᵏ | 8,917ᵏ |
| NpgsqlRest 3.21 JIT · functions | 15,829ᵏ | 11,951ᵏ | 9,236ᵏ | 15,841ᵏ | 11,562ᵏ | 8,897ᵏ |
| NpgsqlRest 3.21 JIT · SQL files | 15,827ᵏ | 11,953ᵏ | 9,420ᵏ | 15,574ᵏ | 11,530ᵏ | 8,886ᵏ |
| NpgsqlRest 3.21 AOT · functions | 15,822ᵏ | 11,988ᵏ | 9,202ᵏ | 15,524ᵏ | 11,564ᵏ | 8,869ᵏ |
| NpgsqlRest 3.21 AOT · SQL files | 15,792ᵏ | 11,932ᵏ | 9,210 | 15,564ᵏ | 11,536ᵏ | 8,839ᵏ |
| Spring Boot 4.2 (Java 25) | 15,766ᵏ | 12,040ᵏ | 9,230 | 15,524ᵏ | 11,592ᵏ | 8,866ᵏ |
| Fastify 5.12 | 14,749 | 11,958ᵏ | 9,243ᵏ | 15,444 | 11,598ᵏ | 8,861ᵏ |
| Express 5.3 | 13,368 | 11,427 | 9,276ᵏ | 14,067 | 11,602ᵏ | 8,851ᵏ |
| NestJS 12.6 | 12,977 | 11,141 | 9,247ᵏ | 13,501 | 11,398 | 8,809ᵏ |
| .NET 11 · EF Core | 10,873 | 9,640 | 8,410 | 11,140 | 10,438 | 8,817ᵏ |
| .NET 10 · EF Core | 10,842 | 9,788 | 8,537 | 10,985 | 10,345 | 8,852 |
| PostgREST 16.6 | 6,267 | 6,170 | 6,044 | 6,186 | 6,213 | 6,178 |
| FastAPI 0.165 † | 3,692 | 3,675 | 3,702 | 3,818 | 3,812 | 3,799 |
| Hasura 2.50 (GraphQL) | 3,543 | 3,552 | 3,438 | 3,206 | 3,148 | 3,110 |
| PostGraphile 5.2 (GraphQL) | 2,640ᵏ | 2,479ᵏ | 2,349ᵏ | 2,714ᵏ | 2,568ᵏ | 2,430ᵏ |
| Django 6.1 † | 2,328 | 2,270 | 2,264 | 2,283 | 2,262 | 2,225 |
| Laravel Octane 13.43 † | 1,723 | 1,721 | 1,708 | 1,720 | 1,703 | 1,702 |

**Bold** is the best of the column. ᵏ the load generator was out of CPU in that test and the service was not; ᵖ the same for PostgreSQL. † returns JSON columns as a string.


---

**Previous:** [← POST Body](/blog/benchmarks-2026-11/post-body) · **Next:** [Large Payload →](/blog/benchmarks-2026-11/large-payload)
