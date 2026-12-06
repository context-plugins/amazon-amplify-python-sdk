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
from ..errors.create_branch2_error import CreateBranch2ErrorBody, create_branch2_error_mapper
from ..errors.delete_branch_error import DeleteBranchErrorBody, delete_branch_error_mapper
from ..errors.get_branch_error import GetBranchErrorBody, get_branch_error_mapper
from ..errors.list_branches2_error import ListBranches2ErrorBody, list_branches2_error_mapper
from ..errors.update_branch_error import UpdateBranchErrorBody, update_branch_error_mapper
from ..models.apps_branches_request import AppsBranchesRequest, AppsBranchesRequestDict
from ..models.apps_branches_request_update_branch import (
    AppsBranchesRequestUpdateBranch,
    AppsBranchesRequestUpdateBranchDict,
)
from ..models.create_branch_result import CreateBranchResult
from ..models.delete_branch_result import DeleteBranchResult
from ..models.get_branch_result import GetBranchResult
from ..models.list_branches_result import ListBranchesResult
from ..models.update_branch_result import UpdateBranchResult
from ..server.server import Server


class Branches:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BranchesWithRawResponse(client, server, auth)

    def create_branch2(
        self,
        app_id: str,
        *,
        body: AppsBranchesRequest | AppsBranchesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateBranchResult:
        """Creates a new branch for an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException DependentServiceFailureException InternalFailureException
                LimitExceededException NotFoundException UnauthorizedException ``error`` is ``BadRequestException |
                UnauthorizedException | NotFoundException | LimitExceededException | InternalFailureException |
                DependentServiceFailureException | RawError``."""
        return unwrap(self._with_raw_response.create_branch2(app_id, body=body, request_options=request_options))

    def delete_branch(
        self, app_id: str, branch_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteBranchResult:
        """Deletes a branch for an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException DependentServiceFailureException InternalFailureException NotFoundException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                InternalFailureException | DependentServiceFailureException | RawError``."""
        return unwrap(self._with_raw_response.delete_branch(app_id, branch_name, request_options=request_options))

    def get_branch(
        self, app_id: str, branch_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetBranchResult:
        """Returns a branch for an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalFailureException NotFoundException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(self._with_raw_response.get_branch(app_id, branch_name, request_options=request_options))

    def list_branches2(
        self,
        app_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListBranchesResult:
        """Lists the branches of an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            next_token: A pagination token. Set to null to start listing branches from the start. If a non-null
                pagination token is returned in a result, pass its value in here to list more branches.
            max_results: The maximum number of records to list in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalFailureException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.list_branches2(
                app_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_branch(
        self,
        app_id: str,
        branch_name: str,
        *,
        body: AppsBranchesRequestUpdateBranch | AppsBranchesRequestUpdateBranchDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateBranchResult:
        """Updates a branch for an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException DependentServiceFailureException InternalFailureException NotFoundException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                InternalFailureException | DependentServiceFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.update_branch(app_id, branch_name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> BranchesWithRawResponse:
        return self._with_raw_response


class AsyncBranches:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBranchesWithRawResponse(client, server, auth)

    async def create_branch2(
        self,
        app_id: str,
        *,
        body: AppsBranchesRequest | AppsBranchesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateBranchResult:
        """Creates a new branch for an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException DependentServiceFailureException InternalFailureException
                LimitExceededException NotFoundException UnauthorizedException ``error`` is ``BadRequestException |
                UnauthorizedException | NotFoundException | LimitExceededException | InternalFailureException |
                DependentServiceFailureException | RawError``."""
        return unwrap(await self._with_raw_response.create_branch2(app_id, body=body, request_options=request_options))

    async def delete_branch(
        self, app_id: str, branch_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteBranchResult:
        """Deletes a branch for an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException DependentServiceFailureException InternalFailureException NotFoundException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                InternalFailureException | DependentServiceFailureException | RawError``."""
        return unwrap(await self._with_raw_response.delete_branch(app_id, branch_name, request_options=request_options))

    async def get_branch(
        self, app_id: str, branch_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetBranchResult:
        """Returns a branch for an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalFailureException NotFoundException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(await self._with_raw_response.get_branch(app_id, branch_name, request_options=request_options))

    async def list_branches2(
        self,
        app_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListBranchesResult:
        """Lists the branches of an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            next_token: A pagination token. Set to null to start listing branches from the start. If a non-null
                pagination token is returned in a result, pass its value in here to list more branches.
            max_results: The maximum number of records to list in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalFailureException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_branches2(
                app_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_branch(
        self,
        app_id: str,
        branch_name: str,
        *,
        body: AppsBranchesRequestUpdateBranch | AppsBranchesRequestUpdateBranchDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateBranchResult:
        """Updates a branch for an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException DependentServiceFailureException InternalFailureException NotFoundException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                InternalFailureException | DependentServiceFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_branch(app_id, branch_name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncBranchesWithRawResponse:
        return self._with_raw_response


class BranchesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_branch2(
        self,
        app_id: str,
        *,
        body: AppsBranchesRequest | AppsBranchesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateBranchResult, CreateBranch2ErrorBody]:
        """Creates a new branch for an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/apps/{appId}/branches"),
            path_params=[param[str]("appId", app_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppsBranchesRequest | AppsBranchesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateBranchResult],
            error_mapper=create_branch2_error_mapper,
            request_options=request_options,
        )

    def delete_branch(
        self, app_id: str, branch_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteBranchResult, DeleteBranchErrorBody]:
        """Deletes a branch for an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/apps/{appId}/branches/{branchName}"),
            path_params=[param[str]("appId", app_id), param[str]("branchName", branch_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteBranchResult],
            error_mapper=delete_branch_error_mapper,
            request_options=request_options,
        )

    def get_branch(
        self, app_id: str, branch_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetBranchResult, GetBranchErrorBody]:
        """Returns a branch for an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/apps/{appId}/branches/{branchName}"),
            path_params=[param[str]("appId", app_id), param[str]("branchName", branch_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetBranchResult],
            error_mapper=get_branch_error_mapper,
            request_options=request_options,
        )

    def list_branches2(
        self,
        app_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBranchesResult, ListBranches2ErrorBody]:
        """Lists the branches of an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            next_token: A pagination token. Set to null to start listing branches from the start. If a non-null
                pagination token is returned in a result, pass its value in here to list more branches.
            max_results: The maximum number of records to list in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/apps/{appId}/branches"),
            path_params=[param[str]("appId", app_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListBranchesResult],
            error_mapper=list_branches2_error_mapper,
            request_options=request_options,
        )

    def update_branch(
        self,
        app_id: str,
        branch_name: str,
        *,
        body: AppsBranchesRequestUpdateBranch | AppsBranchesRequestUpdateBranchDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateBranchResult, UpdateBranchErrorBody]:
        """Updates a branch for an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/apps/{appId}/branches/{branchName}"),
            path_params=[param[str]("appId", app_id), param[str]("branchName", branch_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppsBranchesRequestUpdateBranch | AppsBranchesRequestUpdateBranchDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateBranchResult],
            error_mapper=update_branch_error_mapper,
            request_options=request_options,
        )


class AsyncBranchesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_branch2(
        self,
        app_id: str,
        *,
        body: AppsBranchesRequest | AppsBranchesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateBranchResult, CreateBranch2ErrorBody]:
        """Creates a new branch for an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/apps/{appId}/branches"),
            path_params=[param[str]("appId", app_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppsBranchesRequest | AppsBranchesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateBranchResult],
            error_mapper=create_branch2_error_mapper,
            request_options=request_options,
        )

    async def delete_branch(
        self, app_id: str, branch_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteBranchResult, DeleteBranchErrorBody]:
        """Deletes a branch for an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/apps/{appId}/branches/{branchName}"),
            path_params=[param[str]("appId", app_id), param[str]("branchName", branch_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteBranchResult],
            error_mapper=delete_branch_error_mapper,
            request_options=request_options,
        )

    async def get_branch(
        self, app_id: str, branch_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetBranchResult, GetBranchErrorBody]:
        """Returns a branch for an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/apps/{appId}/branches/{branchName}"),
            path_params=[param[str]("appId", app_id), param[str]("branchName", branch_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetBranchResult],
            error_mapper=get_branch_error_mapper,
            request_options=request_options,
        )

    async def list_branches2(
        self,
        app_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBranchesResult, ListBranches2ErrorBody]:
        """Lists the branches of an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            next_token: A pagination token. Set to null to start listing branches from the start. If a non-null
                pagination token is returned in a result, pass its value in here to list more branches.
            max_results: The maximum number of records to list in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/apps/{appId}/branches"),
            path_params=[param[str]("appId", app_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListBranchesResult],
            error_mapper=list_branches2_error_mapper,
            request_options=request_options,
        )

    async def update_branch(
        self,
        app_id: str,
        branch_name: str,
        *,
        body: AppsBranchesRequestUpdateBranch | AppsBranchesRequestUpdateBranchDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateBranchResult, UpdateBranchErrorBody]:
        """Updates a branch for an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            branch_name: The name of the branch.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/apps/{appId}/branches/{branchName}"),
            path_params=[param[str]("appId", app_id), param[str]("branchName", branch_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppsBranchesRequestUpdateBranch | AppsBranchesRequestUpdateBranchDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateBranchResult],
            error_mapper=update_branch_error_mapper,
            request_options=request_options,
        )
