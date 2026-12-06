<!-- Generated file — do not edit; regenerated with the SDK. -->

# Branches — operations

Accessor: `client.branches` · Source: `amazon_amplify/apis/branches.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.branches.create_branch2

- **Route**: `POST /apps/{appId}/branches`
- **Auth**: `sigv4`
- **Signature**: `def create_branch2(app_id: str, *, body: AppsBranchesRequest | AppsBranchesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_id`
- **Params**: `app_id` — path `appId` · `body` — JSON body
- **Returns (parsed)**: `CreateBranchResult`
- **Returns (raw)**: `ApiResult[CreateBranchResult, CreateBranch2ErrorBody]`
- **Error**: `CreateBranch2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `LimitExceededException` [429] · `InternalFailureException` [500] · `DependentServiceFailureException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AppsBranchesRequest` | `amazon_amplify/models/apps_branches_request.py` |
| `AppsBranchesRequestDict` | `amazon_amplify/models/apps_branches_request.py` |
| `CreateBranchResult` | `amazon_amplify/models/create_branch_result.py` |
| `CreateBranch2ErrorBody` | `amazon_amplify/errors/create_branch2_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `NotFoundException` | `amazon_amplify/models/not_found_exception.py` |
| `LimitExceededException` | `amazon_amplify/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |
| `DependentServiceFailureException` | `amazon_amplify/models/dependent_service_failure_exception.py` |

### client.branches.delete_branch

- **Route**: `DELETE /apps/{appId}/branches/{branchName}`
- **Auth**: `sigv4`
- **Signature**: `def delete_branch(app_id: str, branch_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_id`, `branch_name`
- **Params**: `app_id` — path `appId` · `branch_name` — path `branchName`
- **Returns (parsed)**: `DeleteBranchResult`
- **Returns (raw)**: `ApiResult[DeleteBranchResult, DeleteBranchErrorBody]`
- **Error**: `DeleteBranchErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `InternalFailureException` [500] · `DependentServiceFailureException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteBranchResult` | `amazon_amplify/models/delete_branch_result.py` |
| `DeleteBranchErrorBody` | `amazon_amplify/errors/delete_branch_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `NotFoundException` | `amazon_amplify/models/not_found_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |
| `DependentServiceFailureException` | `amazon_amplify/models/dependent_service_failure_exception.py` |

### client.branches.get_branch

- **Route**: `GET /apps/{appId}/branches/{branchName}`
- **Auth**: `sigv4`
- **Signature**: `def get_branch(app_id: str, branch_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_id`, `branch_name`
- **Params**: `app_id` — path `appId` · `branch_name` — path `branchName`
- **Returns (parsed)**: `GetBranchResult`
- **Returns (raw)**: `ApiResult[GetBranchResult, GetBranchErrorBody]`
- **Error**: `GetBranchErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetBranchResult` | `amazon_amplify/models/get_branch_result.py` |
| `GetBranchErrorBody` | `amazon_amplify/errors/get_branch_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `NotFoundException` | `amazon_amplify/models/not_found_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |

### client.branches.list_branches2

- **Route**: `GET /apps/{appId}/branches`
- **Auth**: `sigv4`
- **Signature**: `def list_branches2(app_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_id`
- **Params**: `app_id` — path `appId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListBranchesResult`
- **Returns (raw)**: `ApiResult[ListBranchesResult, ListBranches2ErrorBody]`
- **Error**: `ListBranches2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListBranchesResult` | `amazon_amplify/models/list_branches_result.py` |
| `ListBranches2ErrorBody` | `amazon_amplify/errors/list_branches2_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |

### client.branches.update_branch

- **Route**: `POST /apps/{appId}/branches/{branchName}`
- **Auth**: `sigv4`
- **Signature**: `def update_branch(app_id: str, branch_name: str, *, body: AppsBranchesRequestUpdateBranch | AppsBranchesRequestUpdateBranchDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_id`, `branch_name`
- **Params**: `app_id` — path `appId` · `branch_name` — path `branchName` · `body` — JSON body
- **Returns (parsed)**: `UpdateBranchResult`
- **Returns (raw)**: `ApiResult[UpdateBranchResult, UpdateBranchErrorBody]`
- **Error**: `UpdateBranchErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `InternalFailureException` [500] · `DependentServiceFailureException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AppsBranchesRequestUpdateBranch` | `amazon_amplify/models/apps_branches_request_update_branch.py` |
| `AppsBranchesRequestUpdateBranchDict` | `amazon_amplify/models/apps_branches_request_update_branch.py` |
| `UpdateBranchResult` | `amazon_amplify/models/update_branch_result.py` |
| `UpdateBranchErrorBody` | `amazon_amplify/errors/update_branch_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `NotFoundException` | `amazon_amplify/models/not_found_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |
| `DependentServiceFailureException` | `amazon_amplify/models/dependent_service_failure_exception.py` |

