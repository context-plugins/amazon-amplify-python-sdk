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
from ..errors.create_webhook_error import CreateWebhookErrorBody, create_webhook_error_mapper
from ..errors.delete_webhook_error import DeleteWebhookErrorBody, delete_webhook_error_mapper
from ..errors.get_webhook_error import GetWebhookErrorBody, get_webhook_error_mapper
from ..errors.list_webhooks_error import ListWebhooksErrorBody, list_webhooks_error_mapper
from ..errors.update_webhook_error import UpdateWebhookErrorBody, update_webhook_error_mapper
from ..models.apps_webhooks_request import AppsWebhooksRequest, AppsWebhooksRequestDict
from ..models.create_webhook_result import CreateWebhookResult
from ..models.delete_webhook_result import DeleteWebhookResult
from ..models.get_webhook_result import GetWebhookResult
from ..models.list_webhooks_result import ListWebhooksResult
from ..models.update_webhook_result import UpdateWebhookResult
from ..models.webhooks_request import WebhooksRequest, WebhooksRequestDict
from ..server.server import Server


class WebhooksApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = WebhooksApiWithRawResponse(client, server, auth)

    def create_webhook(
        self,
        app_id: str,
        *,
        body: AppsWebhooksRequest | AppsWebhooksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateWebhookResult:
        """Creates a new webhook on an Amplify app.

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
        return unwrap(self._with_raw_response.create_webhook(app_id, body=body, request_options=request_options))

    def delete_webhook(
        self, webhook_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteWebhookResult:
        """Deletes a webhook.

        Args:
            webhook_id: The unique ID for a webhook.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalFailureException LimitExceededException NotFoundException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                LimitExceededException | InternalFailureException | RawError``."""
        return unwrap(self._with_raw_response.delete_webhook(webhook_id, request_options=request_options))

    def get_webhook(self, webhook_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetWebhookResult:
        """Returns the webhook information that corresponds to a specified webhook ID.

        Args:
            webhook_id: The unique ID for a webhook.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalFailureException LimitExceededException NotFoundException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                LimitExceededException | InternalFailureException | RawError``."""
        return unwrap(self._with_raw_response.get_webhook(webhook_id, request_options=request_options))

    def list_webhooks(
        self,
        app_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListWebhooksResult:
        """Returns a list of webhooks for an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            next_token: A pagination token. Set to null to start listing webhooks from the start. If non-null,the
                pagination token is returned in a result. Pass its value in here to list more webhooks.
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
            self._with_raw_response.list_webhooks(
                app_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_webhook(
        self,
        webhook_id: str,
        *,
        body: WebhooksRequest | WebhooksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateWebhookResult:
        """Updates a webhook.

        Args:
            webhook_id: The unique ID for a webhook.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException DependentServiceFailureException InternalFailureException NotFoundException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                InternalFailureException | DependentServiceFailureException | RawError``."""
        return unwrap(self._with_raw_response.update_webhook(webhook_id, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> WebhooksApiWithRawResponse:
        return self._with_raw_response


class AsyncWebhooksApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncWebhooksApiWithRawResponse(client, server, auth)

    async def create_webhook(
        self,
        app_id: str,
        *,
        body: AppsWebhooksRequest | AppsWebhooksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateWebhookResult:
        """Creates a new webhook on an Amplify app.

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
        return unwrap(await self._with_raw_response.create_webhook(app_id, body=body, request_options=request_options))

    async def delete_webhook(
        self, webhook_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteWebhookResult:
        """Deletes a webhook.

        Args:
            webhook_id: The unique ID for a webhook.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalFailureException LimitExceededException NotFoundException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                LimitExceededException | InternalFailureException | RawError``."""
        return unwrap(await self._with_raw_response.delete_webhook(webhook_id, request_options=request_options))

    async def get_webhook(
        self, webhook_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetWebhookResult:
        """Returns the webhook information that corresponds to a specified webhook ID.

        Args:
            webhook_id: The unique ID for a webhook.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalFailureException LimitExceededException NotFoundException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                LimitExceededException | InternalFailureException | RawError``."""
        return unwrap(await self._with_raw_response.get_webhook(webhook_id, request_options=request_options))

    async def list_webhooks(
        self,
        app_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListWebhooksResult:
        """Returns a list of webhooks for an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            next_token: A pagination token. Set to null to start listing webhooks from the start. If non-null,the
                pagination token is returned in a result. Pass its value in here to list more webhooks.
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
            await self._with_raw_response.list_webhooks(
                app_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_webhook(
        self,
        webhook_id: str,
        *,
        body: WebhooksRequest | WebhooksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateWebhookResult:
        """Updates a webhook.

        Args:
            webhook_id: The unique ID for a webhook.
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
            await self._with_raw_response.update_webhook(webhook_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncWebhooksApiWithRawResponse:
        return self._with_raw_response


class WebhooksApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_webhook(
        self,
        app_id: str,
        *,
        body: AppsWebhooksRequest | AppsWebhooksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateWebhookResult, CreateWebhookErrorBody]:
        """Creates a new webhook on an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/apps/{appId}/webhooks"),
            path_params=[param[str]("appId", app_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppsWebhooksRequest | AppsWebhooksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateWebhookResult],
            error_mapper=create_webhook_error_mapper,
            request_options=request_options,
        )

    def delete_webhook(
        self, webhook_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteWebhookResult, DeleteWebhookErrorBody]:
        """Deletes a webhook.

        Args:
            webhook_id: The unique ID for a webhook.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/webhooks/{webhookId}"),
            path_params=[param[str]("webhookId", webhook_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteWebhookResult],
            error_mapper=delete_webhook_error_mapper,
            request_options=request_options,
        )

    def get_webhook(
        self, webhook_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetWebhookResult, GetWebhookErrorBody]:
        """Returns the webhook information that corresponds to a specified webhook ID.

        Args:
            webhook_id: The unique ID for a webhook.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/webhooks/{webhookId}"),
            path_params=[param[str]("webhookId", webhook_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetWebhookResult],
            error_mapper=get_webhook_error_mapper,
            request_options=request_options,
        )

    def list_webhooks(
        self,
        app_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWebhooksResult, ListWebhooksErrorBody]:
        """Returns a list of webhooks for an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            next_token: A pagination token. Set to null to start listing webhooks from the start. If non-null,the
                pagination token is returned in a result. Pass its value in here to list more webhooks.
            max_results: The maximum number of records to list in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/apps/{appId}/webhooks"),
            path_params=[param[str]("appId", app_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListWebhooksResult],
            error_mapper=list_webhooks_error_mapper,
            request_options=request_options,
        )

    def update_webhook(
        self,
        webhook_id: str,
        *,
        body: WebhooksRequest | WebhooksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateWebhookResult, UpdateWebhookErrorBody]:
        """Updates a webhook.

        Args:
            webhook_id: The unique ID for a webhook.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/webhooks/{webhookId}"),
            path_params=[param[str]("webhookId", webhook_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WebhooksRequest | WebhooksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateWebhookResult],
            error_mapper=update_webhook_error_mapper,
            request_options=request_options,
        )


class AsyncWebhooksApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_webhook(
        self,
        app_id: str,
        *,
        body: AppsWebhooksRequest | AppsWebhooksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateWebhookResult, CreateWebhookErrorBody]:
        """Creates a new webhook on an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/apps/{appId}/webhooks"),
            path_params=[param[str]("appId", app_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppsWebhooksRequest | AppsWebhooksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateWebhookResult],
            error_mapper=create_webhook_error_mapper,
            request_options=request_options,
        )

    async def delete_webhook(
        self, webhook_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteWebhookResult, DeleteWebhookErrorBody]:
        """Deletes a webhook.

        Args:
            webhook_id: The unique ID for a webhook.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/webhooks/{webhookId}"),
            path_params=[param[str]("webhookId", webhook_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteWebhookResult],
            error_mapper=delete_webhook_error_mapper,
            request_options=request_options,
        )

    async def get_webhook(
        self, webhook_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetWebhookResult, GetWebhookErrorBody]:
        """Returns the webhook information that corresponds to a specified webhook ID.

        Args:
            webhook_id: The unique ID for a webhook.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/webhooks/{webhookId}"),
            path_params=[param[str]("webhookId", webhook_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetWebhookResult],
            error_mapper=get_webhook_error_mapper,
            request_options=request_options,
        )

    async def list_webhooks(
        self,
        app_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWebhooksResult, ListWebhooksErrorBody]:
        """Returns a list of webhooks for an Amplify app.

        Args:
            app_id: The unique ID for an Amplify app.
            next_token: A pagination token. Set to null to start listing webhooks from the start. If non-null,the
                pagination token is returned in a result. Pass its value in here to list more webhooks.
            max_results: The maximum number of records to list in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/apps/{appId}/webhooks"),
            path_params=[param[str]("appId", app_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListWebhooksResult],
            error_mapper=list_webhooks_error_mapper,
            request_options=request_options,
        )

    async def update_webhook(
        self,
        webhook_id: str,
        *,
        body: WebhooksRequest | WebhooksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateWebhookResult, UpdateWebhookErrorBody]:
        """Updates a webhook.

        Args:
            webhook_id: The unique ID for a webhook.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/webhooks/{webhookId}"),
            path_params=[param[str]("webhookId", webhook_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WebhooksRequest | WebhooksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateWebhookResult],
            error_mapper=update_webhook_error_mapper,
            request_options=request_options,
        )
