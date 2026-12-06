<!-- Generated file — do not edit; regenerated with the SDK. -->

# Apps — operations

Accessor: `client.apps` · Source: `amazon_amplify/apis/apps.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.apps.create_app

- **Route**: `POST /apps`
- **Auth**: `sigv4`
- **Signature**: `def create_app(*, body: AppsRequest | AppsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateAppResult`
- **Returns (raw)**: `ApiResult[CreateAppResult, CreateAppErrorBody]`
- **Error**: `CreateAppErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `LimitExceededException` [429] · `InternalFailureException` [500] · `DependentServiceFailureException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AppsRequest` | `amazon_amplify/models/apps_request.py` |
| `AppsRequestDict` | `amazon_amplify/models/apps_request.py` |
| `CreateAppResult` | `amazon_amplify/models/create_app_result.py` |
| `CreateAppErrorBody` | `amazon_amplify/errors/create_app_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `LimitExceededException` | `amazon_amplify/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |
| `DependentServiceFailureException` | `amazon_amplify/models/dependent_service_failure_exception.py` |

### client.apps.create_branch

- **Route**: `POST /apps/{appId}/branches`
- **Auth**: `sigv4`
- **Signature**: `def create_branch(app_id: str, *, body: AppsBranchesRequest | AppsBranchesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_id`
- **Params**: `app_id` — path `appId` · `body` — JSON body
- **Returns (parsed)**: `CreateBranchResult`
- **Returns (raw)**: `ApiResult[CreateBranchResult, CreateBranchErrorBody]`
- **Error**: `CreateBranchErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `LimitExceededException` [429] · `InternalFailureException` [500] · `DependentServiceFailureException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AppsBranchesRequest` | `amazon_amplify/models/apps_branches_request.py` |
| `AppsBranchesRequestDict` | `amazon_amplify/models/apps_branches_request.py` |
| `CreateBranchResult` | `amazon_amplify/models/create_branch_result.py` |
| `CreateBranchErrorBody` | `amazon_amplify/errors/create_branch_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `NotFoundException` | `amazon_amplify/models/not_found_exception.py` |
| `LimitExceededException` | `amazon_amplify/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |
| `DependentServiceFailureException` | `amazon_amplify/models/dependent_service_failure_exception.py` |

### client.apps.create_domain_association

- **Route**: `POST /apps/{appId}/domains`
- **Auth**: `sigv4`
- **Signature**: `def create_domain_association(app_id: str, *, body: AppsDomainsRequest | AppsDomainsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_id`
- **Params**: `app_id` — path `appId` · `body` — JSON body
- **Returns (parsed)**: `CreateDomainAssociationResult`
- **Returns (raw)**: `ApiResult[CreateDomainAssociationResult, CreateDomainAssociationErrorBody]`
- **Error**: `CreateDomainAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `LimitExceededException` [429] · `InternalFailureException` [500] · `DependentServiceFailureException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AppsDomainsRequest` | `amazon_amplify/models/apps_domains_request.py` |
| `AppsDomainsRequestDict` | `amazon_amplify/models/apps_domains_request.py` |
| `CreateDomainAssociationResult` | `amazon_amplify/models/create_domain_association_result.py` |
| `CreateDomainAssociationErrorBody` | `amazon_amplify/errors/create_domain_association_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `NotFoundException` | `amazon_amplify/models/not_found_exception.py` |
| `LimitExceededException` | `amazon_amplify/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |
| `DependentServiceFailureException` | `amazon_amplify/models/dependent_service_failure_exception.py` |

### client.apps.delete_app

- **Route**: `DELETE /apps/{appId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_app(app_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_id`
- **Params**: `app_id` — path `appId`
- **Returns (parsed)**: `DeleteAppResult`
- **Returns (raw)**: `ApiResult[DeleteAppResult, DeleteAppErrorBody]`
- **Error**: `DeleteAppErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `InternalFailureException` [500] · `DependentServiceFailureException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAppResult` | `amazon_amplify/models/delete_app_result.py` |
| `DeleteAppErrorBody` | `amazon_amplify/errors/delete_app_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `NotFoundException` | `amazon_amplify/models/not_found_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |
| `DependentServiceFailureException` | `amazon_amplify/models/dependent_service_failure_exception.py` |

### client.apps.get_app

- **Route**: `GET /apps/{appId}`
- **Auth**: `sigv4`
- **Signature**: `def get_app(app_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_id`
- **Params**: `app_id` — path `appId`
- **Returns (parsed)**: `GetAppResult`
- **Returns (raw)**: `ApiResult[GetAppResult, GetAppErrorBody]`
- **Error**: `GetAppErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAppResult` | `amazon_amplify/models/get_app_result.py` |
| `GetAppErrorBody` | `amazon_amplify/errors/get_app_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `NotFoundException` | `amazon_amplify/models/not_found_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |

### client.apps.list_apps

- **Route**: `GET /apps`
- **Auth**: `sigv4`
- **Signature**: `def list_apps(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListAppsResult`
- **Returns (raw)**: `ApiResult[ListAppsResult, ListAppsErrorBody]`
- **Error**: `ListAppsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAppsResult` | `amazon_amplify/models/list_apps_result.py` |
| `ListAppsErrorBody` | `amazon_amplify/errors/list_apps_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |

### client.apps.list_branches

- **Route**: `GET /apps/{appId}/branches`
- **Auth**: `sigv4`
- **Signature**: `def list_branches(app_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_id`
- **Params**: `app_id` — path `appId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListBranchesResult`
- **Returns (raw)**: `ApiResult[ListBranchesResult, ListBranchesErrorBody]`
- **Error**: `ListBranchesErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListBranchesResult` | `amazon_amplify/models/list_branches_result.py` |
| `ListBranchesErrorBody` | `amazon_amplify/errors/list_branches_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |

### client.apps.list_domain_associations

- **Route**: `GET /apps/{appId}/domains`
- **Auth**: `sigv4`
- **Signature**: `def list_domain_associations(app_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_id`
- **Params**: `app_id` — path `appId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListDomainAssociationsResult`
- **Returns (raw)**: `ApiResult[ListDomainAssociationsResult, ListDomainAssociationsErrorBody]`
- **Error**: `ListDomainAssociationsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListDomainAssociationsResult` | `amazon_amplify/models/list_domain_associations_result.py` |
| `ListDomainAssociationsErrorBody` | `amazon_amplify/errors/list_domain_associations_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |

### client.apps.update_app

- **Route**: `POST /apps/{appId}`
- **Auth**: `sigv4`
- **Signature**: `def update_app(app_id: str, *, body: AppsRequestUpdateApp | AppsRequestUpdateAppDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_id`
- **Params**: `app_id` — path `appId` · `body` — JSON body
- **Returns (parsed)**: `UpdateAppResult`
- **Returns (raw)**: `ApiResult[UpdateAppResult, UpdateAppErrorBody]`
- **Error**: `UpdateAppErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AppsRequestUpdateApp` | `amazon_amplify/models/apps_request_update_app.py` |
| `AppsRequestUpdateAppDict` | `amazon_amplify/models/apps_request_update_app.py` |
| `UpdateAppResult` | `amazon_amplify/models/update_app_result.py` |
| `UpdateAppErrorBody` | `amazon_amplify/errors/update_app_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `NotFoundException` | `amazon_amplify/models/not_found_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |

