<!-- Generated file — do not edit; regenerated with the SDK. -->

# Backendenvironments — operations

Accessor: `client.backendenvironments` · Source: `amazon_amplify/apis/backendenvironments.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.backendenvironments.create_backend_environment

- **Route**: `POST /apps/{appId}/backendenvironments`
- **Auth**: `sigv4`
- **Signature**: `def create_backend_environment(app_id: str, *, body: AppsBackendenvironmentsRequest | AppsBackendenvironmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_id`
- **Params**: `app_id` — path `appId` · `body` — JSON body
- **Returns (parsed)**: `CreateBackendEnvironmentResult`
- **Returns (raw)**: `ApiResult[CreateBackendEnvironmentResult, CreateBackendEnvironmentErrorBody]`
- **Error**: `CreateBackendEnvironmentErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `LimitExceededException` [429] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AppsBackendenvironmentsRequest` | `amazon_amplify/models/apps_backendenvironments_request.py` |
| `AppsBackendenvironmentsRequestDict` | `amazon_amplify/models/apps_backendenvironments_request.py` |
| `CreateBackendEnvironmentResult` | `amazon_amplify/models/create_backend_environment_result.py` |
| `CreateBackendEnvironmentErrorBody` | `amazon_amplify/errors/create_backend_environment_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `NotFoundException` | `amazon_amplify/models/not_found_exception.py` |
| `LimitExceededException` | `amazon_amplify/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |

### client.backendenvironments.delete_backend_environment

- **Route**: `DELETE /apps/{appId}/backendenvironments/{environmentName}`
- **Auth**: `sigv4`
- **Signature**: `def delete_backend_environment(app_id: str, environment_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_id`, `environment_name`
- **Params**: `app_id` — path `appId` · `environment_name` — path `environmentName`
- **Returns (parsed)**: `DeleteBackendEnvironmentResult`
- **Returns (raw)**: `ApiResult[DeleteBackendEnvironmentResult, DeleteBackendEnvironmentErrorBody]`
- **Error**: `DeleteBackendEnvironmentErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `InternalFailureException` [500] · `DependentServiceFailureException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteBackendEnvironmentResult` | `amazon_amplify/models/delete_backend_environment_result.py` |
| `DeleteBackendEnvironmentErrorBody` | `amazon_amplify/errors/delete_backend_environment_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `NotFoundException` | `amazon_amplify/models/not_found_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |
| `DependentServiceFailureException` | `amazon_amplify/models/dependent_service_failure_exception.py` |

### client.backendenvironments.get_backend_environment

- **Route**: `GET /apps/{appId}/backendenvironments/{environmentName}`
- **Auth**: `sigv4`
- **Signature**: `def get_backend_environment(app_id: str, environment_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_id`, `environment_name`
- **Params**: `app_id` — path `appId` · `environment_name` — path `environmentName`
- **Returns (parsed)**: `GetBackendEnvironmentResult`
- **Returns (raw)**: `ApiResult[GetBackendEnvironmentResult, GetBackendEnvironmentErrorBody]`
- **Error**: `GetBackendEnvironmentErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetBackendEnvironmentResult` | `amazon_amplify/models/get_backend_environment_result.py` |
| `GetBackendEnvironmentErrorBody` | `amazon_amplify/errors/get_backend_environment_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `NotFoundException` | `amazon_amplify/models/not_found_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |

### client.backendenvironments.list_backend_environments

- **Route**: `GET /apps/{appId}/backendenvironments`
- **Auth**: `sigv4`
- **Signature**: `def list_backend_environments(app_id: str, *, environment_name: str | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_id`
- **Params**: `app_id` — path `appId` · `environment_name` — query `environmentName` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListBackendEnvironmentsResult`
- **Returns (raw)**: `ApiResult[ListBackendEnvironmentsResult, ListBackendEnvironmentsErrorBody]`
- **Error**: `ListBackendEnvironmentsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListBackendEnvironmentsResult` | `amazon_amplify/models/list_backend_environments_result.py` |
| `ListBackendEnvironmentsErrorBody` | `amazon_amplify/errors/list_backend_environments_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |

