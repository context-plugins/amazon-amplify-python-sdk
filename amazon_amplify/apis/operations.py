from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_deployment_error import CreateDeploymentErrorBody, create_deployment_error_mapper
from ..errors.generate_access_logs_error import GenerateAccessLogsErrorBody, generate_access_logs_error_mapper
from ..errors.get_artifact_url_error import GetArtifactUrlErrorBody, get_artifact_url_error_mapper
from ..errors.list_artifacts_error import ListArtifactsErrorBody, list_artifacts_error_mapper
from ..errors.start_deployment_error import StartDeploymentErrorBody, start_deployment_error_mapper
from ..errors.stop_job_error import StopJobErrorBody, stop_job_error_mapper
from ..models.apps_accesslogs_request import AppsAccesslogsRequest, AppsAccesslogsRequestDict
from ..models.apps_branches_deployments_request import (
    AppsBranchesDeploymentsRequest,
    AppsBranchesDeploymentsRequestDict,
)
from ..models.apps_branches_deployments_start_request import (
    AppsBranchesDeploymentsStartRequest,
    AppsBranchesDeploymentsStartRequestDict,
)
from ..models.create_deployment_result import CreateDeploymentResult
from ..models.generate_access_logs_result import GenerateAccessLogsResult
from ..models.get_artifact_url_result import GetArtifactUrlResult
from ..models.list_artifacts_result import ListArtifactsResult
from ..models.start_deployment_result import StartDeploymentResult
from ..models.stop_job_result import StopJobResult
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def create_deployment(
        self,
        app_id: str,
        branch_name: str,
        *,
        body: AppsBranchesDeploymentsRequest | AppsBranchesDeploymentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDeploymentResult:
        """Creates a deployment for a manually deployed Amplify app. Manually deployed apps are not connected to a Git
        repository. The maximum duration between the CreateDeployment call and the StartDeployment call cannot exceed 8
        hours. If the duration exceeds 8 hours, the StartDeployment call and the associated Job will fail.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch to use for the job.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalFailureException LimitExceededException UnauthorizedException
                ``error`` is ``BadRequestException | UnauthorizedException | LimitExceededException |
                InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.create_deployment(app_id, branch_name, body=body, request_options=request_options)
        )

    def generate_access_logs(
        self,
        app_id: str,
        *,
        body: AppsAccesslogsRequest | AppsAccesslogsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GenerateAccessLogsResult:
        """Returns the website access logs for a specific time range using a presigned URL.

        Args:
            app_id: The unique ID for an Amplify app.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalFailureException NotFoundException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(self._with_raw_response.generate_access_logs(app_id, body=body, request_options=request_options))

    def get_artifact_url(
        self, artifact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetArtifactUrlResult:
        """Returns the artifact info that corresponds to an artifact id.

        Args:
            artifact_id: The unique ID for an artifact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalFailureException LimitExceededException NotFoundException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                LimitExceededException | InternalFailureException | RawError``."""
        return unwrap(self._with_raw_response.get_artifact_url(artifact_id, request_options=request_options))

    def list_artifacts(
        self,
        app_id: str,
        branch_name: str,
        job_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListArtifactsResult:
        """Returns a list of end-to-end testing artifacts for a specified app, branch, and job. To return the build
        artifacts, use the GetJob API. For more information about Amplify testing support, see Setting up end-to-end
        Cypress tests for your Amplify application in the Amplify Hosting User Guide.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of a branch that is part of an Amplify app.
            job_id: The unique ID for a job.
            next_token: A pagination token. Set to null to start listing artifacts from start. If a non-null pagination
                token is returned in a result, pass its value in here to list more artifacts.
            max_results: The maximum number of records to list in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalFailureException LimitExceededException UnauthorizedException
                ``error`` is ``BadRequestException | UnauthorizedException | LimitExceededException |
                InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.list_artifacts(
                app_id,
                branch_name,
                job_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def start_deployment(
        self,
        app_id: str,
        branch_name: str,
        *,
        body: AppsBranchesDeploymentsStartRequest | AppsBranchesDeploymentsStartRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartDeploymentResult:
        """Starts a deployment for a manually deployed app. Manually deployed apps are not connected to a Git
        repository. The maximum duration between the CreateDeployment call and the StartDeployment call cannot exceed 8
        hours. If the duration exceeds 8 hours, the StartDeployment call and the associated Job will fail.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch to use for the deployment job.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalFailureException LimitExceededException NotFoundException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                LimitExceededException | InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.start_deployment(app_id, branch_name, body=body, request_options=request_options)
        )

    def stop_job(
        self, app_id: str, branch_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> StopJobResult:
        """Stops a job that is in progress for a branch of an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch to use for the stop job request.
            job_id: The unique id for the job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalFailureException LimitExceededException NotFoundException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                LimitExceededException | InternalFailureException | RawError``."""
        return unwrap(self._with_raw_response.stop_job(app_id, branch_name, job_id, request_options=request_options))

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def create_deployment(
        self,
        app_id: str,
        branch_name: str,
        *,
        body: AppsBranchesDeploymentsRequest | AppsBranchesDeploymentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDeploymentResult:
        """Creates a deployment for a manually deployed Amplify app. Manually deployed apps are not connected to a Git
        repository. The maximum duration between the CreateDeployment call and the StartDeployment call cannot exceed 8
        hours. If the duration exceeds 8 hours, the StartDeployment call and the associated Job will fail.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch to use for the job.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalFailureException LimitExceededException UnauthorizedException
                ``error`` is ``BadRequestException | UnauthorizedException | LimitExceededException |
                InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_deployment(
                app_id, branch_name, body=body, request_options=request_options
            ),
        )

    async def generate_access_logs(
        self,
        app_id: str,
        *,
        body: AppsAccesslogsRequest | AppsAccesslogsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GenerateAccessLogsResult:
        """Returns the website access logs for a specific time range using a presigned URL.

        Args:
            app_id: The unique ID for an Amplify app.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalFailureException NotFoundException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.generate_access_logs(app_id, body=body, request_options=request_options)
        )

    async def get_artifact_url(
        self, artifact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetArtifactUrlResult:
        """Returns the artifact info that corresponds to an artifact id.

        Args:
            artifact_id: The unique ID for an artifact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalFailureException LimitExceededException NotFoundException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                LimitExceededException | InternalFailureException | RawError``."""
        return unwrap(await self._with_raw_response.get_artifact_url(artifact_id, request_options=request_options))

    async def list_artifacts(
        self,
        app_id: str,
        branch_name: str,
        job_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListArtifactsResult:
        """Returns a list of end-to-end testing artifacts for a specified app, branch, and job. To return the build
        artifacts, use the GetJob API. For more information about Amplify testing support, see Setting up end-to-end
        Cypress tests for your Amplify application in the Amplify Hosting User Guide.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of a branch that is part of an Amplify app.
            job_id: The unique ID for a job.
            next_token: A pagination token. Set to null to start listing artifacts from start. If a non-null pagination
                token is returned in a result, pass its value in here to list more artifacts.
            max_results: The maximum number of records to list in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalFailureException LimitExceededException UnauthorizedException
                ``error`` is ``BadRequestException | UnauthorizedException | LimitExceededException |
                InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_artifacts(
                app_id,
                branch_name,
                job_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def start_deployment(
        self,
        app_id: str,
        branch_name: str,
        *,
        body: AppsBranchesDeploymentsStartRequest | AppsBranchesDeploymentsStartRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartDeploymentResult:
        """Starts a deployment for a manually deployed app. Manually deployed apps are not connected to a Git
        repository. The maximum duration between the CreateDeployment call and the StartDeployment call cannot exceed 8
        hours. If the duration exceeds 8 hours, the StartDeployment call and the associated Job will fail.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch to use for the deployment job.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalFailureException LimitExceededException NotFoundException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                LimitExceededException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_deployment(
                app_id, branch_name, body=body, request_options=request_options
            ),
        )

    async def stop_job(
        self, app_id: str, branch_name: str, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> StopJobResult:
        """Stops a job that is in progress for a branch of an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch to use for the stop job request.
            job_id: The unique id for the job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalFailureException LimitExceededException NotFoundException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                LimitExceededException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.stop_job(app_id, branch_name, job_id, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_deployment(
        self,
        app_id: str,
        branch_name: str,
        *,
        body: AppsBranchesDeploymentsRequest | AppsBranchesDeploymentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDeploymentResult, CreateDeploymentErrorBody]:
        """Creates a deployment for a manually deployed Amplify app. Manually deployed apps are not connected to a Git
        repository. The maximum duration between the CreateDeployment call and the StartDeployment call cannot exceed 8
        hours. If the duration exceeds 8 hours, the StartDeployment call and the associated Job will fail.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch to use for the job.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/apps/{appId}/branches/{branchName}/deployments"),
            path_params=[param[str]("appId", app_id), param[str]("branchName", branch_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppsBranchesDeploymentsRequest | AppsBranchesDeploymentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDeploymentResult],
            error_mapper=create_deployment_error_mapper,
            request_options=request_options,
        )

    def generate_access_logs(
        self,
        app_id: str,
        *,
        body: AppsAccesslogsRequest | AppsAccesslogsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GenerateAccessLogsResult, GenerateAccessLogsErrorBody]:
        """Returns the website access logs for a specific time range using a presigned URL.

        Args:
            app_id: The unique ID for an Amplify app.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/apps/{appId}/accesslogs"),
            path_params=[param[str]("appId", app_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppsAccesslogsRequest | AppsAccesslogsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GenerateAccessLogsResult],
            error_mapper=generate_access_logs_error_mapper,
            request_options=request_options,
        )

    def get_artifact_url(
        self, artifact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetArtifactUrlResult, GetArtifactUrlErrorBody]:
        """Returns the artifact info that corresponds to an artifact id.

        Args:
            artifact_id: The unique ID for an artifact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/artifacts/{artifactId}"),
            path_params=[param[str]("artifactId", artifact_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetArtifactUrlResult],
            error_mapper=get_artifact_url_error_mapper,
            request_options=request_options,
        )

    def list_artifacts(
        self,
        app_id: str,
        branch_name: str,
        job_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListArtifactsResult, ListArtifactsErrorBody]:
        """Returns a list of end-to-end testing artifacts for a specified app, branch, and job. To return the build
        artifacts, use the GetJob API. For more information about Amplify testing support, see Setting up end-to-end
        Cypress tests for your Amplify application in the Amplify Hosting User Guide.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of a branch that is part of an Amplify app.
            job_id: The unique ID for a job.
            next_token: A pagination token. Set to null to start listing artifacts from start. If a non-null pagination
                token is returned in a result, pass its value in here to list more artifacts.
            max_results: The maximum number of records to list in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/apps/{appId}/branches/{branchName}/jobs/{jobId}/artifacts"),
            path_params=[
                param[str]("appId", app_id),
                param[str]("branchName", branch_name),
                param[str]("jobId", job_id),
            ],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListArtifactsResult],
            error_mapper=list_artifacts_error_mapper,
            request_options=request_options,
        )

    def start_deployment(
        self,
        app_id: str,
        branch_name: str,
        *,
        body: AppsBranchesDeploymentsStartRequest | AppsBranchesDeploymentsStartRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartDeploymentResult, StartDeploymentErrorBody]:
        """Starts a deployment for a manually deployed app. Manually deployed apps are not connected to a Git
        repository. The maximum duration between the CreateDeployment call and the StartDeployment call cannot exceed 8
        hours. If the duration exceeds 8 hours, the StartDeployment call and the associated Job will fail.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch to use for the deployment job.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/apps/{appId}/branches/{branchName}/deployments/start"),
            path_params=[param[str]("appId", app_id), param[str]("branchName", branch_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppsBranchesDeploymentsStartRequest | AppsBranchesDeploymentsStartRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartDeploymentResult],
            error_mapper=start_deployment_error_mapper,
            request_options=request_options,
        )

    def stop_job(
        self, app_id: str, branch_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[StopJobResult, StopJobErrorBody]:
        """Stops a job that is in progress for a branch of an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch to use for the stop job request.
            job_id: The unique id for the job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/apps/{appId}/branches/{branchName}/jobs/{jobId}/stop"),
            path_params=[
                param[str]("appId", app_id),
                param[str]("branchName", branch_name),
                param[str]("jobId", job_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StopJobResult],
            error_mapper=stop_job_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_deployment(
        self,
        app_id: str,
        branch_name: str,
        *,
        body: AppsBranchesDeploymentsRequest | AppsBranchesDeploymentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDeploymentResult, CreateDeploymentErrorBody]:
        """Creates a deployment for a manually deployed Amplify app. Manually deployed apps are not connected to a Git
        repository. The maximum duration between the CreateDeployment call and the StartDeployment call cannot exceed 8
        hours. If the duration exceeds 8 hours, the StartDeployment call and the associated Job will fail.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch to use for the job.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/apps/{appId}/branches/{branchName}/deployments"),
            path_params=[param[str]("appId", app_id), param[str]("branchName", branch_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppsBranchesDeploymentsRequest | AppsBranchesDeploymentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDeploymentResult],
            error_mapper=create_deployment_error_mapper,
            request_options=request_options,
        )

    async def generate_access_logs(
        self,
        app_id: str,
        *,
        body: AppsAccesslogsRequest | AppsAccesslogsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GenerateAccessLogsResult, GenerateAccessLogsErrorBody]:
        """Returns the website access logs for a specific time range using a presigned URL.

        Args:
            app_id: The unique ID for an Amplify app.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/apps/{appId}/accesslogs"),
            path_params=[param[str]("appId", app_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppsAccesslogsRequest | AppsAccesslogsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GenerateAccessLogsResult],
            error_mapper=generate_access_logs_error_mapper,
            request_options=request_options,
        )

    async def get_artifact_url(
        self, artifact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetArtifactUrlResult, GetArtifactUrlErrorBody]:
        """Returns the artifact info that corresponds to an artifact id.

        Args:
            artifact_id: The unique ID for an artifact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/artifacts/{artifactId}"),
            path_params=[param[str]("artifactId", artifact_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetArtifactUrlResult],
            error_mapper=get_artifact_url_error_mapper,
            request_options=request_options,
        )

    async def list_artifacts(
        self,
        app_id: str,
        branch_name: str,
        job_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListArtifactsResult, ListArtifactsErrorBody]:
        """Returns a list of end-to-end testing artifacts for a specified app, branch, and job. To return the build
        artifacts, use the GetJob API. For more information about Amplify testing support, see Setting up end-to-end
        Cypress tests for your Amplify application in the Amplify Hosting User Guide.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of a branch that is part of an Amplify app.
            job_id: The unique ID for a job.
            next_token: A pagination token. Set to null to start listing artifacts from start. If a non-null pagination
                token is returned in a result, pass its value in here to list more artifacts.
            max_results: The maximum number of records to list in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/apps/{appId}/branches/{branchName}/jobs/{jobId}/artifacts"),
            path_params=[
                param[str]("appId", app_id),
                param[str]("branchName", branch_name),
                param[str]("jobId", job_id),
            ],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListArtifactsResult],
            error_mapper=list_artifacts_error_mapper,
            request_options=request_options,
        )

    async def start_deployment(
        self,
        app_id: str,
        branch_name: str,
        *,
        body: AppsBranchesDeploymentsStartRequest | AppsBranchesDeploymentsStartRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartDeploymentResult, StartDeploymentErrorBody]:
        """Starts a deployment for a manually deployed app. Manually deployed apps are not connected to a Git
        repository. The maximum duration between the CreateDeployment call and the StartDeployment call cannot exceed 8
        hours. If the duration exceeds 8 hours, the StartDeployment call and the associated Job will fail.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch to use for the deployment job.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/apps/{appId}/branches/{branchName}/deployments/start"),
            path_params=[param[str]("appId", app_id), param[str]("branchName", branch_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppsBranchesDeploymentsStartRequest | AppsBranchesDeploymentsStartRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartDeploymentResult],
            error_mapper=start_deployment_error_mapper,
            request_options=request_options,
        )

    async def stop_job(
        self, app_id: str, branch_name: str, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[StopJobResult, StopJobErrorBody]:
        """Stops a job that is in progress for a branch of an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch to use for the stop job request.
            job_id: The unique id for the job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/apps/{appId}/branches/{branchName}/jobs/{jobId}/stop"),
            path_params=[
                param[str]("appId", app_id),
                param[str]("branchName", branch_name),
                param[str]("jobId", job_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StopJobResult],
            error_mapper=stop_job_error_mapper,
            request_options=request_options,
        )
