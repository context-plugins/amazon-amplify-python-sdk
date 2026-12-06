<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_amplify/apis/operations.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.create_deployment

- **Route**: `POST /apps/{appId}/branches/{branchName}/deployments`
- **Auth**: `sigv4`
- **Signature**: `def create_deployment(app_id: str, branch_name: str, *, body: AppsBranchesDeploymentsRequest | AppsBranchesDeploymentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_id`, `branch_name`
- **Params**: `app_id` — path `appId` · `branch_name` — path `branchName` · `body` — JSON body
- **Returns (parsed)**: `CreateDeploymentResult`
- **Returns (raw)**: `ApiResult[CreateDeploymentResult, CreateDeploymentErrorBody]`
- **Error**: `CreateDeploymentErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `LimitExceededException` [429] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AppsBranchesDeploymentsRequest` | `amazon_amplify/models/apps_branches_deployments_request.py` |
| `AppsBranchesDeploymentsRequestDict` | `amazon_amplify/models/apps_branches_deployments_request.py` |
| `CreateDeploymentResult` | `amazon_amplify/models/create_deployment_result.py` |
| `CreateDeploymentErrorBody` | `amazon_amplify/errors/create_deployment_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `LimitExceededException` | `amazon_amplify/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |

### client.operations.generate_access_logs

- **Route**: `POST /apps/{appId}/accesslogs`
- **Auth**: `sigv4`
- **Signature**: `def generate_access_logs(app_id: str, *, body: AppsAccesslogsRequest | AppsAccesslogsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_id`
- **Params**: `app_id` — path `appId` · `body` — JSON body
- **Returns (parsed)**: `GenerateAccessLogsResult`
- **Returns (raw)**: `ApiResult[GenerateAccessLogsResult, GenerateAccessLogsErrorBody]`
- **Error**: `GenerateAccessLogsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AppsAccesslogsRequest` | `amazon_amplify/models/apps_accesslogs_request.py` |
| `AppsAccesslogsRequestDict` | `amazon_amplify/models/apps_accesslogs_request.py` |
| `GenerateAccessLogsResult` | `amazon_amplify/models/generate_access_logs_result.py` |
| `GenerateAccessLogsErrorBody` | `amazon_amplify/errors/generate_access_logs_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `NotFoundException` | `amazon_amplify/models/not_found_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |

### client.operations.get_artifact_url

- **Route**: `GET /artifacts/{artifactId}`
- **Auth**: `sigv4`
- **Signature**: `def get_artifact_url(artifact_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `artifact_id`
- **Params**: `artifact_id` — path `artifactId`
- **Returns (parsed)**: `GetArtifactUrlResult`
- **Returns (raw)**: `ApiResult[GetArtifactUrlResult, GetArtifactUrlErrorBody]`
- **Error**: `GetArtifactUrlErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `LimitExceededException` [429] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetArtifactUrlResult` | `amazon_amplify/models/get_artifact_url_result.py` |
| `GetArtifactUrlErrorBody` | `amazon_amplify/errors/get_artifact_url_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `NotFoundException` | `amazon_amplify/models/not_found_exception.py` |
| `LimitExceededException` | `amazon_amplify/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |

### client.operations.list_artifacts

- **Route**: `GET /apps/{appId}/branches/{branchName}/jobs/{jobId}/artifacts`
- **Auth**: `sigv4`
- **Signature**: `def list_artifacts(app_id: str, branch_name: str, job_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_id`, `branch_name`, `job_id`
- **Params**: `app_id` — path `appId` · `branch_name` — path `branchName` · `job_id` — path `jobId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListArtifactsResult`
- **Returns (raw)**: `ApiResult[ListArtifactsResult, ListArtifactsErrorBody]`
- **Error**: `ListArtifactsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `LimitExceededException` [429] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListArtifactsResult` | `amazon_amplify/models/list_artifacts_result.py` |
| `ListArtifactsErrorBody` | `amazon_amplify/errors/list_artifacts_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `LimitExceededException` | `amazon_amplify/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |

### client.operations.start_deployment

- **Route**: `POST /apps/{appId}/branches/{branchName}/deployments/start`
- **Auth**: `sigv4`
- **Signature**: `def start_deployment(app_id: str, branch_name: str, *, body: AppsBranchesDeploymentsStartRequest | AppsBranchesDeploymentsStartRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_id`, `branch_name`
- **Params**: `app_id` — path `appId` · `branch_name` — path `branchName` · `body` — JSON body
- **Returns (parsed)**: `StartDeploymentResult`
- **Returns (raw)**: `ApiResult[StartDeploymentResult, StartDeploymentErrorBody]`
- **Error**: `StartDeploymentErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `LimitExceededException` [429] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AppsBranchesDeploymentsStartRequest` | `amazon_amplify/models/apps_branches_deployments_start_request.py` |
| `AppsBranchesDeploymentsStartRequestDict` | `amazon_amplify/models/apps_branches_deployments_start_request.py` |
| `StartDeploymentResult` | `amazon_amplify/models/start_deployment_result.py` |
| `StartDeploymentErrorBody` | `amazon_amplify/errors/start_deployment_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `NotFoundException` | `amazon_amplify/models/not_found_exception.py` |
| `LimitExceededException` | `amazon_amplify/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |

### client.operations.stop_job

- **Route**: `DELETE /apps/{appId}/branches/{branchName}/jobs/{jobId}/stop`
- **Auth**: `sigv4`
- **Signature**: `def stop_job(app_id: str, branch_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_id`, `branch_name`, `job_id`
- **Params**: `app_id` — path `appId` · `branch_name` — path `branchName` · `job_id` — path `jobId`
- **Returns (parsed)**: `StopJobResult`
- **Returns (raw)**: `ApiResult[StopJobResult, StopJobErrorBody]`
- **Error**: `StopJobErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `LimitExceededException` [429] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StopJobResult` | `amazon_amplify/models/stop_job_result.py` |
| `StopJobErrorBody` | `amazon_amplify/errors/stop_job_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `NotFoundException` | `amazon_amplify/models/not_found_exception.py` |
| `LimitExceededException` | `amazon_amplify/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |

