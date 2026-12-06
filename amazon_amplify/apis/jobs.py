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
from ..errors.delete_job_error import DeleteJobErrorBody, delete_job_error_mapper
from ..errors.get_job_error import GetJobErrorBody, get_job_error_mapper
from ..errors.list_jobs_error import ListJobsErrorBody, list_jobs_error_mapper
from ..errors.start_job_error import StartJobErrorBody, start_job_error_mapper
from ..models.apps_branches_jobs_request import AppsBranchesJobsRequest, AppsBranchesJobsRequestDict
from ..models.delete_job_result import DeleteJobResult
from ..models.get_job_result import GetJobResult
from ..models.list_jobs_result import ListJobsResult
from ..models.start_job_result import StartJobResult
from ..server.server import Server


class Jobs:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = JobsWithRawResponse(client, server, auth)

    def delete_job(
        self, app_id: str, branch_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteJobResult:
        """Deletes a job for a branch of an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch to use for the job.
            job_id: The unique ID for the job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalFailureException LimitExceededException NotFoundException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                LimitExceededException | InternalFailureException | RawError``."""
        return unwrap(self._with_raw_response.delete_job(app_id, branch_name, job_id, request_options=request_options))

    def get_job(
        self, app_id: str, branch_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetJobResult:
        """Returns a job for a branch of an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch to use for the job.
            job_id: The unique ID for the job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalFailureException LimitExceededException NotFoundException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                LimitExceededException | InternalFailureException | RawError``."""
        return unwrap(self._with_raw_response.get_job(app_id, branch_name, job_id, request_options=request_options))

    def list_jobs(
        self,
        app_id: str,
        branch_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListJobsResult:
        """Lists the jobs for a branch of an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch to use for the request.
            next_token: A pagination token. Set to null to start listing steps from the start. If a non-null pagination
                token is returned in a result, pass its value in here to list more steps.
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
            self._with_raw_response.list_jobs(
                app_id, branch_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def start_job(
        self,
        app_id: str,
        branch_name: str,
        *,
        body: AppsBranchesJobsRequest | AppsBranchesJobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartJobResult:
        """Starts a new job for a branch of an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch to use for the job.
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
            self._with_raw_response.start_job(app_id, branch_name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> JobsWithRawResponse:
        return self._with_raw_response


class AsyncJobs:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncJobsWithRawResponse(client, server, auth)

    async def delete_job(
        self, app_id: str, branch_name: str, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteJobResult:
        """Deletes a job for a branch of an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch to use for the job.
            job_id: The unique ID for the job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalFailureException LimitExceededException NotFoundException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                LimitExceededException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_job(app_id, branch_name, job_id, request_options=request_options)
        )

    async def get_job(
        self, app_id: str, branch_name: str, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetJobResult:
        """Returns a job for a branch of an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch to use for the job.
            job_id: The unique ID for the job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalFailureException LimitExceededException NotFoundException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                LimitExceededException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_job(app_id, branch_name, job_id, request_options=request_options)
        )

    async def list_jobs(
        self,
        app_id: str,
        branch_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListJobsResult:
        """Lists the jobs for a branch of an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch to use for the request.
            next_token: A pagination token. Set to null to start listing steps from the start. If a non-null pagination
                token is returned in a result, pass its value in here to list more steps.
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
            await self._with_raw_response.list_jobs(
                app_id, branch_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def start_job(
        self,
        app_id: str,
        branch_name: str,
        *,
        body: AppsBranchesJobsRequest | AppsBranchesJobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartJobResult:
        """Starts a new job for a branch of an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch to use for the job.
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
            await self._with_raw_response.start_job(app_id, branch_name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncJobsWithRawResponse:
        return self._with_raw_response


class JobsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_job(
        self, app_id: str, branch_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteJobResult, DeleteJobErrorBody]:
        """Deletes a job for a branch of an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch to use for the job.
            job_id: The unique ID for the job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/apps/{appId}/branches/{branchName}/jobs/{jobId}"),
            path_params=[
                param[str]("appId", app_id),
                param[str]("branchName", branch_name),
                param[str]("jobId", job_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteJobResult],
            error_mapper=delete_job_error_mapper,
            request_options=request_options,
        )

    def get_job(
        self, app_id: str, branch_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetJobResult, GetJobErrorBody]:
        """Returns a job for a branch of an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch to use for the job.
            job_id: The unique ID for the job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/apps/{appId}/branches/{branchName}/jobs/{jobId}"),
            path_params=[
                param[str]("appId", app_id),
                param[str]("branchName", branch_name),
                param[str]("jobId", job_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetJobResult],
            error_mapper=get_job_error_mapper,
            request_options=request_options,
        )

    def list_jobs(
        self,
        app_id: str,
        branch_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobsResult, ListJobsErrorBody]:
        """Lists the jobs for a branch of an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch to use for the request.
            next_token: A pagination token. Set to null to start listing steps from the start. If a non-null pagination
                token is returned in a result, pass its value in here to list more steps.
            max_results: The maximum number of records to list in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/apps/{appId}/branches/{branchName}/jobs"),
            path_params=[param[str]("appId", app_id), param[str]("branchName", branch_name)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListJobsResult],
            error_mapper=list_jobs_error_mapper,
            request_options=request_options,
        )

    def start_job(
        self,
        app_id: str,
        branch_name: str,
        *,
        body: AppsBranchesJobsRequest | AppsBranchesJobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartJobResult, StartJobErrorBody]:
        """Starts a new job for a branch of an Amplify app.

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
            url_template=self._server.default("/apps/{appId}/branches/{branchName}/jobs"),
            path_params=[param[str]("appId", app_id), param[str]("branchName", branch_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppsBranchesJobsRequest | AppsBranchesJobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartJobResult],
            error_mapper=start_job_error_mapper,
            request_options=request_options,
        )


class AsyncJobsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_job(
        self, app_id: str, branch_name: str, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteJobResult, DeleteJobErrorBody]:
        """Deletes a job for a branch of an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch to use for the job.
            job_id: The unique ID for the job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/apps/{appId}/branches/{branchName}/jobs/{jobId}"),
            path_params=[
                param[str]("appId", app_id),
                param[str]("branchName", branch_name),
                param[str]("jobId", job_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteJobResult],
            error_mapper=delete_job_error_mapper,
            request_options=request_options,
        )

    async def get_job(
        self, app_id: str, branch_name: str, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetJobResult, GetJobErrorBody]:
        """Returns a job for a branch of an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch to use for the job.
            job_id: The unique ID for the job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/apps/{appId}/branches/{branchName}/jobs/{jobId}"),
            path_params=[
                param[str]("appId", app_id),
                param[str]("branchName", branch_name),
                param[str]("jobId", job_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetJobResult],
            error_mapper=get_job_error_mapper,
            request_options=request_options,
        )

    async def list_jobs(
        self,
        app_id: str,
        branch_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobsResult, ListJobsErrorBody]:
        """Lists the jobs for a branch of an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch to use for the request.
            next_token: A pagination token. Set to null to start listing steps from the start. If a non-null pagination
                token is returned in a result, pass its value in here to list more steps.
            max_results: The maximum number of records to list in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/apps/{appId}/branches/{branchName}/jobs"),
            path_params=[param[str]("appId", app_id), param[str]("branchName", branch_name)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListJobsResult],
            error_mapper=list_jobs_error_mapper,
            request_options=request_options,
        )

    async def start_job(
        self,
        app_id: str,
        branch_name: str,
        *,
        body: AppsBranchesJobsRequest | AppsBranchesJobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartJobResult, StartJobErrorBody]:
        """Starts a new job for a branch of an Amplify app.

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
            url_template=self._server.default("/apps/{appId}/branches/{branchName}/jobs"),
            path_params=[param[str]("appId", app_id), param[str]("branchName", branch_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppsBranchesJobsRequest | AppsBranchesJobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartJobResult],
            error_mapper=start_job_error_mapper,
            request_options=request_options,
        )
