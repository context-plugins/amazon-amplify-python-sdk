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
from ..errors.create_backend_environment_error import (
    CreateBackendEnvironmentErrorBody,
    create_backend_environment_error_mapper,
)
from ..errors.delete_backend_environment_error import (
    DeleteBackendEnvironmentErrorBody,
    delete_backend_environment_error_mapper,
)
from ..errors.get_backend_environment_error import GetBackendEnvironmentErrorBody, get_backend_environment_error_mapper
from ..errors.list_backend_environments_error import (
    ListBackendEnvironmentsErrorBody,
    list_backend_environments_error_mapper,
)
from ..models.apps_backendenvironments_request import AppsBackendenvironmentsRequest, AppsBackendenvironmentsRequestDict
from ..models.create_backend_environment_result import CreateBackendEnvironmentResult
from ..models.delete_backend_environment_result import DeleteBackendEnvironmentResult
from ..models.get_backend_environment_result import GetBackendEnvironmentResult
from ..models.list_backend_environments_result import ListBackendEnvironmentsResult
from ..server.server import Server


class Backendenvironments:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BackendenvironmentsWithRawResponse(client, server, auth)

    def create_backend_environment(
        self,
        app_id: str,
        *,
        body: AppsBackendenvironmentsRequest | AppsBackendenvironmentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateBackendEnvironmentResult:
        """Creates a new backend environment for an Amplify app. This API is available only to Amplify Gen 1
        applications where the backend is created using Amplify Studio or the Amplify command line interface (CLI). This
        API isn’t available to Amplify Gen 2 applications. When you deploy an application with Amplify Gen 2, you
        provision the app's backend infrastructure using Typescript code.

        Args:
            app_id: The unique ID for an Amplify app.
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
            self._with_raw_response.create_backend_environment(app_id, body=body, request_options=request_options)
        )

    def delete_backend_environment(
        self, app_id: str, environment_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteBackendEnvironmentResult:
        """Deletes a backend environment for an Amplify app. This API is available only to Amplify Gen 1 applications
        where the backend is created using Amplify Studio or the Amplify command line interface (CLI). This API isn’t
        available to Amplify Gen 2 applications. When you deploy an application with Amplify Gen 2, you provision the
        app's backend infrastructure using Typescript code.

        Args:
            app_id: The unique ID of an Amplify app.
            environment_name: The name of a backend environment of an Amplify app.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException DependentServiceFailureException InternalFailureException NotFoundException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                InternalFailureException | DependentServiceFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_backend_environment(
                app_id, environment_name, request_options=request_options
            ),
        )

    def get_backend_environment(
        self, app_id: str, environment_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetBackendEnvironmentResult:
        """Returns a backend environment for an Amplify app. This API is available only to Amplify Gen 1 applications
        where the backend is created using Amplify Studio or the Amplify command line interface (CLI). This API isn’t
        available to Amplify Gen 2 applications. When you deploy an application with Amplify Gen 2, you provision the
        app's backend infrastructure using Typescript code.

        Args:
            app_id: The unique id for an Amplify app.
            environment_name: The name for the backend environment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalFailureException NotFoundException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_backend_environment(app_id, environment_name, request_options=request_options)
        )

    def list_backend_environments(
        self,
        app_id: str,
        *,
        environment_name: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListBackendEnvironmentsResult:
        """Lists the backend environments for an Amplify app. This API is available only to Amplify Gen 1 applications
        where the backend is created using Amplify Studio or the Amplify command line interface (CLI). This API isn’t
        available to Amplify Gen 2 applications. When you deploy an application with Amplify Gen 2, you provision the
        app's backend infrastructure using Typescript code.

        Args:
            app_id: The unique ID for an Amplify app.
            environment_name: The name of the backend environment
            next_token: A pagination token. Set to null to start listing backend environments from the start. If a
                non-null pagination token is returned in a result, pass its value in here to list more backend
                environments.
            max_results: The maximum number of records to list in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalFailureException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.list_backend_environments(
                app_id,
                environment_name=environment_name,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> BackendenvironmentsWithRawResponse:
        return self._with_raw_response


class AsyncBackendenvironments:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBackendenvironmentsWithRawResponse(client, server, auth)

    async def create_backend_environment(
        self,
        app_id: str,
        *,
        body: AppsBackendenvironmentsRequest | AppsBackendenvironmentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateBackendEnvironmentResult:
        """Creates a new backend environment for an Amplify app. This API is available only to Amplify Gen 1
        applications where the backend is created using Amplify Studio or the Amplify command line interface (CLI). This
        API isn’t available to Amplify Gen 2 applications. When you deploy an application with Amplify Gen 2, you
        provision the app's backend infrastructure using Typescript code.

        Args:
            app_id: The unique ID for an Amplify app.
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
            await self._with_raw_response.create_backend_environment(app_id, body=body, request_options=request_options)
        )

    async def delete_backend_environment(
        self, app_id: str, environment_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteBackendEnvironmentResult:
        """Deletes a backend environment for an Amplify app. This API is available only to Amplify Gen 1 applications
        where the backend is created using Amplify Studio or the Amplify command line interface (CLI). This API isn’t
        available to Amplify Gen 2 applications. When you deploy an application with Amplify Gen 2, you provision the
        app's backend infrastructure using Typescript code.

        Args:
            app_id: The unique ID of an Amplify app.
            environment_name: The name of a backend environment of an Amplify app.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException DependentServiceFailureException InternalFailureException NotFoundException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                InternalFailureException | DependentServiceFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_backend_environment(
                app_id, environment_name, request_options=request_options
            ),
        )

    async def get_backend_environment(
        self, app_id: str, environment_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetBackendEnvironmentResult:
        """Returns a backend environment for an Amplify app. This API is available only to Amplify Gen 1 applications
        where the backend is created using Amplify Studio or the Amplify command line interface (CLI). This API isn’t
        available to Amplify Gen 2 applications. When you deploy an application with Amplify Gen 2, you provision the
        app's backend infrastructure using Typescript code.

        Args:
            app_id: The unique id for an Amplify app.
            environment_name: The name for the backend environment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalFailureException NotFoundException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_backend_environment(
                app_id, environment_name, request_options=request_options
            ),
        )

    async def list_backend_environments(
        self,
        app_id: str,
        *,
        environment_name: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListBackendEnvironmentsResult:
        """Lists the backend environments for an Amplify app. This API is available only to Amplify Gen 1 applications
        where the backend is created using Amplify Studio or the Amplify command line interface (CLI). This API isn’t
        available to Amplify Gen 2 applications. When you deploy an application with Amplify Gen 2, you provision the
        app's backend infrastructure using Typescript code.

        Args:
            app_id: The unique ID for an Amplify app.
            environment_name: The name of the backend environment
            next_token: A pagination token. Set to null to start listing backend environments from the start. If a
                non-null pagination token is returned in a result, pass its value in here to list more backend
                environments.
            max_results: The maximum number of records to list in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalFailureException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_backend_environments(
                app_id,
                environment_name=environment_name,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncBackendenvironmentsWithRawResponse:
        return self._with_raw_response


class BackendenvironmentsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_backend_environment(
        self,
        app_id: str,
        *,
        body: AppsBackendenvironmentsRequest | AppsBackendenvironmentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateBackendEnvironmentResult, CreateBackendEnvironmentErrorBody]:
        """Creates a new backend environment for an Amplify app. This API is available only to Amplify Gen 1
        applications where the backend is created using Amplify Studio or the Amplify command line interface (CLI). This
        API isn’t available to Amplify Gen 2 applications. When you deploy an application with Amplify Gen 2, you
        provision the app's backend infrastructure using Typescript code.

        Args:
            app_id: The unique ID for an Amplify app.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/apps/{appId}/backendenvironments"),
            path_params=[param[str]("appId", app_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppsBackendenvironmentsRequest | AppsBackendenvironmentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateBackendEnvironmentResult],
            error_mapper=create_backend_environment_error_mapper,
            request_options=request_options,
        )

    def delete_backend_environment(
        self, app_id: str, environment_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteBackendEnvironmentResult, DeleteBackendEnvironmentErrorBody]:
        """Deletes a backend environment for an Amplify app. This API is available only to Amplify Gen 1 applications
        where the backend is created using Amplify Studio or the Amplify command line interface (CLI). This API isn’t
        available to Amplify Gen 2 applications. When you deploy an application with Amplify Gen 2, you provision the
        app's backend infrastructure using Typescript code.

        Args:
            app_id: The unique ID of an Amplify app.
            environment_name: The name of a backend environment of an Amplify app.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/apps/{appId}/backendenvironments/{environmentName}"),
            path_params=[param[str]("appId", app_id), param[str]("environmentName", environment_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteBackendEnvironmentResult],
            error_mapper=delete_backend_environment_error_mapper,
            request_options=request_options,
        )

    def get_backend_environment(
        self, app_id: str, environment_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetBackendEnvironmentResult, GetBackendEnvironmentErrorBody]:
        """Returns a backend environment for an Amplify app. This API is available only to Amplify Gen 1 applications
        where the backend is created using Amplify Studio or the Amplify command line interface (CLI). This API isn’t
        available to Amplify Gen 2 applications. When you deploy an application with Amplify Gen 2, you provision the
        app's backend infrastructure using Typescript code.

        Args:
            app_id: The unique id for an Amplify app.
            environment_name: The name for the backend environment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/apps/{appId}/backendenvironments/{environmentName}"),
            path_params=[param[str]("appId", app_id), param[str]("environmentName", environment_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetBackendEnvironmentResult],
            error_mapper=get_backend_environment_error_mapper,
            request_options=request_options,
        )

    def list_backend_environments(
        self,
        app_id: str,
        *,
        environment_name: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBackendEnvironmentsResult, ListBackendEnvironmentsErrorBody]:
        """Lists the backend environments for an Amplify app. This API is available only to Amplify Gen 1 applications
        where the backend is created using Amplify Studio or the Amplify command line interface (CLI). This API isn’t
        available to Amplify Gen 2 applications. When you deploy an application with Amplify Gen 2, you provision the
        app's backend infrastructure using Typescript code.

        Args:
            app_id: The unique ID for an Amplify app.
            environment_name: The name of the backend environment
            next_token: A pagination token. Set to null to start listing backend environments from the start. If a
                non-null pagination token is returned in a result, pass its value in here to list more backend
                environments.
            max_results: The maximum number of records to list in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/apps/{appId}/backendenvironments"),
            path_params=[param[str]("appId", app_id)],
            query_params=[
                param[str | None]("environmentName", environment_name),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListBackendEnvironmentsResult],
            error_mapper=list_backend_environments_error_mapper,
            request_options=request_options,
        )


class AsyncBackendenvironmentsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_backend_environment(
        self,
        app_id: str,
        *,
        body: AppsBackendenvironmentsRequest | AppsBackendenvironmentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateBackendEnvironmentResult, CreateBackendEnvironmentErrorBody]:
        """Creates a new backend environment for an Amplify app. This API is available only to Amplify Gen 1
        applications where the backend is created using Amplify Studio or the Amplify command line interface (CLI). This
        API isn’t available to Amplify Gen 2 applications. When you deploy an application with Amplify Gen 2, you
        provision the app's backend infrastructure using Typescript code.

        Args:
            app_id: The unique ID for an Amplify app.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/apps/{appId}/backendenvironments"),
            path_params=[param[str]("appId", app_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppsBackendenvironmentsRequest | AppsBackendenvironmentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateBackendEnvironmentResult],
            error_mapper=create_backend_environment_error_mapper,
            request_options=request_options,
        )

    async def delete_backend_environment(
        self, app_id: str, environment_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteBackendEnvironmentResult, DeleteBackendEnvironmentErrorBody]:
        """Deletes a backend environment for an Amplify app. This API is available only to Amplify Gen 1 applications
        where the backend is created using Amplify Studio or the Amplify command line interface (CLI). This API isn’t
        available to Amplify Gen 2 applications. When you deploy an application with Amplify Gen 2, you provision the
        app's backend infrastructure using Typescript code.

        Args:
            app_id: The unique ID of an Amplify app.
            environment_name: The name of a backend environment of an Amplify app.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/apps/{appId}/backendenvironments/{environmentName}"),
            path_params=[param[str]("appId", app_id), param[str]("environmentName", environment_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteBackendEnvironmentResult],
            error_mapper=delete_backend_environment_error_mapper,
            request_options=request_options,
        )

    async def get_backend_environment(
        self, app_id: str, environment_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetBackendEnvironmentResult, GetBackendEnvironmentErrorBody]:
        """Returns a backend environment for an Amplify app. This API is available only to Amplify Gen 1 applications
        where the backend is created using Amplify Studio or the Amplify command line interface (CLI). This API isn’t
        available to Amplify Gen 2 applications. When you deploy an application with Amplify Gen 2, you provision the
        app's backend infrastructure using Typescript code.

        Args:
            app_id: The unique id for an Amplify app.
            environment_name: The name for the backend environment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/apps/{appId}/backendenvironments/{environmentName}"),
            path_params=[param[str]("appId", app_id), param[str]("environmentName", environment_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetBackendEnvironmentResult],
            error_mapper=get_backend_environment_error_mapper,
            request_options=request_options,
        )

    async def list_backend_environments(
        self,
        app_id: str,
        *,
        environment_name: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBackendEnvironmentsResult, ListBackendEnvironmentsErrorBody]:
        """Lists the backend environments for an Amplify app. This API is available only to Amplify Gen 1 applications
        where the backend is created using Amplify Studio or the Amplify command line interface (CLI). This API isn’t
        available to Amplify Gen 2 applications. When you deploy an application with Amplify Gen 2, you provision the
        app's backend infrastructure using Typescript code.

        Args:
            app_id: The unique ID for an Amplify app.
            environment_name: The name of the backend environment
            next_token: A pagination token. Set to null to start listing backend environments from the start. If a
                non-null pagination token is returned in a result, pass its value in here to list more backend
                environments.
            max_results: The maximum number of records to list in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/apps/{appId}/backendenvironments"),
            path_params=[param[str]("appId", app_id)],
            query_params=[
                param[str | None]("environmentName", environment_name),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListBackendEnvironmentsResult],
            error_mapper=list_backend_environments_error_mapper,
            request_options=request_options,
        )
