---
outline: [2, 3]
title: "Static Files Configuration"
titleTemplate: NpgsqlRest
description: "Serve static files from NpgsqlRest. Configure file paths, authorization, content parsing, and caching for HTML, CSS, JavaScript, and other assets."
head:
  - - meta
    - name: keywords
      content: npgsqlrest static files, serve static files postgresql, static file authorization, wwwroot configuration, api static assets
  - - meta
    - property: og:title
      content: "NpgsqlRest Static Files Configuration"
  - - meta
    - property: og:description
      content: "Serve static files with authorization and content parsing support from NpgsqlRest."
  - - meta
    - property: og:type
      content: article
---

# Static Files

Static file serving configuration with authorization and content parsing support.

## Overview

```json
{
  "StaticFiles": {
    "Enabled": false,
    "RootPath": "wwwroot",
    "AuthorizePaths": [],
    "UnauthorizedRedirectPath": "/",
    "UnauthorizedReturnToQueryParameter": "return_to",
    "FallbackFilePath": null,
    "PathHeaders": [],
    "ParseContentOptions": {
      "Enabled": false,
      "AvailableClaims": [],
      "AvailableEnvVars": [],
      "CacheParsedFile": true,
      "Headers": [
        "Cache-Control: no-store, no-cache, must-revalidate",
        "Pragma: no-cache",
        "Expires: 0"
      ],
      "FilePaths": ["*.html"],
      "AntiforgeryFieldName": "antiForgeryFieldName",
      "AntiforgeryToken": "antiForgeryToken"
    }
  }
}
```

## Settings Reference

