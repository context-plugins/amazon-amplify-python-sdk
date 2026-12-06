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
from ..errors.create_app_error import CreateAppErrorBody, create_app_error_mapper
from ..errors.create_branch_error import CreateBranchErrorBody, create_branch_error_mapper
from ..errors.create_domain_association_error import (
    CreateDomainAssociationErrorBody,
    create_domain_association_error_mapper,
)
from ..errors.delete_app_error import DeleteAppErrorBody, delete_app_error_mapper
from ..errors.get_app_error import GetAppErrorBody, get_app_error_mapper
from ..errors.list_apps_error import ListAppsErrorBody, list_apps_error_mapper
from ..errors.list_branches_error import ListBranchesErrorBody, list_branches_error_mapper
from ..errors.list_domain_associations_error import (
    ListDomainAssociationsErrorBody,
    list_domain_associations_error_mapper,
)
from ..errors.update_app_error import UpdateAppErrorBody, update_app_error_mapper
from ..models.apps_branches_request import AppsBranchesRequest, AppsBranchesRequestDict
from ..models.apps_domains_request import AppsDomainsRequest, AppsDomainsRequestDict
from ..models.apps_request import AppsRequest, AppsRequestDict
from ..models.apps_request_update_app import AppsRequestUpdateApp, AppsRequestUpdateAppDict
from ..models.create_app_result import CreateAppResult
from ..models.create_branch_result import CreateBranchResult
from ..models.create_domain_association_result import CreateDomainAssociationResult
from ..models.delete_app_result import DeleteAppResult
from ..models.get_app_result import GetAppResult
from ..models.list_apps_result import ListAppsResult
from ..models.list_branches_result import ListBranchesResult
from ..models.list_domain_associations_result import ListDomainAssociationsResult
from ..models.update_app_result import UpdateAppResult
from ..server.server import Server


