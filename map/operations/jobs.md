<!-- Generated file — do not edit; regenerated with the SDK. -->

# Jobs — operations

Accessor: `client.jobs` · Source: `amazon_amplify/apis/jobs.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.jobs.delete_job

- **Route**: `DELETE /apps/{appId}/branches/{branchName}/jobs/{jobId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_job(app_id: str, branch_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_id`, `branch_name`, `job_id`
- **Params**: `app_id` — path `appId` · `branch_name` — path `branchName` · `job_id` — path `jobId`
- **Returns (parsed)**: `DeleteJobResult`
- **Returns (raw)**: `ApiResult[DeleteJobResult, DeleteJobErrorBody]`
- **Error**: `DeleteJobErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `LimitExceededException` [429] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteJobResult` | `amazon_amplify/models/delete_job_result.py` |
| `DeleteJobErrorBody` | `amazon_amplify/errors/delete_job_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `NotFoundException` | `amazon_amplify/models/not_found_exception.py` |
| `LimitExceededException` | `amazon_amplify/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |

### client.jobs.get_job

- **Route**: `GET /apps/{appId}/branches/{branchName}/jobs/{jobId}`
- **Auth**: `sigv4`
- **Signature**: `def get_job(app_id: str, branch_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_id`, `branch_name`, `job_id`
- **Params**: `app_id` — path `appId` · `branch_name` — path `branchName` · `job_id` — path `jobId`
- **Returns (parsed)**: `GetJobResult`
- **Returns (raw)**: `ApiResult[GetJobResult, GetJobErrorBody]`
- **Error**: `GetJobErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `LimitExceededException` [429] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetJobResult` | `amazon_amplify/models/get_job_result.py` |
| `GetJobErrorBody` | `amazon_amplify/errors/get_job_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `NotFoundException` | `amazon_amplify/models/not_found_exception.py` |
| `LimitExceededException` | `amazon_amplify/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |

### client.jobs.list_jobs

- **Route**: `GET /apps/{appId}/branches/{branchName}/jobs`
- **Auth**: `sigv4`
- **Signature**: `def list_jobs(app_id: str, branch_name: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_id`, `branch_name`
- **Params**: `app_id` — path `appId` · `branch_name` — path `branchName` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListJobsResult`
- **Returns (raw)**: `ApiResult[ListJobsResult, ListJobsErrorBody]`
- **Error**: `ListJobsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `LimitExceededException` [429] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListJobsResult` | `amazon_amplify/models/list_jobs_result.py` |
| `ListJobsErrorBody` | `amazon_amplify/errors/list_jobs_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `LimitExceededException` | `amazon_amplify/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |

### client.jobs.start_job

- **Route**: `POST /apps/{appId}/branches/{branchName}/jobs`
- **Auth**: `sigv4`
- **Signature**: `def start_job(app_id: str, branch_name: str, *, body: AppsBranchesJobsRequest | AppsBranchesJobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_id`, `branch_name`
- **Params**: `app_id` — path `appId` · `branch_name` — path `branchName` · `body` — JSON body
- **Returns (parsed)**: `StartJobResult`
- **Returns (raw)**: `ApiResult[StartJobResult, StartJobErrorBody]`
- **Error**: `StartJobErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `LimitExceededException` [429] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AppsBranchesJobsRequest` | `amazon_amplify/models/apps_branches_jobs_request.py` |
| `AppsBranchesJobsRequestDict` | `amazon_amplify/models/apps_branches_jobs_request.py` |
| `StartJobResult` | `amazon_amplify/models/start_job_result.py` |
| `StartJobErrorBody` | `amazon_amplify/errors/start_job_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `NotFoundException` | `amazon_amplify/models/not_found_exception.py` |
| `LimitExceededException` | `amazon_amplify/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |

