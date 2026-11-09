---
layout: doc
outline: [2, 3]
pageClass: bench-page
date: "2026-11-28"
title: "Data Types: 23 PostgreSQL Types, 1 to 500 Rows — Benchmark, November 2026"
titleTemplate: NpgsqlRest
description: "Data types: all 31 services ranked in the November 2026 PostgreSQL REST API benchmark, with latency, CPU, memory and time in PostgreSQL."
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

# Data Types: 23 PostgreSQL Types, 1 to 500 Rows

<p class="blog-meta">
<span class="tag">Benchmark</span> · <span class="tag">November 2026</span> · <span class="tag">Data types</span>
</p>

::: warning Before you trust these numbers
- **The author of NpgsqlRest runs this benchmark**, and NpgsqlRest is one of the services in it.
- **The analysis was written with AI assistance** from the raw data, then reviewed and edited.
- **Every test ran once, on one machine.** Treat differences of a few percent as a tie.
- **Everything is public so you can check it:** [the code of every service](/blog/benchmarks-2026-11/services#the-code-that-ran), [the data, and everything that went wrong](/blog/benchmarks-2026-11/data), and how to [run it yourself](/blog/benchmarks-2026-11/data#run-it-yourself). Corrections and pull requests are welcome.
:::

<BenchFilter />

## What this test does

The service calls a function that returns rows with 23 columns, one for almost every PostgreSQL type an API meets: text, integers of three sizes, numeric, real and double, boolean, date, time, timestamps with and without a time zone, interval, uuid, json and jsonb, arrays, and nulls. The request carries 16 typed parameters in the query string. It is run for 1, 10, 100 and 500 rows, at 1, 50, 100 and 200 users at the same time.

This is the broadest test of the series: reading typed parameters, binding them, reading every kind of value from the database and writing it as JSON. A service that is fast here has no slow type.

**The code that ran:** the load script [script.js](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/_k6/scripts/script.js), the PostgreSQL function in [init.sql](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/_postgres/init.sql) (for the NpgsqlRest SQL file services: [perf-test.sql](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/_sql_files/perf-test.sql)), and each service's own source, linked from [Every Service, One Scorecard](/blog/benchmarks-2026-11/services#the-code-that-ran).

::: tip How to read the charts
- **A bar is requests answered per second.** Longer is faster. The fastest service is at the top.
- **A "k6 limit" or "PG limit" tag** means the load generator (k6, the tool that sends the requests) or the database ran out of CPU before the service did. That service could have gone faster than its bar shows.
- **The Highlight buttons** above keep one platform highlighted in every chart of the series.
:::

::: warning With 100 and 500 rows, the load generator is the limit
Every response is parsed and checked by the load generator. With 100 or 500 rows of 23 columns that costs it more than producing the response costs the service: in these tests the load generator was out of CPU on its 12 cores for most services (the **k6 limit** tag), and the fastest services end up within a few percent of each other. Services that return JSON, arrays and numbers as plain strings give the load generator less to parse, which is why Swoole leads several of these tables. Read the 1 and 10 row tests for what the services can do, and the 100 and 500 row tests as "all of these are faster than this".
:::

## What the numbers say

- **With 1 and 10 rows the leading group is NpgsqlRest, Go and Rust.** At 100 users and 10 rows the first nine services are within 9% of each other: six NpgsqlRest variants, Gin and the two Rust services.
- **Among generated APIs the gap is large.** NpgsqlRest 4.1 (AOT, functions) does 3.9 times the requests of PostgREST in the main test, 8.9 times those of Hasura and 6.4 times those of PostGraphile.
- **One row at 100 users is the cleanest comparison of speed** on this page: NpgsqlRest 3.21 JIT · SQL files leads with 27,928 requests per second, followed by NpgsqlRest 3.21 AOT · SQL files and NpgsqlRest 4.1 JIT · SQL files.
- **With 100 and 500 rows the table is flat at the top**, for the reason in the box above.


Of the 496 tests on this page, the service was out of CPU in **131**, the load generator in **170**, PostgreSQL in **41**, and nothing in **154** (in those, the number of users set the pace, not a lack of CPU). A throughput number says how much a service can carry only where the service itself was out of CPU.

## Compare the services

**Pick a test with the buttons.** Choose the number of users and the size, and what to look at: requests per second, how slow the slowest requests are, memory, or requests per CPU core. The chart starts on the main test of this kind (100 users, 10 rows), which the summary tables of the series use.

<BenchExplorer :tests='[{"u":1,"p":1,"rows":[["Swoole 6.2 (PHP)","PHP","",777,2.0,17,4443],["Axum 0.8 (Rust)","Rust","",768,1.9,4,3956],["Bun 1.4","Bun & Deno","",762,1.8,62,3311],["Gin 1.12 (Go)","Go","",701,1.8,11,1710],["Deno 2.9","Bun & Deno","",674,1.9,116,2602],["Actix-web 4.20 (Rust)","Rust","",674,2.2,4,2460],["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","",668,1.9,56,1290],[".NET 11 · plain Npgsql",".NET","",650,2.2,51,1110],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","",649,2.1,56,1355],["FastAPI 0.165","Python","",648,2.1,191,1428],["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","",638,2.1,70,841],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","",634,2.1,25,1117],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","",624,2.3,23,1101],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","",619,2.4,68,832],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","",615,2.1,24,940],["Spring Boot 4.2 (Java 25)","Java","",614,2.2,231,1529],[".NET 10 · plain Npgsql",".NET","",609,2.2,46,762],["Go 1.27 · net/http","Go","",594,2.2,10,1199],[".NET 10 · Dapper",".NET","",591,2.3,52,721],["Express 5.3","Node.js","",571,2.5,159,1555],["Fastify 5.12","Node.js","",571,2.3,165,2161],[".NET 11 · Dapper",".NET","",570,2.3,49,1011],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","",563,2.4,24,986],["NestJS 12.6","Node.js","",513,2.5,207,1705],[".NET 10 · EF Core",".NET","",424,3.6,68,515],[".NET 11 · EF Core",".NET","",411,3.6,71,706],["PostgREST 16.6","PostgREST","",392,3.7,29,1025],["PostGraphile 5.2 (GraphQL)","GraphQL","",310,3.7,536,824],["Laravel Octane 13.43","PHP","",285,5.0,460,552],["Hasura 2.50 (GraphQL)","GraphQL","",269,4.9,180,528],["Django 6.1","Python","",249,4.8,157,322]]},{"u":1,"p":10,"rows":[["Gin 1.12 (Go)","Go","",444,2.4,15,1195],["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","",432,2.3,91,1125],["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","",432,3.0,92,671],["Bun 1.4","Bun & Deno","",422,2.4,94,1926],[".NET 10 · Dapper",".NET","",418,2.7,75,628],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","",418,2.4,52,1001],[".NET 11 · Dapper",".NET","",408,2.8,73,962],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","",406,3.2,39,792],["Fastify 5.12","Node.js","",402,2.7,355,1387],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","",395,2.7,41,1019],[".NET 11 · plain Npgsql",".NET","",378,2.9,73,946],[".NET 10 · plain Npgsql",".NET","",375,2.9,72,625],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","",375,3.5,98,625],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","",369,2.7,96,1122],["Go 1.27 · net/http","Go","",365,2.9,14,974],["NestJS 12.6","Node.js","",359,2.9,351,1231],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","",354,3.6,36,820],["Deno 2.9","Bun & Deno","",350,2.5,315,1861],["Express 5.3","Node.js","",330,3.1,324,1075],["Spring Boot 4.2 (Java 25)","Java","",328,2.8,1095,1319],[".NET 11 · EF Core",".NET","",312,4.0,91,674],[".NET 10 · EF Core",".NET","",307,4.0,102,479],["Axum 0.8 (Rust)","Rust","",304,3.1,14,2569],["FastAPI 0.165","Python","",301,3.5,201,590],["Swoole 6.2 (PHP)","PHP","",288,3.7,33,1593],["Actix-web 4.20 (Rust)","Rust","",287,3.9,16,1834],["Django 6.1","Python","",219,5.0,186,331],["Hasura 2.50 (GraphQL)","GraphQL","",218,5.5,203,511],["PostgREST 16.6","PostgREST","",194,5.6,80,934],["Laravel Octane 13.43","PHP","",190,5.9,558,327],["PostGraphile 5.2 (GraphQL)","GraphQL","",123,4.9,744,531]]},{"u":1,"p":100,"rows":[["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","",108,4.9,135,316],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","",106,5.1,87,274],["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","",106,5.7,100,183],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","",104,5.2,117,305],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","",104,6.2,46,217],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","",103,5.4,73,276],["Swoole 6.2 (PHP)","PHP","",103,7.2,37,605],["Go 1.27 · net/http","Go","",101,6.4,14,328],["Gin 1.12 (Go)","Go","",101,6.5,14,273],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","",101,6.0,105,185],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","",100,6.5,44,219],[".NET 10 · EF Core",".NET","",97,6.5,102,171],[".NET 11 · EF Core",".NET","",97,6.4,96,222],[".NET 11 · plain Npgsql",".NET","",96,6.4,79,256],[".NET 11 · Dapper",".NET","",95,6.5,73,246],[".NET 10 · plain Npgsql",".NET","",94,6.4,77,175],[".NET 10 · Dapper",".NET","",94,6.5,76,184],["Fastify 5.12","Node.js","",93,6.7,342,319],["Axum 0.8 (Rust)","Rust","",93,6.9,14,830],["Deno 2.9","Bun & Deno","",92,6.0,346,441],["Bun 1.4","Bun & Deno","",91,6.5,95,400],["Actix-web 4.20 (Rust)","Rust","",90,7.4,17,674],["NestJS 12.6","Node.js","",90,6.7,435,302],["Express 5.3","Node.js","",89,6.8,323,279],["Spring Boot 4.2 (Java 25)","Java","",87,7.2,1111,332],["Django 6.1","Python","",78,10.7,206,212],["Laravel Octane 13.43","PHP","",78,10.0,596,176],["FastAPI 0.165","Python","",76,14.5,203,175],["Hasura 2.50 (GraphQL)","GraphQL","",74,9.5,199,431],["PostgREST 16.6","PostgREST","",68,12.9,71,665],["PostGraphile 5.2 (GraphQL)","GraphQL","",20,15.5,727,119]]},{"u":1,"p":500,"rows":[["Swoole 6.2 (PHP)","PHP","",27,22.7,49,153],["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","",27,15.2,140,82],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","",26,15.2,84,67],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","",26,15.9,74,68],["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","",26,15.8,103,45],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","",26,16.5,108,47],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","",26,16.0,125,79],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","",26,20.8,124,45],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","",26,19.4,114,46],[".NET 10 · EF Core",".NET","",26,16.9,105,45],[".NET 11 · EF Core",".NET","",25,18.4,97,57],["Laravel Octane 13.43","PHP","",25,24.7,628,88],["Gin 1.12 (Go)","Go","",24,22.6,15,58],["Go 1.27 · net/http","Go","",24,23.5,15,59],[".NET 10 · plain Npgsql",".NET","",24,20.2,84,43],[".NET 11 · plain Npgsql",".NET","",24,20.3,88,59],[".NET 10 · Dapper",".NET","",24,20.6,88,47],[".NET 11 · Dapper",".NET","",24,20.1,84,61],["Actix-web 4.20 (Rust)","Rust","",23,22.8,31,194],["Axum 0.8 (Rust)","Rust","",23,22.5,17,194],["Fastify 5.12","Node.js","",22,24.8,319,67],["Bun 1.4","Bun & Deno","",22,21.7,120,94],["Express 5.3","Node.js","",22,25.3,315,63],["NestJS 12.6","Node.js","",22,25.9,524,62],["Deno 2.9","Bun & Deno","",22,22.4,365,99],["Hasura 2.50 (GraphQL)","GraphQL","",22,26.3,217,301],["Spring Boot 4.2 (Java 25)","Java","",21,27.0,1132,79],["PostgREST 16.6","PostgREST","",19,38.3,116,376],["Django 6.1","Python","",17,41.8,225,43],["FastAPI 0.165","Python","",16,49.7,220,33],["PostGraphile 5.2 (GraphQL)","GraphQL","",4,54.5,600,22]]},{"u":50,"p":1,"rows":[["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","",27073,3.6,116,7561],["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","",26376,3.7,103,9458],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","",25840,3.4,68,7072],["Bun 1.4","Bun & Deno","p",24481,4.1,143,9124],["Deno 2.9","Bun & Deno","p",24197,3.4,351,7162],["Gin 1.12 (Go)","Go","p",24169,4.1,30,9074],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","",23916,4.4,67,7550],["Spring Boot 4.2 (Java 25)","Java","",21048,4.0,859,5685],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","",20972,4.4,120,5787],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","p",20789,4.5,97,8359],["Fastify 5.12","Node.js","",20511,4.2,406,5723],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","p",20419,4.7,61,7176],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","p",20110,4.5,70,6488],[".NET 10 · plain Npgsql",".NET","",19400,5.4,77,5672],[".NET 10 · Dapper",".NET","p",19296,5.3,87,5721],[".NET 11 · plain Npgsql",".NET","p",19176,5.2,81,8555],[".NET 11 · Dapper",".NET","p",19138,5.2,81,7507],["Go 1.27 · net/http","Go","",19053,5.7,33,5351],["Axum 0.8 (Rust)","Rust","p",18559,4.6,13,8375],["Actix-web 4.20 (Rust)","Rust","p",18356,4.6,12,8089],["Swoole 6.2 (PHP)","PHP","p",17269,4.6,27,5400],["NestJS 12.6","Node.js","",16490,4.0,462,4367],[".NET 11 · EF Core",".NET","",12805,7.2,133,3433],["Express 5.3","Node.js","",12266,5.4,396,3311],[".NET 10 · EF Core",".NET","",12055,6.4,142,3241],["PostGraphile 5.2 (GraphQL)","GraphQL","",6786,13.7,902,1750],["FastAPI 0.165","Python","",5618,11.8,201,1466],["PostgREST 16.6","PostgREST","",4420,16.8,69,1713],["Django 6.1","Python","",2121,39.4,226,600],["Hasura 2.50 (GraphQL)","GraphQL","",1964,33.3,188,855],["Laravel Octane 13.43","PHP","",1634,56.2,533,432]]},{"u":50,"p":10,"rows":[["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","",16382,7.1,110,6541],["Gin 1.12 (Go)","Go","",15545,7.2,36,5150],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","",15539,7.4,63,5051],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","",15033,7.3,106,6010],["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","",15022,8.1,145,4231],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","",14399,7.2,150,4058],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","",14234,7.1,86,4259],[".NET 10 · plain Npgsql",".NET","",14211,7.3,89,4379],["Axum 0.8 (Rust)","Rust","p",14157,7.3,15,5527],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","",14157,7.1,60,5107],[".NET 10 · Dapper",".NET","",14132,7.4,95,4293],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","",14118,8.1,90,4238],["Bun 1.4","Bun & Deno","",14001,8.0,161,4612],[".NET 11 · Dapper",".NET","",13994,7.4,100,5037],["Actix-web 4.20 (Rust)","Rust","p",13901,7.1,16,5624],[".NET 11 · plain Npgsql",".NET","",13850,7.2,93,5705],["Deno 2.9","Bun & Deno","",13701,7.6,364,4262],["Swoole 6.2 (PHP)","PHP","",13308,5.8,35,3826],["Spring Boot 4.2 (Java 25)","Java","",13278,7.4,1100,3761],["Go 1.27 · net/http","Go","",12566,8.5,30,3502],["Fastify 5.12","Node.js","",10503,6.4,416,2832],[".NET 11 · EF Core",".NET","",9845,12.3,138,2674],[".NET 10 · EF Core",".NET","",9575,7.8,154,2524],["NestJS 12.6","Node.js","",9222,6.6,483,2463],["Express 5.3","Node.js","",7592,7.8,417,2007],["PostgREST 16.6","PostgREST","",4213,16.9,67,1637],["FastAPI 0.165","Python","",2730,21.5,203,712],["PostGraphile 5.2 (GraphQL)","GraphQL","k",2392,33.5,860,1053],["Hasura 2.50 (GraphQL)","GraphQL","",1829,34.3,191,819],["Django 6.1","Python","",1820,49.3,253,525],["Laravel Octane 13.43","PHP","",1528,58.6,571,405]]},{"u":50,"p":100,"rows":[["Swoole 6.2 (PHP)","PHP","k",2806,30.8,42,1171],["Gin 1.12 (Go)","Go","k",2285,33.5,33,945],["Go 1.27 · net/http","Go","k",2277,33.4,30,908],["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","k",2063,33.1,130,1265],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","k",2055,33.5,72,1052],[".NET 10 · plain Npgsql",".NET","k",2054,34.8,95,748],["Actix-web 4.20 (Rust)","Rust","k",2054,34.2,20,1520],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","k",2052,33.2,155,685],["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","k",2051,33.5,146,710],[".NET 10 · EF Core",".NET","k",2040,33.4,132,674],["Axum 0.8 (Rust)","Rust","k",2040,34.8,16,1122],["Spring Boot 4.2 (Java 25)","Java","k",2040,34.7,1117,792],[".NET 11 · EF Core",".NET","k",2037,33.1,125,781],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","k",2034,34.0,76,1256],[".NET 11 · plain Npgsql",".NET","k",2034,34.7,102,968],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","k",2033,33.4,114,1288],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","k",2025,32.2,112,705],[".NET 10 · Dapper",".NET","k",2024,35.2,105,724],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","k",2023,32.1,97,707],[".NET 11 · Dapper",".NET","k",2008,32.6,103,1202],["PostgREST 16.6","PostgREST","k",1997,34.2,67,1304],["Hasura 2.50 (GraphQL)","GraphQL","",1871,35.5,213,781],["Fastify 5.12","Node.js","",1822,35.0,477,492],["Bun 1.4","Bun & Deno","k",1802,34.7,222,706],["Deno 2.9","Bun & Deno","k",1802,33.9,386,775],["NestJS 12.6","Node.js","",1761,37.5,543,470],["Express 5.3","Node.js","",1698,37.7,475,450],["Laravel Octane 13.43","PHP","",1027,81.5,618,274],["Django 6.1","Python","",822,107.1,314,233],["FastAPI 0.165","Python","",460,130.0,213,120],["PostGraphile 5.2 (GraphQL)","GraphQL","k",268,104.2,909,152]]},{"u":50,"p":500,"rows":[["Swoole 6.2 (PHP)","PHP","k",616,81.5,58,300],["Go 1.27 · net/http","Go","k",512,96.5,41,215],["Gin 1.12 (Go)","Go","k",507,96.0,41,198],["Laravel Octane 13.43","PHP","",494,150.8,660,141],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","k",460,97.4,138,166],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","k",460,97.1,76,247],["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","k",460,98.7,134,307],["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","k",460,97.0,131,164],[".NET 10 · EF Core",".NET","k",460,98.0,125,159],[".NET 11 · EF Core",".NET","k",459,97.9,119,197],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","k",459,97.9,79,247],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","k",459,96.3,92,167],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","k",458,98.6,105,166],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","k",458,99.7,126,331],["Hasura 2.50 (GraphQL)","GraphQL","k",457,106.2,313,325],[".NET 11 · plain Npgsql",".NET","k",454,103.6,112,232],[".NET 10 · plain Npgsql",".NET","k",453,105.9,122,179],["Spring Boot 4.2 (Java 25)","Java","k",452,105.6,1140,180],["Actix-web 4.20 (Rust)","Rust","k",452,101.4,34,297],["Axum 0.8 (Rust)","Rust","k",452,99.6,25,255],[".NET 10 · Dapper",".NET","k",451,102.7,120,173],["PostgREST 16.6","PostgREST","k",449,102.2,108,432],[".NET 11 · Dapper",".NET","k",446,104.3,129,247],["Deno 2.9","Bun & Deno","k",406,113.6,500,168],["Bun 1.4","Bun & Deno","k",406,112.8,256,150],["Fastify 5.12","Node.js","",371,188.3,601,97],["Express 5.3","Node.js","",364,173.0,614,94],["NestJS 12.6","Node.js","",362,188.8,670,95],["Django 6.1","Python","",212,350.2,482,61],["FastAPI 0.165","Python","",97,679.1,275,25],["PostGraphile 5.2 (GraphQL)","GraphQL","k",57,274.4,1009,40]]},{"u":100,"p":1,"rows":[["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","",27928,8.4,135,7528],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","",27411,8.5,86,7406],["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","p",27208,8.6,120,9355],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","",25913,8.2,85,7530],["Bun 1.4","Bun & Deno","p",25089,11.1,151,9081],["Deno 2.9","Bun & Deno","",24625,10.4,358,7098],["Gin 1.12 (Go)","Go","p",24446,10.6,47,9063],["Spring Boot 4.2 (Java 25)","Java","",21905,9.8,866,5801],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","",21392,11.6,146,6198],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","p",21387,11.2,86,6710],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","p",21263,11.5,121,8427],["Fastify 5.12","Node.js","",21185,11.4,411,5908],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","p",21134,11.5,81,7330],["Go 1.27 · net/http","Go","",20633,10.8,47,5572],[".NET 10 · Dapper",".NET","",19370,13.2,110,5484],[".NET 10 · plain Npgsql",".NET","p",19366,13.3,100,5970],[".NET 11 · Dapper",".NET","p",19320,13.2,108,8102],[".NET 11 · plain Npgsql",".NET","p",19301,13.3,101,7799],["Swoole 6.2 (PHP)","PHP","",18582,8.9,31,5455],["Axum 0.8 (Rust)","Rust","p",18081,12.6,15,8307],["Actix-web 4.20 (Rust)","Rust","p",17991,12.4,14,7791],["NestJS 12.6","Node.js","",16687,8.0,466,4373],[".NET 11 · EF Core",".NET","",13266,13.1,134,3440],[".NET 10 · EF Core",".NET","",12753,11.9,143,3388],["Express 5.3","Node.js","",12686,10.9,404,3305],["PostGraphile 5.2 (GraphQL)","GraphQL","",7002,22.7,997,1822],["FastAPI 0.165","Python","",5995,24.4,203,1544],["PostgREST 16.6","PostgREST","",4294,28.9,72,1690],["Django 6.1","Python","",2081,66.4,243,598],["Hasura 2.50 (GraphQL)","GraphQL","",1934,59.8,190,798],["Laravel Octane 13.43","PHP","",1628,120.0,534,427]]},{"u":100,"p":10,"rows":[["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","k",16948,16.9,143,6182],["Gin 1.12 (Go)","Go","k",16896,16.0,52,5273],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","k",15940,16.8,114,6217],["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","",15934,17.2,143,4379],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","k",15861,17.3,91,5102],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","k",15681,16.3,86,5156],["Axum 0.8 (Rust)","Rust","p",15564,15.9,16,5602],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","",15478,16.4,154,4333],["Actix-web 4.20 (Rust)","Rust","p",15433,15.9,17,5750],[".NET 10 · plain Npgsql",".NET","k",15417,16.7,107,4665],[".NET 10 · Dapper",".NET","k",15374,16.6,115,4548],["Bun 1.4","Bun & Deno","k",15325,17.1,181,4578],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","",15316,16.4,89,4322],[".NET 11 · plain Npgsql",".NET","k",15292,16.8,110,5506],[".NET 11 · Dapper",".NET","p",15286,16.5,107,5273],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","",15171,16.2,91,4408],["Deno 2.9","Bun & Deno","",14889,16.9,369,4329],["Spring Boot 4.2 (Java 25)","Java","",14165,17.8,1104,3792],["Swoole 6.2 (PHP)","PHP","",13913,12.0,38,3681],["Go 1.27 · net/http","Go","",13690,17.2,46,3704],["Fastify 5.12","Node.js","",10809,12.9,427,2846],[".NET 11 · EF Core",".NET","",10375,16.6,141,2737],[".NET 10 · EF Core",".NET","",10111,15.6,150,2677],["NestJS 12.6","Node.js","",9351,13.3,485,2451],["Express 5.3","Node.js","",7733,16.9,429,1992],["PostgREST 16.6","PostgREST","",4027,30.3,65,1531],["FastAPI 0.165","Python","",2800,52.4,203,718],["PostGraphile 5.2 (GraphQL)","GraphQL","k",2465,100.8,740,939],["Django 6.1","Python","",1788,83.8,272,510],["Hasura 2.50 (GraphQL)","GraphQL","",1767,64.0,199,731],["Laravel Octane 13.43","PHP","",1527,120.1,562,400]]},{"u":100,"p":100,"rows":[["Swoole 6.2 (PHP)","PHP","k",2920,96.5,45,1146],["Gin 1.12 (Go)","Go","k",2390,101.8,34,958],["Go 1.27 · net/http","Go","k",2384,100.5,32,937],[".NET 10 · Dapper",".NET","k",2172,107.1,105,765],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","k",2161,101.5,86,1060],["Axum 0.8 (Rust)","Rust","k",2159,104.5,17,1147],["Actix-web 4.20 (Rust)","Rust","k",2156,106.6,25,1509],["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","k",2155,101.0,154,714],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","k",2155,102.8,125,1327],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","k",2147,101.4,150,749],[".NET 10 · EF Core",".NET","k",2147,100.2,138,702],[".NET 11 · EF Core",".NET","k",2145,101.3,129,801],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","k",2142,102.3,70,1283],[".NET 11 · plain Npgsql",".NET","k",2142,107.8,102,1013],[".NET 10 · plain Npgsql",".NET","k",2138,108.3,98,787],["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","k",2137,102.8,129,1355],[".NET 11 · Dapper",".NET","k",2134,102.4,109,1125],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","k",2131,96.4,140,720],["Spring Boot 4.2 (Java 25)","Java","k",2130,109.0,1122,806],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","k",2123,98.7,140,709],["PostgREST 16.6","PostgREST","k",2102,103.5,74,1365],["Deno 2.9","Bun & Deno","k",1907,105.9,388,772],["Bun 1.4","Bun & Deno","k",1902,106.7,222,694],["Fastify 5.12","Node.js","",1893,67.9,499,487],["NestJS 12.6","Node.js","",1814,72.5,559,476],["Express 5.3","Node.js","",1742,71.3,489,454],["Hasura 2.50 (GraphQL)","GraphQL","",1604,71.9,222,678],["Laravel Octane 13.43","PHP","",1064,156.2,628,283],["Django 6.1","Python","",809,175.4,342,225],["FastAPI 0.165","Python","",465,298.1,221,120],["PostGraphile 5.2 (GraphQL)","GraphQL","k",275,327.7,905,153]]},{"u":100,"p":500,"rows":[["Swoole 6.2 (PHP)","PHP","k",644,245.9,66,293],["Go 1.27 · net/http","Go","k",531,275.1,46,224],["Gin 1.12 (Go)","Go","k",528,275.9,44,209],["Laravel Octane 13.43","PHP","",503,287.0,668,137],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","k",477,276.3,91,173],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","k",477,296.9,84,252],["Hasura 2.50 (GraphQL)","GraphQL","k",477,309.4,310,305],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","k",477,271.1,141,174],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","k",476,279.4,80,257],["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","k",476,284.0,138,314],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","k",476,288.5,86,175],[".NET 10 · EF Core",".NET","k",476,288.4,129,166],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","k",476,284.7,136,304],["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","k",475,275.6,131,175],[".NET 11 · EF Core",".NET","k",474,288.7,127,205],[".NET 10 · plain Npgsql",".NET","k",472,310.1,112,177],[".NET 10 · Dapper",".NET","k",471,317.1,137,179],["Actix-web 4.20 (Rust)","Rust","k",470,288.0,35,302],["Axum 0.8 (Rust)","Rust","k",470,294.4,26,269],[".NET 11 · plain Npgsql",".NET","k",470,307.4,122,227],["Spring Boot 4.2 (Java 25)","Java","k",468,315.9,1147,185],["PostgREST 16.6","PostgREST","k",464,304.7,116,428],[".NET 11 · Dapper",".NET","k",462,287.8,143,274],["Deno 2.9","Bun & Deno","k",420,333.6,553,159],["Bun 1.4","Bun & Deno","k",418,323.3,276,154],["Fastify 5.12","Node.js","",352,378.7,774,91],["Express 5.3","Node.js","",345,392.9,746,90],["NestJS 12.6","Node.js","",328,385.7,744,84],["Django 6.1","Python","",217,658.8,564,62],["FastAPI 0.165","Python","",96,1243.4,297,25],["PostGraphile 5.2 (GraphQL)","GraphQL","k",58,780.6,1058,43]]},{"u":200,"p":1,"rows":[["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","",28572,13.2,141,7534],["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","p",28224,13.4,139,9156],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","",27673,13.4,88,7561],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","",26931,13.5,104,7638],["Bun 1.4","Bun & Deno","p",25327,24.1,165,9141],["Deno 2.9","Bun & Deno","",25312,22.4,360,7050],["Gin 1.12 (Go)","Go","p",24778,14.9,51,9072],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","p",21732,16.2,147,6513],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","p",21694,16.2,137,8076],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","p",21681,16.2,91,6480],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","p",21542,16.4,105,7672],["Fastify 5.12","Node.js","",20940,17.9,421,5677],["Spring Boot 4.2 (Java 25)","Java","",20223,32.2,1111,5301],["Go 1.27 · net/http","Go","",20220,19.4,52,5391],[".NET 10 · Dapper",".NET","p",19589,19.0,120,5918],[".NET 10 · plain Npgsql",".NET","p",19580,19.0,116,5893],[".NET 11 · Dapper",".NET","p",19566,19.1,121,7325],[".NET 11 · plain Npgsql",".NET","p",19532,19.2,118,7707],["Swoole 6.2 (PHP)","PHP","",19161,14.4,36,5304],["Actix-web 4.20 (Rust)","Rust","p",18300,17.9,18,8094],["Axum 0.8 (Rust)","Rust","p",18290,17.9,17,8042],["NestJS 12.6","Node.js","",17197,15.4,469,4475],[".NET 11 · EF Core",".NET","",13129,24.4,140,3446],["Express 5.3","Node.js","",12711,22.3,424,3301],[".NET 10 · EF Core",".NET","",12553,24.1,159,3326],["PostGraphile 5.2 (GraphQL)","GraphQL","",6238,83.6,801,1619],["FastAPI 0.165","Python","",5930,77.9,208,1530],["PostgREST 16.6","PostgREST","",4285,53.0,81,1683],["Django 6.1","Python","",2022,123.2,264,576],["Hasura 2.50 (GraphQL)","GraphQL","",1794,123.8,207,709],["Laravel Octane 13.43","PHP","",1643,370.0,546,439]]},{"u":200,"p":10,"rows":[["Gin 1.12 (Go)","Go","k",17293,29.6,55,5221],["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","k",16385,30.4,136,6336],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","k",16369,31.0,134,6632],["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","",16212,30.6,144,4431],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","k",16170,31.4,103,5081],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","k",16134,30.6,96,5192],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","",16042,30.7,166,4434],[".NET 10 · Dapper",".NET","",16041,30.5,122,4713],[".NET 10 · plain Npgsql",".NET","k",16021,31.1,117,4817],[".NET 11 · Dapper",".NET","k",15995,31.0,123,5399],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","",15855,30.5,92,4505],[".NET 11 · plain Npgsql",".NET","k",15828,31.6,124,5708],["Axum 0.8 (Rust)","Rust","k",15820,31.1,18,5528],["Actix-web 4.20 (Rust)","Rust","k",15818,31.6,18,5947],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","",15682,30.6,93,4271],["Bun 1.4","Bun & Deno","k",15283,34.0,181,4570],["Deno 2.9","Bun & Deno","",15049,33.2,372,4372],["Swoole 6.2 (PHP)","PHP","",13718,21.6,41,3503],["Go 1.27 · net/http","Go","",13685,34.0,52,3602],["Spring Boot 4.2 (Java 25)","Java","",13416,42.2,1112,3494],["Fastify 5.12","Node.js","",10981,27.1,448,2861],[".NET 11 · EF Core",".NET","",10321,32.4,150,2704],[".NET 10 · EF Core",".NET","",9917,31.8,165,2617],["NestJS 12.6","Node.js","",9416,28.2,511,2447],["Express 5.3","Node.js","",7765,36.0,454,2030],["PostgREST 16.6","PostgREST","",3986,57.1,79,1500],["FastAPI 0.165","Python","",2801,182.1,211,723],["PostGraphile 5.2 (GraphQL)","GraphQL","k",2490,276.4,796,1009],["Django 6.1","Python","",1746,149.1,274,497],["Hasura 2.50 (GraphQL)","GraphQL","",1695,126.9,213,687],["Laravel Octane 13.43","PHP","",1535,378.4,601,397]]},{"u":200,"p":100,"rows":[["Swoole 6.2 (PHP)","PHP","k",2958,269.2,53,1115],["Go 1.27 · net/http","Go","k",2420,274.5,41,958],["Gin 1.12 (Go)","Go","k",2416,282.3,46,980],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","k",2193,289.9,87,1123],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","k",2192,286.4,162,764],["Axum 0.8 (Rust)","Rust","k",2189,301.4,21,1204],["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","k",2185,287.7,148,1439],[".NET 11 · EF Core",".NET","k",2185,292.2,135,821],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","k",2182,291.7,137,1464],[".NET 10 · EF Core",".NET","k",2181,295.6,148,706],["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","k",2181,294.0,156,747],["Actix-web 4.20 (Rust)","Rust","k",2175,290.3,34,1458],[".NET 11 · plain Npgsql",".NET","k",2175,298.0,116,1078],[".NET 11 · Dapper",".NET","k",2174,295.6,111,1038],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","k",2174,288.5,93,1297],[".NET 10 · Dapper",".NET","k",2173,304.3,114,789],[".NET 10 · plain Npgsql",".NET","k",2173,308.1,108,804],["Spring Boot 4.2 (Java 25)","Java","k",2165,312.4,1133,803],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","k",2163,285.8,165,720],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","k",2158,274.7,177,743],["PostgREST 16.6","PostgREST","k",2143,290.6,100,1325],["Deno 2.9","Bun & Deno","k",1936,302.7,393,774],["Bun 1.4","Bun & Deno","k",1934,306.9,234,702],["Fastify 5.12","Node.js","",1907,140.1,516,498],["NestJS 12.6","Node.js","",1835,145.6,613,478],["Express 5.3","Node.js","",1759,147.6,523,456],["Hasura 2.50 (GraphQL)","GraphQL","",1546,142.2,243,607],["Laravel Octane 13.43","PHP","",1058,396.4,645,282],["Django 6.1","Python","",806,310.8,404,227],["FastAPI 0.165","Python","",465,540.5,224,118],["PostGraphile 5.2 (GraphQL)","GraphQL","k",279,991.4,931,155]]},{"u":200,"p":500,"rows":[["Swoole 6.2 (PHP)","PHP","k",670,678.8,78,302],["Go 1.27 · net/http","Go","k",537,814.2,54,234],["Gin 1.12 (Go)","Go","k",535,832.8,57,220],["Laravel Octane 13.43","PHP","",504,572.9,680,140],["Actix-web 4.20 (Rust)","Rust","k",478,833.6,36,304],["Axum 0.8 (Rust)","Rust","k",478,811.9,33,269],["NpgsqlRest 4.1 AOT · functions","NpgsqlRest","k",478,817.4,98,306],[".NET 11 · plain Npgsql",".NET","k",478,844.1,138,231],["NpgsqlRest 3.21 AOT · functions","NpgsqlRest","k",477,817.7,89,174],[".NET 11 · EF Core",".NET","k",476,827.9,153,211],["NpgsqlRest 3.21 JIT · functions","NpgsqlRest","k",476,836.8,148,180],["NpgsqlRest 4.1 JIT · functions","NpgsqlRest","k",476,799.4,147,302],["NpgsqlRest 4.1 AOT · SQL files","NpgsqlRest","k",476,836.0,101,253],[".NET 10 · plain Npgsql",".NET","k",476,843.4,128,188],["NpgsqlRest 3.21 AOT · SQL files","NpgsqlRest","k",476,801.4,103,177],["NpgsqlRest 3.21 JIT · SQL files","NpgsqlRest","k",476,783.4,160,177],[".NET 10 · Dapper",".NET","k",475,867.4,147,187],[".NET 10 · EF Core",".NET","k",475,787.9,159,177],["PostgREST 16.6","PostgREST","k",475,830.5,142,410],["Hasura 2.50 (GraphQL)","GraphQL","k",475,862.6,318,295],["NpgsqlRest 4.1 JIT · SQL files","NpgsqlRest","k",475,819.1,156,301],[".NET 11 · Dapper",".NET","k",474,843.4,143,247],["Spring Boot 4.2 (Java 25)","Java","k",472,865.4,1158,189],["Deno 2.9","Bun & Deno","k",424,972.4,513,165],["Bun 1.4","Bun & Deno","k",424,964.4,277,155],["Express 5.3","Node.js","",329,862.3,714,83],["Fastify 5.12","Node.js","",328,875.1,700,84],["NestJS 12.6","Node.js","",315,929.2,787,83],["Django 6.1","Python","",212,1140.6,769,60],["FastAPI 0.165","Python","",96,2454.4,303,25],["PostGraphile 5.2 (GraphQL)","GraphQL","k",58,1473.8,1048,41]]}]' :users="100" code-for="Data types" id="daest" param="Rows in the response" param-unit="rows" :size="10" />

At 100 users at the same time, 10 rows, **NpgsqlRest 4.1 JIT · SQL files** is first with 16,948 requests per second, 0.3% ahead of Gin 1.12 (Go). 15 of the 31 services are within 10% of the leader, and the slowest does 1,527.

### The best of each platform

The fastest service of every platform in the main test (100 users, 10 rows). "Compared with the fastest" is its requests per second as a percentage of the service in first place.

| Platform | Its fastest service | Place among the 31 | Requests per second | Compared with the fastest | Its code |
|:---|:---|---:|---:|---:|:---|
| NpgsqlRest | NpgsqlRest 4.1 JIT · SQL files | 1 | 16,948 | 100% | [appsettings.json](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/npgsqlrest-file-jit-v4.1.0/appsettings.json) |
| Go | Gin 1.12 (Go) | 2 | 16,896 | 100% | [main.go](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/gin-app-v1.12.0/main.go) |
| Rust | Axum 0.8 (Rust) | 7 | 15,564 | 92% | [main.rs](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/axum-app-v0.8.9/src/main.rs) |
| .NET | .NET 10 · plain Npgsql | 10 | 15,417 | 91% | [Program.cs](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/net10-minapi-npgsql-jit/Program.cs) |
| Bun & Deno | Bun 1.4 | 12 | 15,325 | 90% | [app.ts](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/bun-app-v1.4.5/app.ts) |
| Java | Spring Boot 4.2 (Java 25) | 18 | 14,165 | 84% | [Application.java](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/java25-spring-boot-v4.2.0/src/main/java/com/example/demo/Application.java) |
| PHP | Swoole 6.2 (PHP) | 19 | 13,913 | 82% | [server.php](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/swoole-php-app-v6.2.6/server.php) |
| Node.js | Fastify 5.12 | 21 | 10,809 | 64% | [app.js](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/fastify-app-v5.12.8/app.js) |
| PostgREST | PostgREST 16.6 | 26 | 4,027 | 24% | [postgrest.conf](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/postgrest-v16.6/postgrest.conf) |
| Python | FastAPI 0.165 | 27 | 2,800 | 17% | [app.py](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/fastapi-app-v0.165.0/app.py) |
| GraphQL | PostGraphile 5.2 (GraphQL) | 28 | 2,465 | 15% | [graphile.config.mjs](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/postgraphile-v5.2.1/graphile.config.mjs) |

### Every measurement of the main test

::: details Latency, CPU, memory and time in PostgreSQL for all 31 services

| # | Service | Requests/s | Median ms | p99 ms | CPU cores used | Requests/s per core | Peak memory MB | Time in PostgreSQL | Out of CPU |
|---:|:---|---:|---:|---:|---:|---:|---:|---:|:---|
| 1 | NpgsqlRest 4.1 JIT · SQL files | 16,948 | 3.47 | 16.9 | 2.74 | 6,182 | 143 | 3% | k6 |
| 2 | Gin 1.12 (Go) | 16,896 | 3.93 | 16.0 | 3.20 | 5,273 | 52 | 3% | k6 |
| 3 | NpgsqlRest 4.1 JIT · functions | 15,940 | 4.06 | 16.8 | 2.56 | 6,217 | 114 | 3% | k6 |
| 4 | NpgsqlRest 3.21 JIT · SQL files | 15,934 | 4.08 | 17.2 | 3.64 | 4,379 | 143 | 3% | service |
| 5 | NpgsqlRest 4.1 AOT · SQL files | 15,861 | 4.07 | 17.3 | 3.11 | 5,102 | 91 | 3% | k6 |
| 6 | NpgsqlRest 4.1 AOT · functions | 15,681 | 4.34 | 16.3 | 3.04 | 5,156 | 86 | 3% | k6 |
| 7 | Axum 0.8 (Rust) | 15,564 | 4.46 | 15.9 | 2.78 | 5,602 | 16 | 3% | PostgreSQL |
| 8 | NpgsqlRest 3.21 JIT · functions | 15,478 | 4.39 | 16.4 | 3.57 | 4,333 | 154 | 3% | service |
| 9 | Actix-web 4.20 (Rust) | 15,433 | 4.52 | 15.9 | 2.68 | 5,750 | 17 | 3% | PostgreSQL |
| 10 | .NET 10 · plain Npgsql | 15,417 | 4.41 | 16.7 | 3.30 | 4,665 | 107 | 2% | k6 |
| 11 | .NET 10 · Dapper | 15,374 | 4.44 | 16.6 | 3.38 | 4,548 | 115 | 2% | k6 |
| 12 | Bun 1.4 | 15,325 | 4.25 | 17.1 | 3.35 | 4,578 | 181 | 3% | k6 |
| 13 | NpgsqlRest 3.21 AOT · SQL files | 15,316 | 4.57 | 16.4 | 3.54 | 4,322 | 89 | 3% | service |
| 14 | .NET 11 · plain Npgsql | 15,292 | 4.37 | 16.8 | 2.78 | 5,506 | 110 | 2% | k6 |
| 15 | .NET 11 · Dapper | 15,286 | 4.42 | 16.5 | 2.90 | 5,273 | 107 | 2% | PostgreSQL |
| 16 | NpgsqlRest 3.21 AOT · functions | 15,171 | 4.53 | 16.2 | 3.44 | 4,408 | 91 | 3% | service |
| 17 | Deno 2.9 | 14,889 | 4.64 | 16.9 | 3.44 | 4,329 | 369 | 3% | service |
| 18 | Spring Boot 4.2 (Java 25) | 14,165 | 5.05 | 17.8 | 3.74 | 3,792 | 1,104 | 3% | service |
| 19 | Swoole 6.2 (PHP) | 13,913 | 6.28 | 12.0 | 3.78 | 3,681 | 38 | 2% | service |
| 20 | Go 1.27 · net/http | 13,690 | 5.52 | 17.2 | 3.70 | 3,704 | 46 | 2% | service |
| 21 | Fastify 5.12 | 10,809 | 8.46 | 12.9 | 3.80 | 2,846 | 427 | 2% | service |
| 22 | .NET 11 · EF Core | 10,375 | 8.38 | 16.6 | 3.79 | 2,737 | 141 | 1% | service |
| 23 | .NET 10 · EF Core | 10,111 | 8.65 | 15.6 | 3.78 | 2,677 | 150 | 1% | service |
| 24 | NestJS 12.6 | 9,351 | 10.18 | 13.3 | 3.82 | 2,451 | 485 | 1% | service |
| 25 | Express 5.3 | 7,733 | 11.24 | 16.9 | 3.88 | 1,992 | 429 | 1% | service |
| 26 | PostgREST 16.6 | 4,027 | 22.41 | 30.3 | 2.63 | 1,531 | 65 | 1% | — |
| 27 | FastAPI 0.165 | 2,800 | 33.46 | 52.4 | 3.90 | 718 | 203 | 0% | service |
| 28 | PostGraphile 5.2 (GraphQL) | 2,465 | 8.50 | 100.8 | 2.62 | 939 | 740 | 2% | k6 |
| 29 | Django 6.1 | 1,788 | 52.18 | 83.8 | 3.51 | 510 | 272 | 1% | service |
| 30 | Hasura 2.50 (GraphQL) | 1,767 | 56.29 | 64.0 | 2.42 | 731 | 199 | 1% | — |
| 31 | Laravel Octane 13.43 | 1,527 | 58.21 | 120.1 | 3.82 | 400 | 562 | 0% | service |

"CPU cores used" is the average CPU of the service during the test (it may use 4). "Time in PostgreSQL" is the share of an average request that PostgreSQL spent executing the statement.

:::

## All tests of this kind

Requests per second of every service in every test of this kind. Each column is one test; a higher number is better.

**1 row**

| Service | 1 users, 1 row | 50 users, 1 row | 100 users, 1 row | 200 users, 1 row |
|:---|---:|---:|---:|---:|
| NpgsqlRest 3.21 JIT · SQL files | 638 | **27,073** | **27,928** | **28,572** |
| NpgsqlRest 4.1 JIT · SQL files | 668 | 26,376 | 27,208ᵖ | 28,224ᵖ |
| NpgsqlRest 3.21 AOT · SQL files | 615 | 25,840 | 27,411 | 27,673 |
| NpgsqlRest 4.1 AOT · SQL files | 634 | 23,916 | 25,913 | 26,931 |
| Bun 1.4 | 762 | 24,481ᵖ | 25,089ᵖ | 25,327ᵖ |
| Deno 2.9 | 674 | 24,197ᵖ | 24,625 | 25,312 |
| Gin 1.12 (Go) | 701 | 24,169ᵖ | 24,446ᵖ | 24,778ᵖ |
| NpgsqlRest 3.21 JIT · functions | 619 | 20,972 | 21,392 | 21,732ᵖ |
| NpgsqlRest 4.1 JIT · functions | 649 | 20,789ᵖ | 21,263ᵖ | 21,694ᵖ |
| NpgsqlRest 3.21 AOT · functions | 563 | 20,110ᵖ | 21,387ᵖ | 21,681ᵖ |
| NpgsqlRest 4.1 AOT · functions | 624 | 20,419ᵖ | 21,134ᵖ | 21,542ᵖ |
| Fastify 5.12 | 571 | 20,511 | 21,185 | 20,940 |
| Spring Boot 4.2 (Java 25) | 614 | 21,048 | 21,905 | 20,223 |
| Go 1.27 · net/http | 594 | 19,053 | 20,633 | 20,220 |
| .NET 10 · Dapper | 591 | 19,296ᵖ | 19,370 | 19,589ᵖ |
| .NET 10 · plain Npgsql | 609 | 19,400 | 19,366ᵖ | 19,580ᵖ |
| .NET 11 · Dapper | 570 | 19,138ᵖ | 19,320ᵖ | 19,566ᵖ |
| .NET 11 · plain Npgsql | 650 | 19,176ᵖ | 19,301ᵖ | 19,532ᵖ |
| Swoole 6.2 (PHP) | **777** | 17,269ᵖ | 18,582 | 19,161 |
| Actix-web 4.20 (Rust) | 674 | 18,356ᵖ | 17,991ᵖ | 18,300ᵖ |
| Axum 0.8 (Rust) | 768 | 18,559ᵖ | 18,081ᵖ | 18,290ᵖ |
| NestJS 12.6 | 513 | 16,490 | 16,687 | 17,197 |
| .NET 11 · EF Core | 411 | 12,805 | 13,266 | 13,129 |
| Express 5.3 | 571 | 12,266 | 12,686 | 12,711 |
| .NET 10 · EF Core | 424 | 12,055 | 12,753 | 12,553 |
| PostGraphile 5.2 (GraphQL) | 310 | 6,786 | 7,002 | 6,238 |
| FastAPI 0.165 | 648 | 5,618 | 5,995 | 5,930 |
| PostgREST 16.6 | 392 | 4,420 | 4,294 | 4,285 |
| Django 6.1 | 249 | 2,121 | 2,081 | 2,022 |
| Hasura 2.50 (GraphQL) | 269 | 1,964 | 1,934 | 1,794 |
| Laravel Octane 13.43 | 285 | 1,634 | 1,628 | 1,643 |

**10 rows**

| Service | 1 users, 10 rows | 50 users, 10 rows | 100 users, 10 rows | 200 users, 10 rows |
|:---|---:|---:|---:|---:|
| NpgsqlRest 4.1 JIT · SQL files | 432 | **16,382** | **16,948**ᵏ | 16,385ᵏ |
| Gin 1.12 (Go) | **444** | 15,545 | 16,896ᵏ | **17,293**ᵏ |
| NpgsqlRest 4.1 JIT · functions | 369 | 15,033 | 15,940ᵏ | 16,369ᵏ |
| NpgsqlRest 3.21 JIT · SQL files | 432 | 15,022 | 15,934 | 16,212 |
| NpgsqlRest 4.1 AOT · SQL files | 418 | 15,539 | 15,861ᵏ | 16,170ᵏ |
| NpgsqlRest 4.1 AOT · functions | 395 | 14,157 | 15,681ᵏ | 16,134ᵏ |
| Axum 0.8 (Rust) | 304 | 14,157ᵖ | 15,564ᵖ | 15,820ᵏ |
| NpgsqlRest 3.21 JIT · functions | 375 | 14,399 | 15,478 | 16,042 |
| Actix-web 4.20 (Rust) | 287 | 13,901ᵖ | 15,433ᵖ | 15,818ᵏ |
| .NET 10 · plain Npgsql | 375 | 14,211 | 15,417ᵏ | 16,021ᵏ |
| .NET 10 · Dapper | 418 | 14,132 | 15,374ᵏ | 16,041 |
| Bun 1.4 | 422 | 14,001 | 15,325ᵏ | 15,283ᵏ |
| NpgsqlRest 3.21 AOT · SQL files | 406 | 14,118 | 15,316 | 15,682 |
| .NET 11 · plain Npgsql | 378 | 13,850 | 15,292ᵏ | 15,828ᵏ |
| .NET 11 · Dapper | 408 | 13,994 | 15,286ᵖ | 15,995ᵏ |
| NpgsqlRest 3.21 AOT · functions | 354 | 14,234 | 15,171 | 15,855 |
| Deno 2.9 | 350 | 13,701 | 14,889 | 15,049 |
| Spring Boot 4.2 (Java 25) | 328 | 13,278 | 14,165 | 13,416 |
| Swoole 6.2 (PHP) | 288 | 13,308 | 13,913 | 13,718 |
| Go 1.27 · net/http | 365 | 12,566 | 13,690 | 13,685 |
| Fastify 5.12 | 402 | 10,503 | 10,809 | 10,981 |
| .NET 11 · EF Core | 312 | 9,845 | 10,375 | 10,321 |
| .NET 10 · EF Core | 307 | 9,575 | 10,111 | 9,917 |
| NestJS 12.6 | 359 | 9,222 | 9,351 | 9,416 |
| Express 5.3 | 330 | 7,592 | 7,733 | 7,765 |
| PostgREST 16.6 | 194 | 4,213 | 4,027 | 3,986 |
| FastAPI 0.165 | 301 | 2,730 | 2,800 | 2,801 |
| PostGraphile 5.2 (GraphQL) | 123 | 2,392ᵏ | 2,465ᵏ | 2,490ᵏ |
| Django 6.1 | 219 | 1,820 | 1,788 | 1,746 |
| Hasura 2.50 (GraphQL) | 218 | 1,829 | 1,767 | 1,695 |
| Laravel Octane 13.43 | 190 | 1,528 | 1,527 | 1,535 |

**100 rows**

| Service | 1 users, 100 rows | 50 users, 100 rows | 100 users, 100 rows | 200 users, 100 rows |
|:---|---:|---:|---:|---:|
| Swoole 6.2 (PHP) | 103 | **2,806**ᵏ | **2,920**ᵏ | **2,958**ᵏ |
| Go 1.27 · net/http | 101 | 2,277ᵏ | 2,384ᵏ | 2,420ᵏ |
| Gin 1.12 (Go) | 101 | 2,285ᵏ | 2,390ᵏ | 2,416ᵏ |
| NpgsqlRest 4.1 AOT · functions | 103 | 2,055ᵏ | 2,142ᵏ | 2,193ᵏ |
| NpgsqlRest 3.21 JIT · functions | 101 | 2,052ᵏ | 2,147ᵏ | 2,192ᵏ |
| Axum 0.8 (Rust) | 93 | 2,040ᵏ | 2,159ᵏ | 2,189ᵏ |
| NpgsqlRest 4.1 JIT · SQL files | **108** | 2,063ᵏ | 2,137ᵏ | 2,185ᵏ |
| .NET 11 · EF Core | 97 | 2,037ᵏ | 2,145ᵏ | 2,185ᵏ |
| NpgsqlRest 4.1 JIT · functions | 104 | 2,033ᵏ | 2,155ᵏ | 2,182ᵏ |
| .NET 10 · EF Core | 97 | 2,040ᵏ | 2,147ᵏ | 2,181ᵏ |
| NpgsqlRest 3.21 JIT · SQL files | 106 | 2,051ᵏ | 2,155ᵏ | 2,181ᵏ |
| Actix-web 4.20 (Rust) | 90 | 2,054ᵏ | 2,156ᵏ | 2,175ᵏ |
| .NET 11 · plain Npgsql | 96 | 2,034ᵏ | 2,142ᵏ | 2,175ᵏ |
| .NET 11 · Dapper | 95 | 2,008ᵏ | 2,134ᵏ | 2,174ᵏ |
| NpgsqlRest 4.1 AOT · SQL files | 106 | 2,034ᵏ | 2,161ᵏ | 2,174ᵏ |
| .NET 10 · Dapper | 94 | 2,024ᵏ | 2,172ᵏ | 2,173ᵏ |
| .NET 10 · plain Npgsql | 94 | 2,054ᵏ | 2,138ᵏ | 2,173ᵏ |
| Spring Boot 4.2 (Java 25) | 87 | 2,040ᵏ | 2,130ᵏ | 2,165ᵏ |
| NpgsqlRest 3.21 AOT · functions | 100 | 2,023ᵏ | 2,123ᵏ | 2,163ᵏ |
| NpgsqlRest 3.21 AOT · SQL files | 104 | 2,025ᵏ | 2,131ᵏ | 2,158ᵏ |
| PostgREST 16.6 | 68 | 1,997ᵏ | 2,102ᵏ | 2,143ᵏ |
| Deno 2.9 | 92 | 1,802ᵏ | 1,907ᵏ | 1,936ᵏ |
| Bun 1.4 | 91 | 1,802ᵏ | 1,902ᵏ | 1,934ᵏ |
| Fastify 5.12 | 93 | 1,822 | 1,893 | 1,907 |
| NestJS 12.6 | 90 | 1,761 | 1,814 | 1,835 |
| Express 5.3 | 89 | 1,698 | 1,742 | 1,759 |
| Hasura 2.50 (GraphQL) | 74 | 1,871 | 1,604 | 1,546 |
| Laravel Octane 13.43 | 78 | 1,027 | 1,064 | 1,058 |
| Django 6.1 | 78 | 822 | 809 | 806 |
| FastAPI 0.165 | 76 | 460 | 465 | 465 |
| PostGraphile 5.2 (GraphQL) | 20 | 268ᵏ | 275ᵏ | 279ᵏ |

**500 rows**

| Service | 1 users, 500 rows | 50 users, 500 rows | 100 users, 500 rows | 200 users, 500 rows |
|:---|---:|---:|---:|---:|
| Swoole 6.2 (PHP) | **27** | **616**ᵏ | **644**ᵏ | **670**ᵏ |
| Go 1.27 · net/http | 24 | 512ᵏ | 531ᵏ | 537ᵏ |
| Gin 1.12 (Go) | 24 | 507ᵏ | 528ᵏ | 535ᵏ |
| Laravel Octane 13.43 | 25 | 494 | 503 | 504 |
| Actix-web 4.20 (Rust) | 23 | 452ᵏ | 470ᵏ | 478ᵏ |
| Axum 0.8 (Rust) | 23 | 452ᵏ | 470ᵏ | 478ᵏ |
| NpgsqlRest 4.1 AOT · functions | 26 | 460ᵏ | 476ᵏ | 478ᵏ |
| .NET 11 · plain Npgsql | 24 | 454ᵏ | 470ᵏ | 478ᵏ |
| NpgsqlRest 3.21 AOT · functions | 26 | 458ᵏ | 476ᵏ | 477ᵏ |
| .NET 11 · EF Core | 25 | 459ᵏ | 474ᵏ | 476ᵏ |
| NpgsqlRest 3.21 JIT · functions | 26 | 460ᵏ | 477ᵏ | 476ᵏ |
| NpgsqlRest 4.1 JIT · functions | 26 | 458ᵏ | 476ᵏ | 476ᵏ |
| NpgsqlRest 4.1 AOT · SQL files | 26 | 459ᵏ | 477ᵏ | 476ᵏ |
| .NET 10 · plain Npgsql | 24 | 453ᵏ | 472ᵏ | 476ᵏ |
| NpgsqlRest 3.21 AOT · SQL files | 26 | 459ᵏ | 477ᵏ | 476ᵏ |
| NpgsqlRest 3.21 JIT · SQL files | 26 | 460ᵏ | 475ᵏ | 476ᵏ |
| .NET 10 · Dapper | 24 | 451ᵏ | 471ᵏ | 475ᵏ |
| .NET 10 · EF Core | 26 | 460ᵏ | 476ᵏ | 475ᵏ |
| PostgREST 16.6 | 19 | 449ᵏ | 464ᵏ | 475ᵏ |
| Hasura 2.50 (GraphQL) | 22 | 457ᵏ | 477ᵏ | 475ᵏ |
| NpgsqlRest 4.1 JIT · SQL files | 27 | 460ᵏ | 476ᵏ | 475ᵏ |
| .NET 11 · Dapper | 24 | 446ᵏ | 462ᵏ | 474ᵏ |
| Spring Boot 4.2 (Java 25) | 21 | 452ᵏ | 468ᵏ | 472ᵏ |
| Deno 2.9 | 22 | 406ᵏ | 420ᵏ | 424ᵏ |
| Bun 1.4 | 22 | 406ᵏ | 418ᵏ | 424ᵏ |
| Express 5.3 | 22 | 364 | 345 | 329 |
| Fastify 5.12 | 22 | 371 | 352 | 328 |
| NestJS 12.6 | 22 | 362 | 328 | 315 |
| Django 6.1 | 17 | 212 | 217 | 212 |
| FastAPI 0.165 | 16 | 97 | 96 | 96 |
| PostGraphile 5.2 (GraphQL) | 4 | 57ᵏ | 58ᵏ | 58ᵏ |

**Bold** is the best of the column. ᵏ the load generator was out of CPU in that test and the service was not; ᵖ the same for PostgreSQL.


---

**Previous:** [← Overall Results](/blog/benchmarks-2026-11/overall) · **Next:** [Minimal Request →](/blog/benchmarks-2026-11/minimal)
