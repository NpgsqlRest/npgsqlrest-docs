---
layout: doc
outline: [2, 3]
pageClass: bench-page
date: "2026-11-28"
title: "Resources: Memory, CPU, Startup and Size — Benchmark, November 2026"
titleTemplate: NpgsqlRest
description: "What each of the 31 services costs to run: memory under load and idle, CPU per request, startup time, image size and time in PostgreSQL."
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

# Resources: Memory, CPU, Startup and Size

<p class="blog-meta">
<span class="tag">Benchmark</span> · <span class="tag">November 2026</span> · <span class="tag">Resources</span>
</p>

::: warning Before you trust these numbers
- **The author of NpgsqlRest runs this benchmark**, and NpgsqlRest is one of the services in it.
- **The analysis was written with AI assistance** from the raw data, then reviewed and edited.
- **Every test ran once, on one machine.** Treat differences of a few percent as a tie.
- **Everything is public so you can check it:** [the code of every service](/blog/benchmarks-2026-11/services#the-code-that-ran), [the data, and everything that went wrong](/blog/benchmarks-2026-11/data), and how to [run it yourself](/blog/benchmarks-2026-11/data#run-it-yourself). Corrections and pull requests are welcome.
:::

<BenchFilter />

Throughput says how much a service can do. This page is about what it takes: the memory it holds, the CPU a request costs, how long it takes to start, and how large it is to ship. For a service that runs in a container and is billed by memory and CPU, these numbers decide more than the top of a throughput chart.

Memory and CPU were sampled once a second for every container, during the tests of that service only. Memory is what `docker stats` reports: the container's memory without the file cache the kernel can drop. In all charts on this page **lower is better**, except the last one.

## Memory under load

The highest memory of the service container in any of its 44 tests.

<BenchChart :rows='[["Go 1.27 · net/http",80.01,"Go"],["Gin 1.12 (Go)",98.46,"Go"],["NpgsqlRest 4.1 AOT · functions",132.99,"NpgsqlRest"],["Axum 0.8 (Rust)",133.18,"Rust"],["Actix-web 4.20 (Rust)",137.46,"Rust"],["PostgREST 16.6",141.99,"PostgREST"],["Swoole 6.2 (PHP)",146.01,"PHP"],["NpgsqlRest 4.1 AOT · SQL files",190.36,"NpgsqlRest"],["NpgsqlRest 4.1 JIT · functions",204.5,"NpgsqlRest"],["NpgsqlRest 4.1 JIT · SQL files",223.91,"NpgsqlRest"],[".NET 10 · Dapper",288.71,".NET"],["Bun 1.4",292.14,"Bun & Deno"],["FastAPI 0.165",303.19,"Python"],[".NET 10 · EF Core",311.57,".NET"],[".NET 10 · plain Npgsql",316.96,".NET"],[".NET 11 · Dapper",319.0,".NET"],[".NET 11 · plain Npgsql",340.9,".NET"],[".NET 11 · EF Core",348.4,".NET"],["NpgsqlRest 3.21 AOT · functions",364.8,"NpgsqlRest"],["NpgsqlRest 3.21 JIT · functions",421.51,"NpgsqlRest"],["NpgsqlRest 3.21 AOT · SQL files",435.64,"NpgsqlRest"],["NpgsqlRest 3.21 JIT · SQL files",541.56,"NpgsqlRest"],["Deno 2.9",552.88,"Bun & Deno"],["Express 5.3",745.59,"Node.js"],["Django 6.1",769.33,"Python"],["Fastify 5.12",773.53,"Node.js"],["NestJS 12.6",809.82,"Node.js"],["Laravel Octane 13.43",977.46,"PHP"],["PostGraphile 5.2 (GraphQL)",1309.23,"GraphQL"],["Spring Boot 4.2 (Java 25)",1619.58,"Java"],["Hasura 2.50 (GraphQL)",2571.4,"GraphQL"]]' unit="MB" title="The most memory each service used in any test" :lower="true" note="Megabytes of memory at the worst moment of all 44 tests." />

### Peak memory by kind of test

The highest memory during the tests of each type, in MB. This is where it shows which kind of request makes a service grow.

| Service | Data types | Minimal request | POST body | Nested JSON | Large payload | Many parameters | Table lookup | Table list page | Table insert | Highest |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Go 1.27 · net/http | 54 | 60 | 48 | 42 | 80 | 50 | 50 | 50 | 48 | **80** |
| Gin 1.12 (Go) | 57 | 63 | 51 | 42 | 98 | 48 | 45 | 53 | 49 | **98** |
| NpgsqlRest 4.1 AOT · functions | 105 | 104 | 83 | 65 | 133 | 128 | 97 | 88 | 118 | **133** |
| Axum 0.8 (Rust) | 33 | 29 | 22 | 22 | 133 | 37 | 22 | 22 | 23 | **133** |
| Actix-web 4.20 (Rust) | 36 | 34 | 33 | 32 | 137 | 83 | 83 | 82 | 32 | **137** |
| PostgREST 16.6 | 142 | 125 | 101 | 80 | 137 | 86 | 88 | 88 | 96 | **142** |
| Swoole 6.2 (PHP) | 78 | 89 | 86 | 84 | 146 | 142 | 142 | 142 | 145 | **146** |
| NpgsqlRest 4.1 AOT · SQL files | 104 | 108 | 74 | 82 | 179 | 190 | 89 | 90 | 110 | **190** |
| NpgsqlRest 4.1 JIT · functions | 147 | 167 | 163 | 129 | 204 | 197 | 195 | 152 | 157 | **204** |
| NpgsqlRest 4.1 JIT · SQL files | 156 | 161 | 142 | 130 | 224 | 191 | 192 | 166 | 154 | **224** |
| .NET 10 · Dapper | 147 | 131 | 123 | 114 | 289 | 275 | 165 | 187 | 163 | **289** |
| Bun 1.4 | 277 | 176 | 186 | 172 | 292 | 169 | 163 | 174 | 163 | **292** |
| FastAPI 0.165 | 303 | 291 | 288 | 288 | 299 | 298 | 298 | 296 | 297 | **303** |
| .NET 10 · EF Core | 165 | 189 | 175 | 172 | 312 | 290 | 235 | 244 | 247 | **312** |
| .NET 10 · plain Npgsql | 128 | 129 | 116 | 106 | 317 | 254 | 135 | 137 | 135 | **317** |
| .NET 11 · Dapper | 143 | 135 | 147 | 119 | 319 | 280 | 201 | 185 | 160 | **319** |
| .NET 11 · plain Npgsql | 138 | 125 | 118 | 120 | 341 | 281 | 152 | 164 | 153 | **341** |
| .NET 11 · EF Core | 153 | 181 | 178 | 167 | 348 | 294 | 221 | 220 | 231 | **348** |
| NpgsqlRest 3.21 AOT · functions | 165 | 109 | 125 | 101 | 365 | 305 | 198 | 143 | 158 | **365** |
| NpgsqlRest 3.21 JIT · functions | 166 | 179 | 166 | 140 | 422 | 394 | 280 | 280 | 252 | **422** |
| NpgsqlRest 3.21 AOT · SQL files | 177 | 115 | 110 | 96 | 436 | 347 | 124 | 126 | 166 | **436** |
| NpgsqlRest 3.21 JIT · SQL files | 160 | 163 | 153 | 149 | 542 | 394 | 223 | 208 | 228 | **542** |
| Deno 2.9 | 553 | 395 | 389 | 299 | 464 | 401 | 396 | 401 | 396 | **553** |
| Express 5.3 | 746 | 433 | 447 | 450 | 724 | 615 | 645 | 652 | 647 | **746** |
| Django 6.1 | 769 | 443 | 435 | 447 | 601 | 507 | 519 | 530 | 543 | **769** |
| Fastify 5.12 | 774 | 410 | 424 | 428 | 761 | 544 | 536 | 545 | 543 | **774** |
| NestJS 12.6 | 787 | 521 | 507 | 506 | 810 | 672 | 697 | 690 | 700 | **810** |
| Laravel Octane 13.43 | 680 | 663 | 748 | 815 | 898 | 910 | 921 | 951 | 977 | **977** |
| PostGraphile 5.2 (GraphQL) | 1,058 | 994 | 907 | 844 | 1,309 | 1,120 | 1,043 | 971 | 940 | **1,309** |
| Spring Boot 4.2 (Java 25) | 1,158 | 1,188 | 1,244 | 1,275 | 1,313 | 1,589 | 1,599 | 1,609 | 1,620 | **1,620** |
| Hasura 2.50 (GraphQL) | 318 | 231 | 221 | 212 | 2,571 | 206 | 199 | 207 | 208 | **2,571** |

## Memory when idle

Each service was restarted before the tests and its memory read ten seconds after its first answer, before any load. This is what it costs to keep a service that is doing nothing.

<BenchChart :rows='[["Axum 0.8 (Rust)",2.6,"Rust"],["Actix-web 4.20 (Rust)",3.4,"Rust"],["Go 1.27 · net/http",4.9,"Go"],["Gin 1.12 (Go)",5.2,"Go"],["PostgREST 16.6",7.2,"PostgREST"],["Swoole 6.2 (PHP)",14.4,"PHP"],["NpgsqlRest 3.21 AOT · functions",21.3,"NpgsqlRest"],["NpgsqlRest 3.21 AOT · SQL files",22.1,"NpgsqlRest"],["NpgsqlRest 4.1 AOT · functions",22.8,"NpgsqlRest"],["NpgsqlRest 4.1 AOT · SQL files",23.9,"NpgsqlRest"],[".NET 10 · plain Npgsql",32.4,".NET"],[".NET 11 · plain Npgsql",33.1,".NET"],[".NET 10 · Dapper",33.5,".NET"],[".NET 11 · Dapper",33.9,".NET"],["NpgsqlRest 4.1 JIT · functions",38.9,"NpgsqlRest"],["NpgsqlRest 4.1 JIT · SQL files",39.4,"NpgsqlRest"],["Bun 1.4",43.1,"Bun & Deno"],[".NET 10 · EF Core",45.5,".NET"],[".NET 11 · EF Core",46.5,".NET"],["NpgsqlRest 3.21 JIT · functions",47.6,"NpgsqlRest"],["NpgsqlRest 3.21 JIT · SQL files",48.6,"NpgsqlRest"],["Deno 2.9",90.0,"Bun & Deno"],["Express 5.3",102.7,"Node.js"],["Fastify 5.12",123.6,"Node.js"],["Django 6.1",133.6,"Python"],["Hasura 2.50 (GraphQL)",159.1,"GraphQL"],["FastAPI 0.165",188.9,"Python"],["Spring Boot 4.2 (Java 25)",202.6,"Java"],["NestJS 12.6",210.5,"Node.js"],["PostGraphile 5.2 (GraphQL)",372.2,"GraphQL"],["Laravel Octane 13.43",452.5,"PHP"]]' unit="MB" title="Memory when idle" :digits="1" :lower="true" note="Megabytes the service holds ten seconds after it started, before it has served any load." />

Services that start one process or several workers per CPU core (the Node.js ones, PostGraphile, Laravel Octane, Django, FastAPI) hold that memory once per worker; here each service has 4 cores.

## Time to the first answer

From restarting the container to the first correct response, polled every 20 ms. It matters for scaling out quickly, for deployments, and for platforms that start a service on demand.

<BenchChart :rows='[["Actix-web 4.20 (Rust)",47.0,"Rust"],["Axum 0.8 (Rust)",51.0,"Rust"],["Go 1.27 · net/http",53.0,"Go"],["Gin 1.12 (Go)",55.0,"Go"],["Swoole 6.2 (PHP)",111.0,"PHP"],["Bun 1.4",153.0,"Bun & Deno"],["PostgREST 16.6",165.0,"PostgREST"],["Deno 2.9",167.0,"Bun & Deno"],["NpgsqlRest 3.21 AOT · SQL files",195.0,"NpgsqlRest"],["NpgsqlRest 3.21 AOT · functions",231.0,"NpgsqlRest"],["NpgsqlRest 4.1 AOT · SQL files",244.0,"NpgsqlRest"],["NpgsqlRest 4.1 AOT · functions",287.0,"NpgsqlRest"],["Express 5.3",322.0,"Node.js"],["Fastify 5.12",372.0,"Node.js"],["Django 6.1",373.0,"Python"],[".NET 11 · Dapper",506.0,".NET"],[".NET 11 · plain Npgsql",508.0,".NET"],[".NET 10 · plain Npgsql",547.0,".NET"],["FastAPI 0.165",600.0,"Python"],[".NET 10 · Dapper",603.0,".NET"],["NestJS 12.6",827.0,"Node.js"],["PostGraphile 5.2 (GraphQL)",943.0,"GraphQL"],[".NET 10 · EF Core",998.0,".NET"],[".NET 11 · EF Core",1019.0,".NET"],["NpgsqlRest 3.21 JIT · functions",1064.0,"NpgsqlRest"],["NpgsqlRest 3.21 JIT · SQL files",1104.0,"NpgsqlRest"],["Laravel Octane 13.43",1166.0,"PHP"],["NpgsqlRest 4.1 JIT · functions",1213.0,"NpgsqlRest"],["NpgsqlRest 4.1 JIT · SQL files",1254.0,"NpgsqlRest"],["Hasura 2.50 (GraphQL)",2365.0,"GraphQL"],["Spring Boot 4.2 (Java 25)",2518.0,"Java"]]' unit="ms" title="Time to the first answer" :lower="true" note="Milliseconds from starting the service until it answers its first request correctly. 1,000 ms is one second." />

## Image size

<BenchChart :rows='[["Go 1.27 · net/http",7.6,"Go"],["Gin 1.12 (Go)",12.3,"Go"],["PostgREST 16.6",19.6,"PostgREST"],["Axum 0.8 (Rust)",29.3,"Rust"],["Actix-web 4.20 (Rust)",30.3,"Rust"],["NpgsqlRest 3.21 AOT · SQL files",57.5,"NpgsqlRest"],["NpgsqlRest 3.21 AOT · functions",57.5,"NpgsqlRest"],["NpgsqlRest 4.1 AOT · SQL files",59.0,"NpgsqlRest"],["NpgsqlRest 4.1 AOT · functions",59.0,"NpgsqlRest"],["FastAPI 0.165",62.2,"Python"],["Django 6.1",67.4,"Python"],["Deno 2.9",69.7,"Bun & Deno"],["NestJS 12.6",84.5,"Node.js"],["Express 5.3",85.1,"Node.js"],["Fastify 5.12",87.5,"Node.js"],[".NET 10 · plain Npgsql",93.8,".NET"],[".NET 10 · Dapper",94.0,".NET"],[".NET 10 · EF Core",95.5,".NET"],["Spring Boot 4.2 (Java 25)",96.2,"Java"],["Bun 1.4",99.5,"Bun & Deno"],[".NET 11 · plain Npgsql",107.7,".NET"],[".NET 11 · Dapper",107.8,".NET"],["NpgsqlRest 3.21 JIT · SQL files",108.4,"NpgsqlRest"],["NpgsqlRest 3.21 JIT · functions",108.4,"NpgsqlRest"],[".NET 11 · EF Core",109.6,".NET"],["NpgsqlRest 4.1 JIT · SQL files",123.4,"NpgsqlRest"],["NpgsqlRest 4.1 JIT · functions",123.4,"NpgsqlRest"],["Hasura 2.50 (GraphQL)",206.4,"GraphQL"],["Swoole 6.2 (PHP)",219.8,"PHP"],["PostGraphile 5.2 (GraphQL)",220.3,"GraphQL"],["Laravel Octane 13.43",253.1,"PHP"]]' unit="MB" title="Size of the container image" :lower="true" note="Megabytes to download and store in order to run the service." />

The NpgsqlRest and PostgREST images are the published ones; the others are built from the Dockerfile in each service directory.

## CPU: requests per core

Requests per second for each CPU core the service used, averaged over all 44 tests. **Higher is better.** Unlike throughput, this is not capped when the load generator is the limit.

<BenchChart :rows='[["NpgsqlRest 4.1 JIT · SQL files",4131.34,"NpgsqlRest"],["NpgsqlRest 4.1 JIT · functions",4079.24,"NpgsqlRest"],["Actix-web 4.20 (Rust)",3949.34,"Rust"],["Axum 0.8 (Rust)",3860.54,"Rust"],["Gin 1.12 (Go)",3846.24,"Go"],["Go 1.27 · net/http",3674.13,"Go"],["Bun 1.4",3629.62,"Bun & Deno"],[".NET 11 · plain Npgsql",3568.85,".NET"],["NpgsqlRest 4.1 AOT · SQL files",3557.16,"NpgsqlRest"],["Deno 2.9",3548.69,"Bun & Deno"],["NpgsqlRest 4.1 AOT · functions",3538.79,"NpgsqlRest"],[".NET 11 · Dapper",3474.27,".NET"],[".NET 10 · plain Npgsql",2959.99,".NET"],[".NET 10 · Dapper",2876.11,".NET"],["Swoole 6.2 (PHP)",2861.12,"PHP"],["NpgsqlRest 3.21 AOT · SQL files",2842.19,"NpgsqlRest"],["NpgsqlRest 3.21 JIT · SQL files",2828.93,"NpgsqlRest"],["NpgsqlRest 3.21 AOT · functions",2827.56,"NpgsqlRest"],["NpgsqlRest 3.21 JIT · functions",2779.12,"NpgsqlRest"],["Fastify 5.12",2611.88,"Node.js"],["Spring Boot 4.2 (Java 25)",2470.49,"Java"],["NestJS 12.6",2008.31,"Node.js"],["Express 5.3",2005.11,"Node.js"],[".NET 11 · EF Core",1757.78,".NET"],[".NET 10 · EF Core",1603.77,".NET"],["PostgREST 16.6",1507.75,"PostgREST"],["Hasura 2.50 (GraphQL)",942.2,"GraphQL"],["PostGraphile 5.2 (GraphQL)",831.7,"GraphQL"],["FastAPI 0.165",782.57,"Python"],["Django 6.1",431.75,"Python"],["Laravel Octane 13.43",366.09,"PHP"]]' unit="req/s per core" title="Requests per second for each CPU core the service used" note="How much work a service gets out of one CPU core, averaged over all 44 tests." />

## Time in PostgreSQL

PostgreSQL counted every statement and the time it spent executing it, per test (`pg_stat_statements`, reset before each test). Dividing that time by the average response time gives the share of a request that was the database's work. The rest is the service, the driver, and the network between the containers.

The table shows that share for the main test of each type. Where it is low, the service is the cost; where it is high, there is little left for a framework to win or lose.

| Service | Data types | Minimal request | POST body | Nested JSON | Large payload | Many parameters | Table lookup | Table list page | Table insert |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| NpgsqlRest 3.21 AOT · SQL files | 3% | 0% | 2% | 11% | 7% | 0% | 3% | 4% | 1% |
| NpgsqlRest 3.21 AOT · functions | 3% | 0% | 2% | 10% | 36% | 0% | 3% | 4% | 3% |
| NpgsqlRest 3.21 JIT · SQL files | 3% | 0% | 2% | 11% | 7% | 0% | 3% | 4% | 1% |
| NpgsqlRest 3.21 JIT · functions | 3% | 0% | 2% | 10% | 37% | 0% | 3% | 5% | 3% |
| NpgsqlRest 4.1 AOT · SQL files | 3% | 0% | 2% | 11% | 12% | 0% | 3% | 4% | 1% |
| NpgsqlRest 4.1 AOT · functions | 3% | 0% | 2% | 10% | 57% | 0% | 3% | 4% | 3% |
| NpgsqlRest 4.1 JIT · SQL files | 3% | 0% | 2% | 11% | 12% | 0% | 3% | 5% | 1% |
| NpgsqlRest 4.1 JIT · functions | 3% | 0% | 2% | 10% | 59% | 0% | 3% | 5% | 3% |
| .NET 10 · Dapper | 2% | 0% | 1% | 5% | 4% | 0% | 2% | 2% | 4% |
| .NET 10 · EF Core | 1% | 0% | 0% | 3% | 3% | 0% | 1% | 1% | 3% |
| .NET 10 · plain Npgsql | 2% | 0% | 1% | 5% | 4% | 0% | 2% | 3% | 4% |
| .NET 11 · Dapper | 2% | 0% | 1% | 5% | 3% | 0% | 2% | 2% | 4% |
| .NET 11 · EF Core | 1% | 0% | 0% | 3% | 3% | 0% | 1% | 1% | 3% |
| .NET 11 · plain Npgsql | 2% | 0% | 1% | 5% | 3% | 0% | 2% | 2% | 3% |
| Gin 1.12 (Go) | 3% | 0% | 1% | 11% | 39% | 3% | 4% | 6% | 3% |
| Go 1.27 · net/http | 2% | 0% | 1% | 11% | 43% | 4% | 4% | 7% | 3% |
| Actix-web 4.20 (Rust) | 3% | 0% | 1% | 6% | 10% | 0% | 3% | 5% | 3% |
| Axum 0.8 (Rust) | 3% | 0% | 1% | 6% | 11% | 0% | 3% | 5% | 3% |
| Spring Boot 4.2 (Java 25) | 3% | 0% | 2% | 10% | 34% | 2% | 4% | 5% | 3% |
| Express 5.3 | 1% | 0% | 1% | 8% | 9% | 0% | 2% | 2% | 2% |
| Fastify 5.12 | 2% | 0% | 1% | 9% | 11% | 0% | 2% | 3% | 2% |
| NestJS 12.6 | 1% | 0% | 1% | 8% | 10% | 0% | 2% | 3% | 2% |
| Bun 1.4 | 3% | 0% | 2% | 10% | 33% | 3% | 4% | 5% | 3% |
| Deno 2.9 | 3% | 0% | 2% | 10% | 43% | 3% | 3% | 4% | 3% |
| Django 6.1 | 1% | 0% | 0% | 1% | 5% | 0% | 0% | 1% | 0% |
| FastAPI 0.165 | 0% | 0% | 0% | 0% | 7% | 0% | 0% | 0% | 0% |
| Laravel Octane 13.43 | 0% | 0% | 0% | 1% | 3% | 0% | 0% | 0% | 0% |
| Swoole 6.2 (PHP) | 2% | 0% | 1% | 4% | 8% | 0% | 2% | 3% | 2% |
| PostgREST 16.6 | 1% | 0% | 1% | 3% | 24% | 1% | 1% | 2% | 1% |
| Hasura 2.50 (GraphQL) | 1% | 0% | 0% | 3% | 32% | 0% | 0% | 1% | 0% |
| PostGraphile 5.2 (GraphQL) | 2% | 0% | 0% | 4% | 34% | 1% | 1% | 3% | 1% |

Planning time is not included, and a service that sends statements without preparing them makes PostgreSQL plan each one. The numbers are comparable between services in the same column, less so between columns.


---

**Previous:** [← Tables](/blog/benchmarks-2026-11/tables) · **Next:** [Every Service, One Scorecard →](/blog/benchmarks-2026-11/services)