| Setting | Type | Default | Description |
|---------|------|---------|-------------|
| `Enabled` | bool | `false` | Enable static file serving. |
| `RootPath` | string | `"wwwroot"` | Root directory for static files. |
| `AuthorizePaths` | array | `[]` | File patterns requiring authorization. |
| `UnauthorizedRedirectPath` | string | `"/"` | Redirect path for unauthorized requests. |
| `UnauthorizedReturnToQueryParameter` | string | `"return_to"` | Query parameter name for return URL after authentication. |
| `FallbackFilePath` | string | `null` | File answered for a GET or HEAD request that matches no file and no endpoint, for single-page apps. See [Single-Page Apps](#single-page-apps). Since 4.2.0. |
| `PathHeaders` | array | `[]` | Response headers by path, typically `Cache-Control`. See [Response Headers by Path](#response-headers-by-path). Since 4.2.0. |
| `ParseContentOptions` | object | *(see below)* | Content parsing configuration. |

## Authorization

Protect specific static files by requiring authentication:

```json
{
  "StaticFiles": {
    "Enabled": true,
    "AuthorizePaths": [
      "/admin/*",
      "/dashboard/*.html",
      "/reports/*"
    ],
    "UnauthorizedRedirectPath": "/login",
    "UnauthorizedReturnToQueryParameter": "return_to"
  }
}
```

### Path Patterns

File paths are relative to `RootPath` and pattern matching is case-insensitive:

| Pattern | Description |
|---------|-------------|
| `*.html` | All HTML files in any directory |
| `/admin/*` | All files in the admin directory |
| `/user/profile.html` | Specific file |
| `*.js` | All JavaScript files |

## Single-Page Apps

::: tip New in 4.2.0
:::

A single-page app with client-side routing has addresses that exist only in the browser (`/sites/42`). A reload or a shared link asks the server for that address, and there is no such file. `FallbackFilePath` names the file to answer with:

```json
{
  "StaticFiles": {
    "Enabled": true,
    "RootPath": "wwwroot",
    "FallbackFilePath": "index.html"
  }
}
```

| Request | Answer |
|---------|--------|
| `GET /`, `GET /assets/app-123.js`, `GET /api/...` | as before |
| `GET /sites/42` (an address of the app) | `200`, the fallback file |
| `GET /assets/missing.js` (a file that is not there) | `404` |
| `GET /api/no-such-endpoint` | `404` |

The fallback file is answered when all of these hold:

- The request is a `GET` or a `HEAD`.
- No file matches the path.
- Nothing else in the application takes the request: no endpoint matches the path, and no other part of the pipeline answers it. An endpoint that answers `404` itself keeps its answer.
- The last segment of the path has no file extension, so a missing script or image stays `404` and is not answered with HTML.
- The path is not under the prefix of the API (`NpgsqlRest.UrlPathPrefix`, `/api` by default): a call of an endpoint that does not exist stays `404`.

It is served as the file itself would be: `AuthorizePaths` and `ParseContentOptions` patterns are matched against the fallback file. A fallback file that requires authorization redirects an anonymous user to `UnauthorizedRedirectPath`, with the requested address in the return parameter.

Things to know:

- The app cannot have addresses of its own under the prefix of the API (`/api/...`): those are answered with `404`.
- An address of the app whose last segment contains a dot (`/users/john.smith`) is taken for a file and answered with `404`.
- If the file does not exist, a warning is logged at startup and such requests stay `404`.

## Response Headers by Path

::: tip New in 4.2.0
:::

`PathHeaders` sets response headers for static files by path. Its typical use is `Cache-Control`: the build of a frontend names its files with a hash of their content, so the browser can keep them for good, and the page that refers to them should be checked on every load.

```json
{
  "StaticFiles": {
    "Enabled": true,
    "RootPath": "wwwroot",
    "FallbackFilePath": "index.html",
    "PathHeaders": [
      { "Paths": ["/assets/**"], "Headers": ["Cache-Control: public, max-age=31536000, immutable"] },
      { "Paths": ["*.html"], "Headers": ["Cache-Control: no-cache"] }
    ]
  }
}
```

- Each rule has the path patterns it applies to (`Paths`, the same [patterns](#path-patterns) as `AuthorizePaths`) and the headers it sets (`Headers`, each written as `Name: value`).
- Patterns are matched against the path of the file that is served. For a request answered with the fallback file, that is the fallback file.
- Every rule that matches sets its headers, in the order of the rules. A later rule replaces a header that an earlier rule has set.
- Parsed files get the headers of `ParseContentOptions.Headers` after these, so those win for parsed files.
- A rule without `Paths`, or a header without a name or a value, is left out with a warning at startup.

## Range Requests and Content Length

Since 4.2.0, files that are served as they are (not parsed) have a `Content-Length` and answer requests for a part of the file (`Range: bytes=1000-1999` → `206 Partial Content`), which browsers use to seek in video and audio and to resume downloads. Parsed files are always answered whole.

## Content Parsing

Parse static files and replace tags with claim values from authenticated users.

```json
{
  "StaticFiles": {
    "ParseContentOptions": {
      "Enabled": false,
      "AvailableClaims": [],
      "AvailableEnvVars": [],
      "CacheParsedFile": true,
      "Headers": [
        "Cache-Control: no-store, no-cache, must-revalidate",
        "Pragma: no-cache",
        "Expires: 0"
      ],
      "FilePaths": ["*.html"],
      "AntiforgeryFieldName": "antiForgeryFieldName",
      "AntiforgeryToken": "antiForgeryToken"
    }
  }
}
```

### Parse Content Settings Reference

| Setting | Type | Default | Description |
|---------|------|---------|-------------|
| `Enabled` | bool | `false` | Enable content parsing for static files. |
| `AvailableClaims` | array \| object | `[]` | Claim types to parse. Array form (`["name"]`) replaces missing claims with `NULL`; object form (`{"name":"guest"}`) uses the given default when the claim is absent. |
| `AvailableEnvVars` | array \| object | `[]` | Environment variable names templated into static content (same `{NAME}` tags as claims). Array form (`["BUILD_LABEL"]`) yields the empty string when unset; object form (`{"DEMO_FLAG":"false"}`) uses the given default. Resolved once at startup. **Public — never list a secret.** |
| `CacheParsedFile` | bool | `true` | Cache parsed file templates in memory. Caching applies to templates before parsing, not final content. |
| `Headers` | array | *(see below)* | Response headers for parsed static files. Set to `null` or empty array to ignore. |
| `FilePaths` | array | `["*.html"]` | File patterns to parse. |
| `AntiforgeryFieldName` | string | `"antiForgeryFieldName"` | Variable name for the antiforgery form field name in templates. |
| `AntiforgeryToken` | string | `"antiForgeryToken"` | Variable name for the antiforgery token value in templates. |

### Tag Replacement

When `Enabled` is `true`, tags in the format `{claimType}` are replaced with values from the user's claims:

```html
<p>Welcome, {name}!</p>
<p>Your email: {email}</p>
<input type="hidden" name="{antiForgeryFieldName}" value="{antiForgeryToken}" />
```

For unauthenticated users or missing claims, values are replaced with `NULL`.

You can also give a claim an explicit default with the object form:

```json
"AvailableClaims": { "name": "guest", "email": "" }
```

### Environment Variable Injection

`AvailableEnvVars` templates **app-wide, request-independent** environment
variable values into static content using the same `{NAME}` tag syntax.
This is useful for Single-Page Apps deployed to Kubernetes: build the
bundle once, and inject per-environment values (build label, feature
flags, analytics IDs) from pod env vars at boot — no per-environment
rebuild.

```json
{
  "StaticFiles": {
    "ParseContentOptions": {
      "Enabled": true,
      "FilePaths": ["/index.html"],
      "AvailableClaims": ["user_id", "user_name"],
      "AvailableEnvVars": {
        "BUILD_LABEL": "local",
        "DEMO_FLAG": "false",
        "TRACKING_ID": ""
      }
    }
  }
}
```

Values are substituted as complete, JSON-escaped literals, so the
template uses the **bare** `{NAME}` token with no surrounding quotes:

```html
<script>
  window.__appConfig = {
    userId: {user_id},          // claim → 123 or null
    userName: {user_name},      // claim → "alice" or null
    buildLabel: {BUILD_LABEL},  // env   → "demo" (or "local" default)
    demoMode: {DEMO_FLAG} === "true",
    trackingId: {TRACKING_ID}
  };
</script>
```

Guarantees:

- **Two forms.** An array of names (`["BUILD_LABEL"]`) — a missing
  variable becomes the empty string `""`. Or an object of name→default
  pairs (`{"DEMO_FLAG":"false"}`) — the default is used when the variable
  is absent.
- **Resolved once at startup.** A value change requires a restart (a
  Kubernetes pod restart re-reads the values).
- **JSON-escaped.** An accidental quote or backslash in a value cannot
  break the JS string. (The relaxed encoder does not escape `<`/`>`, the
  same as the claim path — env values are operator-controlled, not
  untrusted input.)
- **Claims win on collision.** If a name is both a user claim and an env
  var, the per-request claim value takes precedence.
- **Strict forms** (3.21.0+). Templates can also use `{!NAME}` (same as
  `{NAME}` for listed names) and `{!NAME:fallback}`, where the inline
  fallback is raw literal text (quote it yourself if needed) used when
  the listed variable is unset and has no configured default — the same
  works for listed claims that are absent on the request. Unlisted names
  stay literal in every form, so the strict forms never widen the
  allowlist (and never consume CSS/JS brace content).

:::danger Public allowlist
Anything you list in `AvailableEnvVars` is templated into static content
served to **any** client. Templating a secret (database password, API
key, signing token) into `index.html` leaks it to every user via browser
DevTools. Treat the list as a public allowlist, never as a "make this
reachable to the app" shortcut. Secrets stay in server-side code paths
that read env directly. This is distinct from the server-side
[`Config:ParseEnvironmentVariables`](./config-section) mechanism, which
substitutes `{ENV}` tokens into `appsettings.json` values that never
leave the server.
:::

### Default Headers

The default headers disable caching for parsed content:

```
Cache-Control: no-store, no-cache, must-revalidate
Pragma: no-cache
Expires: 0
```

## Example Configuration

Serve static files with protected admin area and content parsing:

```json
{
  "StaticFiles": {
    "Enabled": true,
    "RootPath": "wwwroot",
    "AuthorizePaths": [
      "/admin/*",
      "/dashboard/*"
    ],
    "UnauthorizedRedirectPath": "/login.html",
    "UnauthorizedReturnToQueryParameter": "return_to",
    "ParseContentOptions": {
      "Enabled": true,
      "AvailableClaims": ["name", "email", "role"],
      "CacheParsedFile": true,
      "FilePaths": ["*.html", "*.htm"],
      "AntiforgeryFieldName": "antiForgeryFieldName",
      "AntiforgeryToken": "antiForgeryToken"
    }
  }
}
```

## Related

- [Comment Annotations Guide](../guide/annotations) - How annotations work
- [Configuration Guide](../guide/configuration) - How configuration works

## Next Steps

- [Authentication](./auth) - Configure authentication methods
- [Antiforgery](./antiforgery) - Configure CSRF protection
