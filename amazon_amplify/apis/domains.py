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
from ..errors.create_domain_association2_error import (
    CreateDomainAssociation2ErrorBody,
    create_domain_association2_error_mapper,
)
from ..errors.delete_domain_association_error import (
    DeleteDomainAssociationErrorBody,
    delete_domain_association_error_mapper,
)
from ..errors.get_domain_association_error import GetDomainAssociationErrorBody, get_domain_association_error_mapper
from ..errors.list_domain_associations2_error import (
    ListDomainAssociations2ErrorBody,
    list_domain_associations2_error_mapper,
)
from ..errors.update_domain_association_error import (
    UpdateDomainAssociationErrorBody,
    update_domain_association_error_mapper,
)
from ..models.apps_domains_request import AppsDomainsRequest, AppsDomainsRequestDict
from ..models.apps_domains_request_update_domain_association import (
    AppsDomainsRequestUpdateDomainAssociation,
    AppsDomainsRequestUpdateDomainAssociationDict,
)
from ..models.create_domain_association_result import CreateDomainAssociationResult
from ..models.delete_domain_association_result import DeleteDomainAssociationResult
from ..models.get_domain_association_result import GetDomainAssociationResult
from ..models.list_domain_associations_result import ListDomainAssociationsResult
from ..models.update_domain_association_result import UpdateDomainAssociationResult
from ..server.server import Server


