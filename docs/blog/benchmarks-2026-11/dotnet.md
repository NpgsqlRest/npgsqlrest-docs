---
layout: doc
outline: [2, 3]
pageClass: bench-page
date: "2026-11-28"
title: ".NET 10 and .NET 11: EF Core, Dapper, Plain Npgsql — Benchmark, November 2026"
titleTemplate: NpgsqlRest
description: ".NET 10 against .NET 11 on the same code, and EF Core against Dapper against plain Npgsql, in the November 2026 PostgreSQL REST API benchmark. Interactive charts for every test."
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

# .NET 10 and .NET 11: EF Core, Dapper, Plain Npgsql

<p class="blog-meta">
<span class="tag">Benchmark</span> · <span class="tag">November 2026</span> · <span class="tag">.NET</span>
</p>

::: warning Before you trust these numbers
- **The author of NpgsqlRest runs this benchmark**, and NpgsqlRest is one of the services in it.
- **The analysis was written with AI assistance** from the raw data, then reviewed and edited.
- **Every test ran once, on one machine.** Treat differences of a few percent as a tie.
- **Everything is public so you can check it:** [the code of every service](/blog/benchmarks-2026-11/services#the-code-that-ran), [the data, and everything that went wrong](/blog/benchmarks-2026-11/data), and how to [run it yourself](/blog/benchmarks-2026-11/data#run-it-yourself). Corrections and pull requests are welcome.
:::

This page is about six services, all ASP.NET Core Minimal APIs written by hand. It answers two questions:

1. **Is .NET 11 faster than .NET 10?** The same code runs on both.
2. **Which way of talking to PostgreSQL should you use:** EF Core, Dapper, or the plain Npgsql driver?

::: tip The answers, in short
- **.NET 11 against .NET 10:** it depends on the request. Requests that return rows need about **23% less CPU** on .NET 11. Very small requests are about **9% slower**. Memory is the same.
- **Dapper against plain Npgsql:** practically the same speed (−2%), for about half the code.
- **EF Core against plain Npgsql:** about **37% fewer requests per second** and 34% more memory.
:::

## What is compared

| | Runs on .NET 10 | Runs on .NET 11 | How it reads from PostgreSQL | Lines of C# |
|:---|:---|:---|:---|---:|
| **Plain Npgsql** | [code](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/net10-minapi-npgsql-jit/Program.cs) | [code](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/net11-minapi-npgsql-jit/Program.cs) | A command with parameters and a data reader, every column read by hand | 281 |
| **Dapper** | [code](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/net10-minapi-dapper-jit/Program.cs) | [code](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/net11-minapi-dapper-jit/Program.cs) | `QueryAsync<T>`: Dapper maps the rows to objects | 155 |
| **EF Core** | [code](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/net10-minapi-ef-jit/Program.cs) | [code](https://github.com/NpgsqlRest/pg_function_load_tests/blob/202611241439/src/net11-minapi-ef-jit/Program.cs) | `SqlQuery<T>` over a `DbContext` | 116 |

In each row, the .NET 10 and the .NET 11 service are **the same source file**. For plain Npgsql and Dapper they also use the same library versions (Npgsql 11.0.0, Dapper 2.1.100), so the runtime is the only difference. The EF Core services use the EF Core of their own platform (10.0.4 and 11.0.0). All six are ordinary JIT builds with 4 CPU cores each.

## Question 1: is .NET 11 faster than .NET 10? {#net-11-against-net-10}

**Pick a test and compare.** For each of the three styles, the grey bar is .NET 10 and the purple bar is .NET 11. The label on the right says, in plain words, how .NET 11 did.

<BenchCompare :tests='[{"s":"Data types","u":1,"p":1,"v":[[[609,2.2,46,762],[650,2.2,51,1110]],[[591,2.3,52,721],[570,2.3,49,1011]],[[424,3.6,68,515],[411,3.6,71,706]]]},{"s":"Data types","u":1,"p":10,"v":[[[375,2.9,72,625],[378,2.9,73,946]],[[418,2.7,75,628],[408,2.8,73,962]],[[307,4.0,102,479],[312,4.0,91,674]]]},{"s":"Data types","u":1,"p":100,"v":[[[94,6.4,77,175],[96,6.4,79,256]],[[94,6.5,76,184],[95,6.5,73,246]],[[97,6.5,102,171],[97,6.4,96,222]]]},{"s":"Data types","u":1,"p":500,"v":[[[24,20.2,84,43],[24,20.3,88,59]],[[24,20.6,88,47],[24,20.1,84,61]],[[26,16.9,105,45],[25,18.4,97,57]]]},{"s":"Data types","u":50,"p":1,"v":[[[19400,5.4,77,5672],[19176,5.2,81,8555]],[[19296,5.3,87,5721],[19138,5.2,81,7507]],[[12055,6.4,142,3241],[12805,7.2,133,3433]]]},{"s":"Data types","u":50,"p":10,"v":[[[14211,7.3,89,4379],[13850,7.2,93,5705]],[[14132,7.4,95,4293],[13994,7.4,100,5037]],[[9575,7.8,154,2524],[9845,12.3,138,2674]]]},{"s":"Data types","u":50,"p":100,"v":[[[2054,34.8,95,748],[2034,34.7,102,968]],[[2024,35.2,105,724],[2008,32.6,103,1202]],[[2040,33.4,132,674],[2037,33.1,125,781]]]},{"s":"Data types","u":50,"p":500,"v":[[[453,105.9,122,179],[454,103.6,112,232]],[[451,102.7,120,173],[446,104.3,129,247]],[[460,98.0,125,159],[459,97.9,119,197]]]},{"s":"Data types","u":100,"p":1,"v":[[[19366,13.3,100,5970],[19301,13.3,101,7799]],[[19370,13.2,110,5484],[19320,13.2,108,8102]],[[12753,11.9,143,3388],[13266,13.1,134,3440]]]},{"s":"Data types","u":100,"p":10,"v":[[[15417,16.7,107,4665],[15292,16.8,110,5506]],[[15374,16.6,115,4548],[15286,16.5,107,5273]],[[10111,15.6,150,2677],[10375,16.6,141,2737]]]},{"s":"Data types","u":100,"p":100,"v":[[[2138,108.3,98,787],[2142,107.8,102,1013]],[[2172,107.1,105,765],[2134,102.4,109,1125]],[[2147,100.2,138,702],[2145,101.3,129,801]]]},{"s":"Data types","u":100,"p":500,"v":[[[472,310.1,112,177],[470,307.4,122,227]],[[471,317.1,137,179],[462,287.8,143,274]],[[476,288.4,129,166],[474,288.7,127,205]]]},{"s":"Data types","u":200,"p":1,"v":[[[19580,19.0,116,5893],[19532,19.2,118,7707]],[[19589,19.0,120,5918],[19566,19.1,121,7325]],[[12553,24.1,159,3326],[13129,24.4,140,3446]]]},{"s":"Data types","u":200,"p":10,"v":[[[16021,31.1,117,4817],[15828,31.6,124,5708]],[[16041,30.5,122,4713],[15995,31.0,123,5399]],[[9917,31.8,165,2617],[10321,32.4,150,2704]]]},{"s":"Data types","u":200,"p":100,"v":[[[2173,308.1,108,804],[2175,298.0,116,1078]],[[2173,304.3,114,789],[2174,295.6,111,1038]],[[2181,295.6,148,706],[2185,292.2,135,821]]]},{"s":"Data types","u":200,"p":500,"v":[[[476,843.4,128,188],[478,844.1,138,231]],[[475,867.4,147,187],[474,843.4,143,247]],[[475,787.9,159,177],[476,827.9,153,211]]]},{"s":"Minimal request","u":100,"p":null,"v":[[[56471,4.4,90,15774],[49416,7.6,91,15438]],[[54262,4.5,108,15396],[50728,4.8,114,14484]],[[15376,10.5,143,4017],[15730,11.6,153,4165]]]},{"s":"Minimal request","u":200,"p":null,"v":[[[55478,11.2,100,14658],[51353,9.2,102,15477]],[[55823,8.8,112,14983],[49848,11.8,122,15054]],[[15701,20.9,165,4059],[15962,33.6,170,4156]]]},{"s":"Minimal request","u":500,"p":null,"v":[[[53188,22.1,129,15008],[48841,22.0,125,14554]],[[50779,23.6,131,14360],[46909,21.8,135,13567]],[[15672,46.8,189,4247],[15132,47.8,181,3925]]]},{"s":"POST body","u":50,"p":10,"v":[[[35111,4.0,105,9987],[33516,4.2,111,10937]],[[33933,4.7,118,9354],[31563,4.7,116,11009]],[[13442,5.6,153,3572],[13657,10.3,160,3670]]]},{"s":"POST body","u":50,"p":100,"v":[[[6025,19.3,103,2479],[5992,19.5,102,3513]],[[6011,19.3,101,2404],[5981,19.6,116,3282]],[[5904,19.0,151,1913],[5889,19.0,145,2108]]]},{"s":"POST body","u":100,"p":10,"v":[[[34671,9.3,101,9626],[33722,9.7,111,11291]],[[34621,10.5,118,9585],[33018,10.0,131,10869]],[[13674,10.8,175,3591],[14261,11.9,169,3688]]]},{"s":"POST body","u":100,"p":100,"v":[[[5927,57.0,104,2467],[5926,57.5,105,3418]],[[6029,57.3,104,2358],[5922,57.6,107,3260]],[[5873,54.9,150,1857],[5856,52.9,145,2067]]]},{"s":"POST body","u":200,"p":10,"v":[[[33314,17.3,116,9253],[32544,17.8,118,10469]],[[33452,16.9,123,9524],[32016,18.5,147,10402]],[[13796,23.3,170,3585],[14272,29.7,178,3635]]]},{"s":"POST body","u":200,"p":100,"v":[[[5767,155.5,99,2375],[5829,150.2,117,3265]],[[5783,154.1,103,2352],[5786,151.3,120,3138]],[[5768,153.0,144,1876],[5755,147.7,144,2083]]]},{"s":"Nested JSON","u":50,"p":1,"v":[[[16206,7.2,103,5146],[15926,7.4,117,6810]],[[16053,7.1,102,5184],[15947,7.4,113,6313]],[[10842,7.8,149,2837],[10873,8.5,160,2971]]]},{"s":"Nested JSON","u":50,"p":2,"v":[[[12087,9.5,101,4309],[12044,9.5,110,5501]],[[12250,9.4,101,4078],[12067,9.5,112,5357]],[[9788,11.0,162,2592],[9640,10.2,150,2873]]]},{"s":"Nested JSON","u":50,"p":3,"v":[[[9307,12.0,103,3457],[9302,11.9,113,4772]],[[9281,12.0,103,3370],[9258,12.0,111,4771]],[[8537,11.3,153,2464],[8410,11.0,142,2671]]]},{"s":"Nested JSON","u":100,"p":1,"v":[[[15673,21.0,100,4979],[15570,20.9,120,6280]],[[15699,21.2,111,4918],[15715,20.7,112,6265]],[[10985,24.0,172,2823],[11140,22.7,166,2999]]]},{"s":"Nested JSON","u":100,"p":2,"v":[[[11493,32.0,104,3869],[11588,30.9,115,5547]],[[11662,31.3,114,3945],[11579,31.7,119,5162]],[[10345,21.3,172,2708],[10438,22.7,167,2837]]]},{"s":"Nested JSON","u":100,"p":3,"v":[[[8890,39.8,106,3335],[8917,39.6,111,4505]],[[8900,39.5,111,3218],[8883,39.7,115,4390]],[[8852,32.8,159,2448],[8817,31.6,160,2735]]]},{"s":"Large payload","u":25,"p":100,"v":[[[6163,9.1,113,2285],[5762,9.6,135,2484]],[[6565,9.1,130,2131],[5747,9.6,125,2426]],[[4309,12.2,164,1432],[4009,13.4,157,1512]]]},{"s":"Large payload","u":25,"p":500,"v":[[[1981,18.7,238,720],[2065,17.8,243,881]],[[1992,18.7,223,722],[2017,18.8,202,825]],[[1809,20.4,239,607],[1996,18.3,266,758]]]},{"s":"Large payload","u":50,"p":100,"v":[[[8045,12.8,146,2509],[7892,14.2,179,2667]],[[7534,12.9,156,2429],[7828,14.6,174,2608]],[[5348,16.5,207,1635],[5397,19.2,203,1713]]]},{"s":"Large payload","u":50,"p":500,"v":[[[2325,36.5,317,802],[2377,36.3,341,845]],[[2279,37.8,289,741],[2385,36.2,319,856]],[[1831,44.7,312,638],[2284,38.5,348,725]]]},{"s":"Many parameters","u":50,"p":null,"v":[[[43925,2.6,254,11887],[39344,4.5,281,11892]],[[38647,7.0,275,10270],[37020,3.3,280,10522]],[[12934,12.5,290,3381],[13653,7.0,294,3639]]]},{"s":"Many parameters","u":100,"p":null,"v":[[[46445,6.1,226,12349],[43314,5.2,127,12305]],[[41816,5.0,164,11258],[39239,5.3,202,10711]],[[13431,11.7,227,3557],[13914,13.3,229,3659]]]},{"s":"Many parameters","u":200,"p":null,"v":[[[48111,9.5,125,13323],[43100,10.1,133,12148]],[[43027,9.9,112,11550],[38777,10.4,202,10783]],[[13516,27.2,244,3526],[13804,35.0,230,3615]]]},{"s":"Table lookup","u":50,"p":null,"v":[[[47370,4.3,135,12686],[44322,3.5,152,13597]],[[45103,5.1,146,11993],[43260,3.4,166,13066]],[[14102,5.9,216,3685],[14039,11.1,210,3853]]]},{"s":"Table lookup","u":200,"p":null,"v":[[[52946,9.8,113,14704],[46823,12.0,135,13508]],[[49866,10.8,165,13323],[44198,13.1,201,13235]],[[14801,21.0,235,3769],[15028,21.8,221,3925]]]},{"s":"Table list page","u":50,"p":null,"v":[[[36363,4.2,137,9903],[32947,4.9,164,10424]],[[34617,3.8,154,9762],[30672,5.5,175,9522]],[[12898,5.9,217,3362],[12987,7.0,204,3503]]]},{"s":"Table list page","u":200,"p":null,"v":[[[37599,16.8,120,10411],[35014,15.9,128,10455]],[[34485,17.7,187,9494],[33111,15.9,185,9652]],[[13019,23.6,244,3407],[13428,23.6,220,3427]]]},{"s":"Table insert","u":50,"p":null,"v":[[[27501,3.1,135,9033],[27970,3.3,153,10570]],[[28329,3.0,150,8874],[29424,3.0,143,10318]],[[12848,11.8,231,3399],[13382,6.5,217,3672]]]},{"s":"Table insert","u":200,"p":null,"v":[[[38220,11.7,118,11119],[36384,11.5,132,11836]],[[38281,11.3,163,11234],[36639,12.1,160,11345]],[[14159,23.1,247,3699],[14421,22.9,231,3805]]]}]' :groups='["Plain Npgsql", "Dapper", "EF Core"]' :series='[".NET 10", ".NET 11"]' :params='{"Data types":["Rows in the response","rows"],"POST body":["Rows in the response","rows"],"Nested JSON":["Levels of nesting","levels"],"Large payload":["Size of the response","KB"]}' :names='[[".NET 10 · plain Npgsql",".NET 11 · plain Npgsql"],[".NET 10 · Dapper",".NET 11 · Dapper"],[".NET 10 · EF Core",".NET 11 · EF Core"]]' kind="Data types" :users="100" id="c" :size="10" />

Things worth trying in the chart above:

- **Data types, 100 users, then "Requests per CPU core".** Throughput is the same, but .NET 11 gets about a third more requests out of each core. In these tests the tool sending the requests was the limit, so throughput could not rise; .NET 11 simply used less processor for the same work.
- **Minimal request, or Many parameters, with "Requests per second".** Here nothing held the services back, and .NET 11 is slower with plain Npgsql and Dapper.
- **"Memory" in any test.** The two runtimes are within a few percent.

### The averages

The change from .NET 10 to .NET 11 over all 44 tests. A plus is good for the first two columns; a minus is good for the last two.

|  | Requests/s | Requests/s per CPU core | Peak memory | p99 latency |
|:---|---:|---:|---:|---:|
| Plain Npgsql | −2.5% | +21% | +6% | +2% |
| Dapper | −2.7% | +21% | +5% | −1% |
| EF Core | +1.8% | +10% | −3% | +5% |

**What this means:**

- **If your endpoints return rows, .NET 11 saves CPU.** In the data types, POST body and nested JSON tests, plain Npgsql needed 23% less CPU per request and Dapper 23% less.
- **If your endpoints are tiny, .NET 11 is a little slower.** In the minimal, many parameters and table read tests, it handled 9% fewer requests with plain Npgsql and 8% fewer with Dapper. Every test ran once, so a few percent could be chance, but the same result in four different kinds of test and in both styles is unlikely to be.
- **EF Core gained a little everywhere** (+1.8% requests per second, +10% per core). It also has a newer EF Core version, so that is not the runtime alone.

::: details The same numbers for each kind of test

**Requests per second, .NET 11 against .NET 10**

| Kind of test | Plain Npgsql | Dapper | EF Core |
|:---|---:|---:|---:|
| [Data types](/blog/benchmarks-2026-11/data-types) | +0.1% | −0.9% | +1.4% |
| [Minimal request](/blog/benchmarks-2026-11/minimal) | −9.4% | −8.3% | +0.1% |
| [POST body](/blog/benchmarks-2026-11/post-body) | −1.5% | −3.1% | +1.4% |
| [Nested JSON](/blog/benchmarks-2026-11/nested-json) | −0.3% | −0.5% | −0.1% |
| [Large payload](/blog/benchmarks-2026-11/large-payload) | −0.6% | −0.9% | +6.6% |
| [Many parameters](/blog/benchmarks-2026-11/many-parameters) | −9.2% | −6.8% | +3.8% |
| [Table lookup](/blog/benchmarks-2026-11/tables) | −9.0% | −7.8% | +0.5% |
| [Table list page](/blog/benchmarks-2026-11/tables) | −8.1% | −7.8% | +1.9% |
| [Table insert](/blog/benchmarks-2026-11/tables) | −1.6% | −0.3% | +3.0% |
| **All 44 tests** | **−2.5%** | **−2.7%** | **+1.8%** |

**Requests per second per CPU core, .NET 11 against .NET 10**

| Kind of test | Plain Npgsql | Dapper | EF Core |
|:---|---:|---:|---:|
| [Data types](/blog/benchmarks-2026-11/data-types) | +33% | +36% | +16% |
| [Minimal request](/blog/benchmarks-2026-11/minimal) | +0% | −4% | −1% |
| [POST body](/blog/benchmarks-2026-11/post-body) | +26% | +24% | +6% |
| [Nested JSON](/blog/benchmarks-2026-11/nested-json) | +34% | +31% | +8% |
| [Large payload](/blog/benchmarks-2026-11/large-payload) | +10% | +13% | +12% |
| [Many parameters](/blog/benchmarks-2026-11/many-parameters) | −3% | −3% | +4% |
| [Table lookup](/blog/benchmarks-2026-11/tables) | −1% | +4% | +4% |
| [Table list page](/blog/benchmarks-2026-11/tables) | +3% | −0% | +2% |
| [Table insert](/blog/benchmarks-2026-11/tables) | +12% | +8% | +5% |
| **All 44 tests** | **+21%** | **+21%** | **+10%** |

:::

## Question 2: EF Core, Dapper or plain Npgsql? {#ef-core-dapper-or-plain-npgsql}

**Pick a test.** All six services in one chart, fastest first. Choose the kind of test, the number of users, and what to look at.

<BenchExplorer :tests='[{"s":"Data types","u":1,"p":1,"rows":[[".NET 11 · plain Npgsql",".NET","",650,2.2,51,1110],[".NET 10 · plain Npgsql",".NET","",609,2.2,46,762],[".NET 10 · Dapper",".NET","",591,2.3,52,721],[".NET 11 · Dapper",".NET","",570,2.3,49,1011],[".NET 10 · EF Core",".NET","",424,3.6,68,515],[".NET 11 · EF Core",".NET","",411,3.6,71,706]]},{"s":"Data types","u":1,"p":10,"rows":[[".NET 10 · Dapper",".NET","",418,2.7,75,628],[".NET 11 · Dapper",".NET","",408,2.8,73,962],[".NET 11 · plain Npgsql",".NET","",378,2.9,73,946],[".NET 10 · plain Npgsql",".NET","",375,2.9,72,625],[".NET 11 · EF Core",".NET","",312,4.0,91,674],[".NET 10 · EF Core",".NET","",307,4.0,102,479]]},{"s":"Data types","u":1,"p":100,"rows":[[".NET 10 · EF Core",".NET","",97,6.5,102,171],[".NET 11 · EF Core",".NET","",97,6.4,96,222],[".NET 11 · plain Npgsql",".NET","",96,6.4,79,256],[".NET 11 · Dapper",".NET","",95,6.5,73,246],[".NET 10 · plain Npgsql",".NET","",94,6.4,77,175],[".NET 10 · Dapper",".NET","",94,6.5,76,184]]},{"s":"Data types","u":1,"p":500,"rows":[[".NET 10 · EF Core",".NET","",26,16.9,105,45],[".NET 11 · EF Core",".NET","",25,18.4,97,57],[".NET 10 · plain Npgsql",".NET","",24,20.2,84,43],[".NET 11 · plain Npgsql",".NET","",24,20.3,88,59],[".NET 10 · Dapper",".NET","",24,20.6,88,47],[".NET 11 · Dapper",".NET","",24,20.1,84,61]]},{"s":"Data types","u":50,"p":1,"rows":[[".NET 10 · plain Npgsql",".NET","",19400,5.4,77,5672],[".NET 10 · Dapper",".NET","p",19296,5.3,87,5721],[".NET 11 · plain Npgsql",".NET","p",19176,5.2,81,8555],[".NET 11 · Dapper",".NET","p",19138,5.2,81,7507],[".NET 11 · EF Core",".NET","",12805,7.2,133,3433],[".NET 10 · EF Core",".NET","",12055,6.4,142,3241]]},{"s":"Data types","u":50,"p":10,"rows":[[".NET 10 · plain Npgsql",".NET","",14211,7.3,89,4379],[".NET 10 · Dapper",".NET","",14132,7.4,95,4293],[".NET 11 · Dapper",".NET","",13994,7.4,100,5037],[".NET 11 · plain Npgsql",".NET","",13850,7.2,93,5705],[".NET 11 · EF Core",".NET","",9845,12.3,138,2674],[".NET 10 · EF Core",".NET","",9575,7.8,154,2524]]},{"s":"Data types","u":50,"p":100,"rows":[[".NET 10 · plain Npgsql",".NET","k",2054,34.8,95,748],[".NET 10 · EF Core",".NET","k",2040,33.4,132,674],[".NET 11 · EF Core",".NET","k",2037,33.1,125,781],[".NET 11 · plain Npgsql",".NET","k",2034,34.7,102,968],[".NET 10 · Dapper",".NET","k",2024,35.2,105,724],[".NET 11 · Dapper",".NET","k",2008,32.6,103,1202]]},{"s":"Data types","u":50,"p":500,"rows":[[".NET 10 · EF Core",".NET","k",460,98.0,125,159],[".NET 11 · EF Core",".NET","k",459,97.9,119,197],[".NET 11 · plain Npgsql",".NET","k",454,103.6,112,232],[".NET 10 · plain Npgsql",".NET","k",453,105.9,122,179],[".NET 10 · Dapper",".NET","k",451,102.7,120,173],[".NET 11 · Dapper",".NET","k",446,104.3,129,247]]},{"s":"Data types","u":100,"p":1,"rows":[[".NET 10 · Dapper",".NET","",19370,13.2,110,5484],[".NET 10 · plain Npgsql",".NET","p",19366,13.3,100,5970],[".NET 11 · Dapper",".NET","p",19320,13.2,108,8102],[".NET 11 · plain Npgsql",".NET","p",19301,13.3,101,7799],[".NET 11 · EF Core",".NET","",13266,13.1,134,3440],[".NET 10 · EF Core",".NET","",12753,11.9,143,3388]]},{"s":"Data types","u":100,"p":10,"rows":[[".NET 10 · plain Npgsql",".NET","k",15417,16.7,107,4665],[".NET 10 · Dapper",".NET","k",15374,16.6,115,4548],[".NET 11 · plain Npgsql",".NET","k",15292,16.8,110,5506],[".NET 11 · Dapper",".NET","p",15286,16.5,107,5273],[".NET 11 · EF Core",".NET","",10375,16.6,141,2737],[".NET 10 · EF Core",".NET","",10111,15.6,150,2677]]},{"s":"Data types","u":100,"p":100,"rows":[[".NET 10 · Dapper",".NET","k",2172,107.1,105,765],[".NET 10 · EF Core",".NET","k",2147,100.2,138,702],[".NET 11 · EF Core",".NET","k",2145,101.3,129,801],[".NET 11 · plain Npgsql",".NET","k",2142,107.8,102,1013],[".NET 10 · plain Npgsql",".NET","k",2138,108.3,98,787],[".NET 11 · Dapper",".NET","k",2134,102.4,109,1125]]},{"s":"Data types","u":100,"p":500,"rows":[[".NET 10 · EF Core",".NET","k",476,288.4,129,166],[".NET 11 · EF Core",".NET","k",474,288.7,127,205],[".NET 10 · plain Npgsql",".NET","k",472,310.1,112,177],[".NET 10 · Dapper",".NET","k",471,317.1,137,179],[".NET 11 · plain Npgsql",".NET","k",470,307.4,122,227],[".NET 11 · Dapper",".NET","k",462,287.8,143,274]]},{"s":"Data types","u":200,"p":1,"rows":[[".NET 10 · Dapper",".NET","p",19589,19.0,120,5918],[".NET 10 · plain Npgsql",".NET","p",19580,19.0,116,5893],[".NET 11 · Dapper",".NET","p",19566,19.1,121,7325],[".NET 11 · plain Npgsql",".NET","p",19532,19.2,118,7707],[".NET 11 · EF Core",".NET","",13129,24.4,140,3446],[".NET 10 · EF Core",".NET","",12553,24.1,159,3326]]},{"s":"Data types","u":200,"p":10,"rows":[[".NET 10 · Dapper",".NET","",16041,30.5,122,4713],[".NET 10 · plain Npgsql",".NET","k",16021,31.1,117,4817],[".NET 11 · Dapper",".NET","k",15995,31.0,123,5399],[".NET 11 · plain Npgsql",".NET","k",15828,31.6,124,5708],[".NET 11 · EF Core",".NET","",10321,32.4,150,2704],[".NET 10 · EF Core",".NET","",9917,31.8,165,2617]]},{"s":"Data types","u":200,"p":100,"rows":[[".NET 11 · EF Core",".NET","k",2185,292.2,135,821],[".NET 10 · EF Core",".NET","k",2181,295.6,148,706],[".NET 11 · plain Npgsql",".NET","k",2175,298.0,116,1078],[".NET 11 · Dapper",".NET","k",2174,295.6,111,1038],[".NET 10 · Dapper",".NET","k",2173,304.3,114,789],[".NET 10 · plain Npgsql",".NET","k",2173,308.1,108,804]]},{"s":"Data types","u":200,"p":500,"rows":[[".NET 11 · plain Npgsql",".NET","k",478,844.1,138,231],[".NET 11 · EF Core",".NET","k",476,827.9,153,211],[".NET 10 · plain Npgsql",".NET","k",476,843.4,128,188],[".NET 10 · Dapper",".NET","k",475,867.4,147,187],[".NET 10 · EF Core",".NET","k",475,787.9,159,177],[".NET 11 · Dapper",".NET","k",474,843.4,143,247]]},{"s":"Minimal request","u":100,"p":null,"rows":[[".NET 10 · plain Npgsql",".NET","",56471,4.4,90,15774],[".NET 10 · Dapper",".NET","",54262,4.5,108,15396],[".NET 11 · Dapper",".NET","",50728,4.8,114,14484],[".NET 11 · plain Npgsql",".NET","",49416,7.6,91,15438],[".NET 11 · EF Core",".NET","",15730,11.6,153,4165],[".NET 10 · EF Core",".NET","",15376,10.5,143,4017]]},{"s":"Minimal request","u":200,"p":null,"rows":[[".NET 10 · Dapper",".NET","",55823,8.8,112,14983],[".NET 10 · plain Npgsql",".NET","",55478,11.2,100,14658],[".NET 11 · plain Npgsql",".NET","",51353,9.2,102,15477],[".NET 11 · Dapper",".NET","",49848,11.8,122,15054],[".NET 11 · EF Core",".NET","",15962,33.6,170,4156],[".NET 10 · EF Core",".NET","",15701,20.9,165,4059]]},{"s":"Minimal request","u":500,"p":null,"rows":[[".NET 10 · plain Npgsql",".NET","",53188,22.1,129,15008],[".NET 10 · Dapper",".NET","",50779,23.6,131,14360],[".NET 11 · plain Npgsql",".NET","",48841,22.0,125,14554],[".NET 11 · Dapper",".NET","",46909,21.8,135,13567],[".NET 10 · EF Core",".NET","",15672,46.8,189,4247],[".NET 11 · EF Core",".NET","",15132,47.8,181,3925]]},{"s":"POST body","u":50,"p":10,"rows":[[".NET 10 · plain Npgsql",".NET","",35111,4.0,105,9987],[".NET 10 · Dapper",".NET","",33933,4.7,118,9354],[".NET 11 · plain Npgsql",".NET","k",33516,4.2,111,10937],[".NET 11 · Dapper",".NET","",31563,4.7,116,11009],[".NET 11 · EF Core",".NET","",13657,10.3,160,3670],[".NET 10 · EF Core",".NET","",13442,5.6,153,3572]]},{"s":"POST body","u":50,"p":100,"rows":[[".NET 10 · plain Npgsql",".NET","k",6025,19.3,103,2479],[".NET 10 · Dapper",".NET","k",6011,19.3,101,2404],[".NET 11 · plain Npgsql",".NET","k",5992,19.5,102,3513],[".NET 11 · Dapper",".NET","k",5981,19.6,116,3282],[".NET 10 · EF Core",".NET","k",5904,19.0,151,1913],[".NET 11 · EF Core",".NET","k",5889,19.0,145,2108]]},{"s":"POST body","u":100,"p":10,"rows":[[".NET 10 · plain Npgsql",".NET","",34671,9.3,101,9626],[".NET 10 · Dapper",".NET","",34621,10.5,118,9585],[".NET 11 · plain Npgsql",".NET","k",33722,9.7,111,11291],[".NET 11 · Dapper",".NET","k",33018,10.0,131,10869],[".NET 11 · EF Core",".NET","",14261,11.9,169,3688],[".NET 10 · EF Core",".NET","",13674,10.8,175,3591]]},{"s":"POST body","u":100,"p":100,"rows":[[".NET 10 · Dapper",".NET","k",6029,57.3,104,2358],[".NET 10 · plain Npgsql",".NET","k",5927,57.0,104,2467],[".NET 11 · plain Npgsql",".NET","k",5926,57.5,105,3418],[".NET 11 · Dapper",".NET","k",5922,57.6,107,3260],[".NET 10 · EF Core",".NET","k",5873,54.9,150,1857],[".NET 11 · EF Core",".NET","k",5856,52.9,145,2067]]},{"s":"POST body","u":200,"p":10,"rows":[[".NET 10 · Dapper",".NET","",33452,16.9,123,9524],[".NET 10 · plain Npgsql",".NET","",33314,17.3,116,9253],[".NET 11 · plain Npgsql",".NET","k",32544,17.8,118,10469],[".NET 11 · Dapper",".NET","k",32016,18.5,147,10402],[".NET 11 · EF Core",".NET","",14272,29.7,178,3635],[".NET 10 · EF Core",".NET","",13796,23.3,170,3585]]},{"s":"POST body","u":200,"p":100,"rows":[[".NET 11 · plain Npgsql",".NET","k",5829,150.2,117,3265],[".NET 11 · Dapper",".NET","k",5786,151.3,120,3138],[".NET 10 · Dapper",".NET","k",5783,154.1,103,2352],[".NET 10 · EF Core",".NET","k",5768,153.0,144,1876],[".NET 10 · plain Npgsql",".NET","k",5767,155.5,99,2375],[".NET 11 · EF Core",".NET","k",5755,147.7,144,2083]]},{"s":"Nested JSON","u":50,"p":1,"rows":[[".NET 10 · plain Npgsql",".NET","k",16206,7.2,103,5146],[".NET 10 · Dapper",".NET","k",16053,7.1,102,5184],[".NET 11 · Dapper",".NET","k",15947,7.4,113,6313],[".NET 11 · plain Npgsql",".NET","k",15926,7.4,117,6810],[".NET 11 · EF Core",".NET","",10873,8.5,160,2971],[".NET 10 · EF Core",".NET","",10842,7.8,149,2837]]},{"s":"Nested JSON","u":50,"p":2,"rows":[[".NET 10 · Dapper",".NET","k",12250,9.4,101,4078],[".NET 10 · plain Npgsql",".NET","k",12087,9.5,101,4309],[".NET 11 · Dapper",".NET","k",12067,9.5,112,5357],[".NET 11 · plain Npgsql",".NET","k",12044,9.5,110,5501],[".NET 10 · EF Core",".NET","",9788,11.0,162,2592],[".NET 11 · EF Core",".NET","",9640,10.2,150,2873]]},{"s":"Nested JSON","u":50,"p":3,"rows":[[".NET 10 · plain Npgsql",".NET","",9307,12.0,103,3457],[".NET 11 · plain Npgsql",".NET","",9302,11.9,113,4772],[".NET 10 · Dapper",".NET","",9281,12.0,103,3370],[".NET 11 · Dapper",".NET","",9258,12.0,111,4771],[".NET 10 · EF Core",".NET","",8537,11.3,153,2464],[".NET 11 · EF Core",".NET","",8410,11.0,142,2671]]},{"s":"Nested JSON","u":100,"p":1,"rows":[[".NET 11 · Dapper",".NET","k",15715,20.7,112,6265],[".NET 10 · Dapper",".NET","k",15699,21.2,111,4918],[".NET 10 · plain Npgsql",".NET","k",15673,21.0,100,4979],[".NET 11 · plain Npgsql",".NET","k",15570,20.9,120,6280],[".NET 11 · EF Core",".NET","",11140,22.7,166,2999],[".NET 10 · EF Core",".NET","",10985,24.0,172,2823]]},{"s":"Nested JSON","u":100,"p":2,"rows":[[".NET 10 · Dapper",".NET","k",11662,31.3,114,3945],[".NET 11 · plain Npgsql",".NET","k",11588,30.9,115,5547],[".NET 11 · Dapper",".NET","k",11579,31.7,119,5162],[".NET 10 · plain Npgsql",".NET","k",11493,32.0,104,3869],[".NET 11 · EF Core",".NET","",10438,22.7,167,2837],[".NET 10 · EF Core",".NET","",10345,21.3,172,2708]]},{"s":"Nested JSON","u":100,"p":3,"rows":[[".NET 11 · plain Npgsql",".NET","k",8917,39.6,111,4505],[".NET 10 · Dapper",".NET","k",8900,39.5,111,3218],[".NET 10 · plain Npgsql",".NET","k",8890,39.8,106,3335],[".NET 11 · Dapper",".NET","k",8883,39.7,115,4390],[".NET 10 · EF Core",".NET","",8852,32.8,159,2448],[".NET 11 · EF Core",".NET","k",8817,31.6,160,2735]]},{"s":"Large payload","u":25,"p":100,"rows":[[".NET 10 · Dapper",".NET","",6565,9.1,130,2131],[".NET 10 · plain Npgsql",".NET","",6163,9.1,113,2285],[".NET 11 · plain Npgsql",".NET","",5762,9.6,135,2484],[".NET 11 · Dapper",".NET","",5747,9.6,125,2426],[".NET 10 · EF Core",".NET","",4309,12.2,164,1432],[".NET 11 · EF Core",".NET","",4009,13.4,157,1512]]},{"s":"Large payload","u":25,"p":500,"rows":[[".NET 11 · plain Npgsql",".NET","",2065,17.8,243,881],[".NET 11 · Dapper",".NET","",2017,18.8,202,825],[".NET 11 · EF Core",".NET","",1996,18.3,266,758],[".NET 10 · Dapper",".NET","",1992,18.7,223,722],[".NET 10 · plain Npgsql",".NET","",1981,18.7,238,720],[".NET 10 · EF Core",".NET","",1809,20.4,239,607]]},{"s":"Large payload","u":50,"p":100,"rows":[[".NET 10 · plain Npgsql",".NET","",8045,12.8,146,2509],[".NET 11 · plain Npgsql",".NET","",7892,14.2,179,2667],[".NET 11 · Dapper",".NET","",7828,14.6,174,2608],[".NET 10 · Dapper",".NET","",7534,12.9,156,2429],[".NET 11 · EF Core",".NET","",5397,19.2,203,1713],[".NET 10 · EF Core",".NET","",5348,16.5,207,1635]]},{"s":"Large payload","u":50,"p":500,"rows":[[".NET 11 · Dapper",".NET","p",2385,36.2,319,856],[".NET 11 · plain Npgsql",".NET","p",2377,36.3,341,845],[".NET 10 · plain Npgsql",".NET","",2325,36.5,317,802],[".NET 11 · EF Core",".NET","",2284,38.5,348,725],[".NET 10 · Dapper",".NET","",2279,37.8,289,741],[".NET 10 · EF Core",".NET","",1831,44.7,312,638]]},{"s":"Many parameters","u":50,"p":null,"rows":[[".NET 10 · plain Npgsql",".NET","",43925,2.6,254,11887],[".NET 11 · plain Npgsql",".NET","",39344,4.5,281,11892],[".NET 10 · Dapper",".NET","",38647,7.0,275,10270],[".NET 11 · Dapper",".NET","",37020,3.3,280,10522],[".NET 11 · EF Core",".NET","",13653,7.0,294,3639],[".NET 10 · EF Core",".NET","",12934,12.5,290,3381]]},{"s":"Many parameters","u":100,"p":null,"rows":[[".NET 10 · plain Npgsql",".NET","",46445,6.1,226,12349],[".NET 11 · plain Npgsql",".NET","",43314,5.2,127,12305],[".NET 10 · Dapper",".NET","",41816,5.0,164,11258],[".NET 11 · Dapper",".NET","",39239,5.3,202,10711],[".NET 11 · EF Core",".NET","",13914,13.3,229,3659],[".NET 10 · EF Core",".NET","",13431,11.7,227,3557]]},{"s":"Many parameters","u":200,"p":null,"rows":[[".NET 10 · plain Npgsql",".NET","",48111,9.5,125,13323],[".NET 11 · plain Npgsql",".NET","",43100,10.1,133,12148],[".NET 10 · Dapper",".NET","",43027,9.9,112,11550],[".NET 11 · Dapper",".NET","",38777,10.4,202,10783],[".NET 11 · EF Core",".NET","",13804,35.0,230,3615],[".NET 10 · EF Core",".NET","",13516,27.2,244,3526]]},{"s":"Table lookup","u":50,"p":null,"rows":[[".NET 10 · plain Npgsql",".NET","",47370,4.3,135,12686],[".NET 10 · Dapper",".NET","",45103,5.1,146,11993],[".NET 11 · plain Npgsql",".NET","",44322,3.5,152,13597],[".NET 11 · Dapper",".NET","",43260,3.4,166,13066],[".NET 10 · EF Core",".NET","",14102,5.9,216,3685],[".NET 11 · EF Core",".NET","",14039,11.1,210,3853]]},{"s":"Table lookup","u":200,"p":null,"rows":[[".NET 10 · plain Npgsql",".NET","",52946,9.8,113,14704],[".NET 10 · Dapper",".NET","",49866,10.8,165,13323],[".NET 11 · plain Npgsql",".NET","",46823,12.0,135,13508],[".NET 11 · Dapper",".NET","",44198,13.1,201,13235],[".NET 11 · EF Core",".NET","",15028,21.8,221,3925],[".NET 10 · EF Core",".NET","",14801,21.0,235,3769]]},{"s":"Table list page","u":50,"p":null,"rows":[[".NET 10 · plain Npgsql",".NET","",36363,4.2,137,9903],[".NET 10 · Dapper",".NET","",34617,3.8,154,9762],[".NET 11 · plain Npgsql",".NET","",32947,4.9,164,10424],[".NET 11 · Dapper",".NET","",30672,5.5,175,9522],[".NET 11 · EF Core",".NET","",12987,7.0,204,3503],[".NET 10 · EF Core",".NET","",12898,5.9,217,3362]]},{"s":"Table list page","u":200,"p":null,"rows":[[".NET 10 · plain Npgsql",".NET","",37599,16.8,120,10411],[".NET 11 · plain Npgsql",".NET","",35014,15.9,128,10455],[".NET 10 · Dapper",".NET","",34485,17.7,187,9494],[".NET 11 · Dapper",".NET","",33111,15.9,185,9652],[".NET 11 · EF Core",".NET","",13428,23.6,220,3427],[".NET 10 · EF Core",".NET","",13019,23.6,244,3407]]},{"s":"Table insert","u":50,"p":null,"rows":[[".NET 11 · Dapper",".NET","",29424,3.0,143,10318],[".NET 10 · Dapper",".NET","",28329,3.0,150,8874],[".NET 11 · plain Npgsql",".NET","",27970,3.3,153,10570],[".NET 10 · plain Npgsql",".NET","",27501,3.1,135,9033],[".NET 11 · EF Core",".NET","",13382,6.5,217,3672],[".NET 10 · EF Core",".NET","",12848,11.8,231,3399]]},{"s":"Table insert","u":200,"p":null,"rows":[[".NET 10 · Dapper",".NET","",38281,11.3,163,11234],[".NET 10 · plain Npgsql",".NET","",38220,11.7,118,11119],[".NET 11 · Dapper",".NET","",36639,12.1,160,11345],[".NET 11 · plain Npgsql",".NET","",36384,11.5,132,11836],[".NET 11 · EF Core",".NET","",14421,22.9,231,3805],[".NET 10 · EF Core",".NET","",14159,23.1,247,3699]]}]' :params='{"Data types":["Rows in the response","rows"],"POST body":["Rows in the response","rows"],"Nested JSON":["Levels of nesting","levels"],"Large payload":["Size of the response","KB"]}' kind="Data types" :users="100" :plain="true" id="e" :size="10" />

### The averages

Dapper and EF Core against plain Npgsql, both on .NET 11, over all 44 tests. Plain Npgsql is the baseline: 0% would mean "the same".

|  | Requests/s | Requests/s per CPU core | Peak memory | p99 latency |
|:---|---:|---:|---:|---:|
| Dapper | −1.6% | −3% | +7% | −1% |
| EF Core | −36.7% | −51% | +34% | +33% |

**What this means:**

- **Dapper costs almost nothing.** It is −1.6% in requests per second against reading every column by hand, and the code is 155 lines instead of 281.
- **EF Core costs about a third of the throughput**: −37% in requests per second and +34% in memory. The gap is smallest when the response is large (the database does most of the work) and largest for small requests, where EF Core's own work per query is most of the request.
- **The shortest code is the slowest, the longest is the fastest**, and Dapper is the middle that gives up almost no speed.

::: details Dapper and EF Core against plain Npgsql, for each kind of test

| Kind of test | Dapper | EF Core |
|:---|---:|---:|
| [Data types](/blog/benchmarks-2026-11/data-types) | −1% | −16% |
| [Minimal request](/blog/benchmarks-2026-11/minimal) | −1% | −69% |
| [POST body](/blog/benchmarks-2026-11/post-body) | −2% | −35% |
| [Nested JSON](/blog/benchmarks-2026-11/nested-json) | +0% | −18% |
| [Large payload](/blog/benchmarks-2026-11/large-payload) | −1% | −18% |
| [Many parameters](/blog/benchmarks-2026-11/many-parameters) | −8% | −67% |
| [Table lookup](/blog/benchmarks-2026-11/tables) | −4% | −68% |
| [Table list page](/blog/benchmarks-2026-11/tables) | −6% | −61% |
| [Table insert](/blog/benchmarks-2026-11/tables) | +3% | −56% |
| **All 44 tests** | **−2%** | **−37%** |

:::

## What the six cost to run

"Position" is the place on the [leaderboard](/blog/benchmarks-2026-11/overall#the-leaderboard) of all 31 services, and the speed score is explained there.

| Service | Position | Speed score | Most memory used MB | Memory when idle MB | First answer after ms | Image MB | Requests/s per CPU core |
|:---|---:|---:|---:|---:|---:|---:|---:|
| .NET 10 · plain Npgsql | 8 of 31 | 77% | 317 | 32.4 | 547 | 94 | 2,960 |
| .NET 11 · plain Npgsql | 13 of 31 | 75% | 341 | 33.1 | 508 | 108 | 3,569 |
| .NET 10 · Dapper | 11 of 31 | 76% | 289 | 33.5 | 603 | 94 | 2,876 |
| .NET 11 · Dapper | 16 of 31 | 74% | 319 | 33.9 | 506 | 108 | 3,474 |
| .NET 10 · EF Core | 25 of 31 | 49% | 312 | 45.5 | 998 | 96 | 1,604 |
| .NET 11 · EF Core | 24 of 31 | 50% | 348 | 46.5 | 1,019 | 110 | 1,758 |

## Not on this page

- **NpgsqlRest** also runs on .NET, but it generates its API instead of having it written by hand. How it compares with these six is on [its own page](/blog/benchmarks-2026-11/npgsqlrest#against-code-written-by-hand).
- **Every other platform** is on the [leaderboard](/blog/benchmarks-2026-11/overall) and in the [scorecards](/blog/benchmarks-2026-11/services#net).
- **Native AOT** builds of these services were not tested in this round.


---

**Previous:** [← Every Service, One Scorecard](/blog/benchmarks-2026-11/services) · **Next:** [NpgsqlRest →](/blog/benchmarks-2026-11/npgsqlrest)