class Apps:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AppsWithRawResponse(client, server, auth)

    def create_app(
        self, *, body: AppsRequest | AppsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> CreateAppResult:
        """Creates a new Amplify app.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException DependentServiceFailureException InternalFailureException
                LimitExceededException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException
                | LimitExceededException | InternalFailureException | DependentServiceFailureException | RawError``."""
        return unwrap(self._with_raw_response.create_app(body=body, request_options=request_options))

    def create_branch(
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
        return unwrap(self._with_raw_response.create_branch(app_id, body=body, request_options=request_options))

    def create_domain_association(
        self,
        app_id: str,
        *,
        body: AppsDomainsRequest | AppsDomainsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDomainAssociationResult:
        """Creates a new domain association for an Amplify app. This action associates a custom domain with the Amplify
        app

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
        return unwrap(
            self._with_raw_response.create_domain_association(app_id, body=body, request_options=request_options)
        )

    def delete_app(self, app_id: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteAppResult:
        """Deletes an existing Amplify app specified by an app ID.

        Args:
            app_id: The unique ID for an Amplify app.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException DependentServiceFailureException InternalFailureException NotFoundException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                InternalFailureException | DependentServiceFailureException | RawError``."""
        return unwrap(self._with_raw_response.delete_app(app_id, request_options=request_options))

    def get_app(self, app_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetAppResult:
        """Returns an existing Amplify app specified by an app ID.

        Args:
            app_id: The unique ID for an Amplify app.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalFailureException NotFoundException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(self._with_raw_response.get_app(app_id, request_options=request_options))

    def list_apps(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAppsResult:
        """Returns a list of the existing Amplify apps.

        Args:
            next_token: A pagination token. If non-null, the pagination token is returned in a result. Pass its value in
                another request to retrieve more entries.
            max_results: The maximum number of records to list in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalFailureException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.list_apps(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_branches(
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
            self._with_raw_response.list_branches(
                app_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_domain_associations(
        self,
        app_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDomainAssociationsResult:
        """Returns the domain associations for an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            next_token: A pagination token. Set to null to start listing apps from the start. If non-null, a pagination
                token is returned in a result. Pass its value in here to list more projects.
            max_results: The maximum number of records to list in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalFailureException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.list_domain_associations(
                app_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_app(
        self,
        app_id: str,
        *,
        body: AppsRequestUpdateApp | AppsRequestUpdateAppDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateAppResult:
        """Updates an existing Amplify app.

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
        return unwrap(self._with_raw_response.update_app(app_id, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AppsWithRawResponse:
        return self._with_raw_response


class AsyncApps:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAppsWithRawResponse(client, server, auth)

    async def create_app(
        self,
        *,
        body: AppsRequest | AppsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateAppResult:
        """Creates a new Amplify app.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException DependentServiceFailureException InternalFailureException
                LimitExceededException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException
                | LimitExceededException | InternalFailureException | DependentServiceFailureException | RawError``."""
        return unwrap(await self._with_raw_response.create_app(body=body, request_options=request_options))

    async def create_branch(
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
        return unwrap(await self._with_raw_response.create_branch(app_id, body=body, request_options=request_options))

    async def create_domain_association(
        self,
        app_id: str,
        *,
        body: AppsDomainsRequest | AppsDomainsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDomainAssociationResult:
        """Creates a new domain association for an Amplify app. This action associates a custom domain with the Amplify
        app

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
        return unwrap(
            await self._with_raw_response.create_domain_association(app_id, body=body, request_options=request_options)
        )

    async def delete_app(
        self, app_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteAppResult:
        """Deletes an existing Amplify app specified by an app ID.

        Args:
            app_id: The unique ID for an Amplify app.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException DependentServiceFailureException InternalFailureException NotFoundException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                InternalFailureException | DependentServiceFailureException | RawError``."""
        return unwrap(await self._with_raw_response.delete_app(app_id, request_options=request_options))

    async def get_app(self, app_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> GetAppResult:
        """Returns an existing Amplify app specified by an app ID.

        Args:
            app_id: The unique ID for an Amplify app.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalFailureException NotFoundException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(await self._with_raw_response.get_app(app_id, request_options=request_options))

    async def list_apps(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAppsResult:
        """Returns a list of the existing Amplify apps.

        Args:
            next_token: A pagination token. If non-null, the pagination token is returned in a result. Pass its value in
                another request to retrieve more entries.
            max_results: The maximum number of records to list in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalFailureException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_apps(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_branches(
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
            await self._with_raw_response.list_branches(
                app_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_domain_associations(
        self,
        app_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDomainAssociationsResult:
        """Returns the domain associations for an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            next_token: A pagination token. Set to null to start listing apps from the start. If non-null, a pagination
                token is returned in a result. Pass its value in here to list more projects.
            max_results: The maximum number of records to list in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalFailureException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_domain_associations(
                app_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_app(
        self,
        app_id: str,
        *,
        body: AppsRequestUpdateApp | AppsRequestUpdateAppDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateAppResult:
        """Updates an existing Amplify app.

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
        return unwrap(await self._with_raw_response.update_app(app_id, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAppsWithRawResponse:
        return self._with_raw_response


class AppsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_app(
        self, *, body: AppsRequest | AppsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CreateAppResult, CreateAppErrorBody]:
        """Creates a new Amplify app.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/apps"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppsRequest | AppsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateAppResult],
            error_mapper=create_app_error_mapper,
            request_options=request_options,
        )

    def create_branch(
        self,
        app_id: str,
        *,
        body: AppsBranchesRequest | AppsBranchesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateBranchResult, CreateBranchErrorBody]:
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
            error_mapper=create_branch_error_mapper,
            request_options=request_options,
        )

    def create_domain_association(
        self,
        app_id: str,
        *,
        body: AppsDomainsRequest | AppsDomainsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDomainAssociationResult, CreateDomainAssociationErrorBody]:
        """Creates a new domain association for an Amplify app. This action associates a custom domain with the Amplify
        app

        Args:
            app_id: The unique ID for an Amplify app.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/apps/{appId}/domains"),
            path_params=[param[str]("appId", app_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppsDomainsRequest | AppsDomainsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDomainAssociationResult],
            error_mapper=create_domain_association_error_mapper,
            request_options=request_options,
        )

    def delete_app(
        self, app_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteAppResult, DeleteAppErrorBody]:
        """Deletes an existing Amplify app specified by an app ID.

        Args:
            app_id: The unique ID for an Amplify app.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/apps/{appId}"),
            path_params=[param[str]("appId", app_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteAppResult],
            error_mapper=delete_app_error_mapper,
            request_options=request_options,
        )

    def get_app(
        self, app_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetAppResult, GetAppErrorBody]:
        """Returns an existing Amplify app specified by an app ID.

        Args:
            app_id: The unique ID for an Amplify app.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/apps/{appId}"),
            path_params=[param[str]("appId", app_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAppResult],
            error_mapper=get_app_error_mapper,
            request_options=request_options,
        )

    def list_apps(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAppsResult, ListAppsErrorBody]:
        """Returns a list of the existing Amplify apps.

        Args:
            next_token: A pagination token. If non-null, the pagination token is returned in a result. Pass its value in
                another request to retrieve more entries.
            max_results: The maximum number of records to list in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/apps"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAppsResult],
            error_mapper=list_apps_error_mapper,
            request_options=request_options,
        )

    def list_branches(
        self,
        app_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBranchesResult, ListBranchesErrorBody]:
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
            error_mapper=list_branches_error_mapper,
            request_options=request_options,
        )

    def list_domain_associations(
        self,
        app_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDomainAssociationsResult, ListDomainAssociationsErrorBody]:
        """Returns the domain associations for an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            next_token: A pagination token. Set to null to start listing apps from the start. If non-null, a pagination
                token is returned in a result. Pass its value in here to list more projects.
            max_results: The maximum number of records to list in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/apps/{appId}/domains"),
            path_params=[param[str]("appId", app_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDomainAssociationsResult],
            error_mapper=list_domain_associations_error_mapper,
            request_options=request_options,
        )

    def update_app(
        self,
        app_id: str,
        *,
        body: AppsRequestUpdateApp | AppsRequestUpdateAppDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAppResult, UpdateAppErrorBody]:
        """Updates an existing Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/apps/{appId}"),
            path_params=[param[str]("appId", app_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppsRequestUpdateApp | AppsRequestUpdateAppDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateAppResult],
            error_mapper=update_app_error_mapper,
            request_options=request_options,
        )


class AsyncAppsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_app(
        self,
        *,
        body: AppsRequest | AppsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAppResult, CreateAppErrorBody]:
        """Creates a new Amplify app.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/apps"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppsRequest | AppsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateAppResult],
            error_mapper=create_app_error_mapper,
            request_options=request_options,
        )

    async def create_branch(
        self,
        app_id: str,
        *,
        body: AppsBranchesRequest | AppsBranchesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateBranchResult, CreateBranchErrorBody]:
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
            error_mapper=create_branch_error_mapper,
            request_options=request_options,
        )

    async def create_domain_association(
        self,
        app_id: str,
        *,
        body: AppsDomainsRequest | AppsDomainsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDomainAssociationResult, CreateDomainAssociationErrorBody]:
        """Creates a new domain association for an Amplify app. This action associates a custom domain with the Amplify
        app

        Args:
            app_id: The unique ID for an Amplify app.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/apps/{appId}/domains"),
            path_params=[param[str]("appId", app_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppsDomainsRequest | AppsDomainsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDomainAssociationResult],
            error_mapper=create_domain_association_error_mapper,
            request_options=request_options,
        )

    async def delete_app(
        self, app_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteAppResult, DeleteAppErrorBody]:
        """Deletes an existing Amplify app specified by an app ID.

        Args:
            app_id: The unique ID for an Amplify app.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/apps/{appId}"),
            path_params=[param[str]("appId", app_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteAppResult],
            error_mapper=delete_app_error_mapper,
            request_options=request_options,
        )

    async def get_app(
        self, app_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetAppResult, GetAppErrorBody]:
        """Returns an existing Amplify app specified by an app ID.

        Args:
            app_id: The unique ID for an Amplify app.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/apps/{appId}"),
            path_params=[param[str]("appId", app_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAppResult],
            error_mapper=get_app_error_mapper,
            request_options=request_options,
        )

    async def list_apps(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAppsResult, ListAppsErrorBody]:
        """Returns a list of the existing Amplify apps.

        Args:
            next_token: A pagination token. If non-null, the pagination token is returned in a result. Pass its value in
                another request to retrieve more entries.
            max_results: The maximum number of records to list in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/apps"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAppsResult],
            error_mapper=list_apps_error_mapper,
            request_options=request_options,
        )

    async def list_branches(
        self,
        app_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBranchesResult, ListBranchesErrorBody]:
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
            error_mapper=list_branches_error_mapper,
            request_options=request_options,
        )

    async def list_domain_associations(
        self,
        app_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDomainAssociationsResult, ListDomainAssociationsErrorBody]:
        """Returns the domain associations for an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            next_token: A pagination token. Set to null to start listing apps from the start. If non-null, a pagination
                token is returned in a result. Pass its value in here to list more projects.
            max_results: The maximum number of records to list in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/apps/{appId}/domains"),
            path_params=[param[str]("appId", app_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDomainAssociationsResult],
            error_mapper=list_domain_associations_error_mapper,
            request_options=request_options,
        )

    async def update_app(
        self,
        app_id: str,
        *,
        body: AppsRequestUpdateApp | AppsRequestUpdateAppDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAppResult, UpdateAppErrorBody]:
        """Updates an existing Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/apps/{appId}"),
            path_params=[param[str]("appId", app_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppsRequestUpdateApp | AppsRequestUpdateAppDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateAppResult],
            error_mapper=update_app_error_mapper,
            request_options=request_options,
        )