class Domains:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DomainsWithRawResponse(client, server, auth)

    def create_domain_association2(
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
            self._with_raw_response.create_domain_association2(app_id, body=body, request_options=request_options)
        )

    def delete_domain_association(
        self, app_id: str, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteDomainAssociationResult:
        """Deletes a domain association for an Amplify app.

        Args:
            app_id: The unique id for an Amplify app.
            domain_name: The name of the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException DependentServiceFailureException InternalFailureException NotFoundException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                InternalFailureException | DependentServiceFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_domain_association(app_id, domain_name, request_options=request_options)
        )

    def get_domain_association(
        self, app_id: str, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDomainAssociationResult:
        """Returns the domain information for an Amplify app.

        Args:
            app_id: The unique id for an Amplify app.
            domain_name: The name of the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalFailureException NotFoundException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_domain_association(app_id, domain_name, request_options=request_options)
        )

    def list_domain_associations2(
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
            self._with_raw_response.list_domain_associations2(
                app_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_domain_association(
        self,
        app_id: str,
        domain_name: str,
        *,
        body: AppsDomainsRequestUpdateDomainAssociation | AppsDomainsRequestUpdateDomainAssociationDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateDomainAssociationResult:
        """Creates a new domain association for an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            domain_name: The name of the domain.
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
            self._with_raw_response.update_domain_association(
                app_id, domain_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> DomainsWithRawResponse:
        return self._with_raw_response


class AsyncDomains:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDomainsWithRawResponse(client, server, auth)

    async def create_domain_association2(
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
            await self._with_raw_response.create_domain_association2(app_id, body=body, request_options=request_options)
        )

    async def delete_domain_association(
        self, app_id: str, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteDomainAssociationResult:
        """Deletes a domain association for an Amplify app.

        Args:
            app_id: The unique id for an Amplify app.
            domain_name: The name of the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException DependentServiceFailureException InternalFailureException NotFoundException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                InternalFailureException | DependentServiceFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_domain_association(
                app_id, domain_name, request_options=request_options
            ),
        )

    async def get_domain_association(
        self, app_id: str, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDomainAssociationResult:
        """Returns the domain information for an Amplify app.

        Args:
            app_id: The unique id for an Amplify app.
            domain_name: The name of the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalFailureException NotFoundException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_domain_association(app_id, domain_name, request_options=request_options)
        )

    async def list_domain_associations2(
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
            await self._with_raw_response.list_domain_associations2(
                app_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_domain_association(
        self,
        app_id: str,
        domain_name: str,
        *,
        body: AppsDomainsRequestUpdateDomainAssociation | AppsDomainsRequestUpdateDomainAssociationDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateDomainAssociationResult:
        """Creates a new domain association for an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            domain_name: The name of the domain.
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
            await self._with_raw_response.update_domain_association(
                app_id, domain_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDomainsWithRawResponse:
        return self._with_raw_response


class DomainsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_domain_association2(
        self,
        app_id: str,
        *,
        body: AppsDomainsRequest | AppsDomainsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDomainAssociationResult, CreateDomainAssociation2ErrorBody]:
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
            error_mapper=create_domain_association2_error_mapper,
            request_options=request_options,
        )

    def delete_domain_association(
        self, app_id: str, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteDomainAssociationResult, DeleteDomainAssociationErrorBody]:
        """Deletes a domain association for an Amplify app.

        Args:
            app_id: The unique id for an Amplify app.
            domain_name: The name of the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/apps/{appId}/domains/{domainName}"),
            path_params=[param[str]("appId", app_id), param[str]("domainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteDomainAssociationResult],
            error_mapper=delete_domain_association_error_mapper,
            request_options=request_options,
        )

    def get_domain_association(
        self, app_id: str, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDomainAssociationResult, GetDomainAssociationErrorBody]:
        """Returns the domain information for an Amplify app.

        Args:
            app_id: The unique id for an Amplify app.
            domain_name: The name of the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/apps/{appId}/domains/{domainName}"),
            path_params=[param[str]("appId", app_id), param[str]("domainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDomainAssociationResult],
            error_mapper=get_domain_association_error_mapper,
            request_options=request_options,
        )

    def list_domain_associations2(
        self,
        app_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDomainAssociationsResult, ListDomainAssociations2ErrorBody]:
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
            error_mapper=list_domain_associations2_error_mapper,
            request_options=request_options,
        )

    def update_domain_association(
        self,
        app_id: str,
        domain_name: str,
        *,
        body: AppsDomainsRequestUpdateDomainAssociation | AppsDomainsRequestUpdateDomainAssociationDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDomainAssociationResult, UpdateDomainAssociationErrorBody]:
        """Creates a new domain association for an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            domain_name: The name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/apps/{appId}/domains/{domainName}"),
            path_params=[param[str]("appId", app_id), param[str]("domainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AppsDomainsRequestUpdateDomainAssociation | AppsDomainsRequestUpdateDomainAssociationDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateDomainAssociationResult],
            error_mapper=update_domain_association_error_mapper,
            request_options=request_options,
        )


class AsyncDomainsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_domain_association2(
        self,
        app_id: str,
        *,
        body: AppsDomainsRequest | AppsDomainsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDomainAssociationResult, CreateDomainAssociation2ErrorBody]:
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
            error_mapper=create_domain_association2_error_mapper,
            request_options=request_options,
        )

    async def delete_domain_association(
        self, app_id: str, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteDomainAssociationResult, DeleteDomainAssociationErrorBody]:
        """Deletes a domain association for an Amplify app.

        Args:
            app_id: The unique id for an Amplify app.
            domain_name: The name of the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/apps/{appId}/domains/{domainName}"),
            path_params=[param[str]("appId", app_id), param[str]("domainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteDomainAssociationResult],
            error_mapper=delete_domain_association_error_mapper,
            request_options=request_options,
        )

    async def get_domain_association(
        self, app_id: str, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDomainAssociationResult, GetDomainAssociationErrorBody]:
        """Returns the domain information for an Amplify app.

        Args:
            app_id: The unique id for an Amplify app.
            domain_name: The name of the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/apps/{appId}/domains/{domainName}"),
            path_params=[param[str]("appId", app_id), param[str]("domainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDomainAssociationResult],
            error_mapper=get_domain_association_error_mapper,
            request_options=request_options,
        )

    async def list_domain_associations2(
        self,
        app_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDomainAssociationsResult, ListDomainAssociations2ErrorBody]:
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
            error_mapper=list_domain_associations2_error_mapper,
            request_options=request_options,
        )

    async def update_domain_association(
        self,
        app_id: str,
        domain_name: str,
        *,
        body: AppsDomainsRequestUpdateDomainAssociation | AppsDomainsRequestUpdateDomainAssociationDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDomainAssociationResult, UpdateDomainAssociationErrorBody]:
        """Creates a new domain association for an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            domain_name: The name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/apps/{appId}/domains/{domainName}"),
            path_params=[param[str]("appId", app_id), param[str]("domainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AppsDomainsRequestUpdateDomainAssociation | AppsDomainsRequestUpdateDomainAssociationDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateDomainAssociationResult],
            error_mapper=update_domain_association_error_mapper,
            request_options=request_options,
        )
