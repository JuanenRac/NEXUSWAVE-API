# Versioning and deprecation

## What has a version

| What | Where | Meaning |
|---|---|---|
| Interface | the path prefix `/api/v1` | what a client can rely on |
| Contract files | `info.version`, the version of this repository | which text of the interface this is |
| Messages | `schema_version` of the envelope | the shape of a message, which comes from NEXUSWAVE-CORE |
| Server | `version` of `GET /api/v1/info` | the program that answers |

`GET /healthz` has no version: it only says that the server is alive.

## Changes inside `/api/v1`

Allowed: a new operation, a new optional field in a request, a new field in an answer, a new error code, a new value of a list of values, and a new limit that is off unless it is set. A client has to ignore the fields of an answer that it does not know and to treat an unknown error code by its HTTP status.

Not allowed: removing or renaming an operation or a field, making an optional field required, changing the type or the meaning of a field, or asking a role or a credential for something that was open. Such a change goes under a new prefix, `/api/v2`, and both prefixes are served together for at least two releases of the server.

One exception: a change that closes a security hole may be made in `/api/v1`; the changelog says so.

The list [`openapi/v1-operations.txt`](../openapi/v1-operations.txt) holds the published operations. A line is added with each new operation and none is removed; a test fails otherwise.

## Deprecating something

1. In the contract, the operation gets `deprecated: true` and `x-nexuswave-deprecation` with `since` (the version that announces it) and `replaced_by` (the operation to use, such as `GET /api/v1/nodes`, or `none`).
2. The server answers the deprecated operation as before and adds the header `Deprecation`; the test of NEXUSWAVE-SERVER against the contract fails without it.
3. The changelog of this repository and of the server name it.
4. It keeps working for the whole life of `/api/v1`.

A deprecated field is described as such in its schema and keeps being sent.

## The clients

NEXUSWAVE-SDK has a call for every operation of the server contract, and its tests fail when one is missing.
