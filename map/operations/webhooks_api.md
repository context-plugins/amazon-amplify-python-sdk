<!-- Generated file — do not edit; regenerated with the SDK. -->

# WebhooksApi — operations

Accessor: `client.webhooks_api` · Source: `amazon_amplify/apis/webhooks_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.webhooks_api.create_webhook

- **Route**: `POST /apps/{appId}/webhooks`
- **Auth**: `sigv4`
- **Signature**: `def create_webhook(app_id: str, *, body: AppsWebhooksRequest | AppsWebhooksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_id`
- **Params**: `app_id` — path `appId` · `body` — JSON body
- **Returns (parsed)**: `CreateWebhookResult`
- **Returns (raw)**: `ApiResult[CreateWebhookResult, CreateWebhookErrorBody]`
- **Error**: `CreateWebhookErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `LimitExceededException` [429] · `InternalFailureException` [500] · `DependentServiceFailureException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AppsWebhooksRequest` | `amazon_amplify/models/apps_webhooks_request.py` |
| `AppsWebhooksRequestDict` | `amazon_amplify/models/apps_webhooks_request.py` |
| `CreateWebhookResult` | `amazon_amplify/models/create_webhook_result.py` |
| `CreateWebhookErrorBody` | `amazon_amplify/errors/create_webhook_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `NotFoundException` | `amazon_amplify/models/not_found_exception.py` |
| `LimitExceededException` | `amazon_amplify/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |
| `DependentServiceFailureException` | `amazon_amplify/models/dependent_service_failure_exception.py` |

### client.webhooks_api.delete_webhook

- **Route**: `DELETE /webhooks/{webhookId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_webhook(webhook_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `webhook_id`
- **Params**: `webhook_id` — path `webhookId`
- **Returns (parsed)**: `DeleteWebhookResult`
- **Returns (raw)**: `ApiResult[DeleteWebhookResult, DeleteWebhookErrorBody]`
- **Error**: `DeleteWebhookErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `LimitExceededException` [429] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteWebhookResult` | `amazon_amplify/models/delete_webhook_result.py` |
| `DeleteWebhookErrorBody` | `amazon_amplify/errors/delete_webhook_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `NotFoundException` | `amazon_amplify/models/not_found_exception.py` |
| `LimitExceededException` | `amazon_amplify/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |

### client.webhooks_api.get_webhook

- **Route**: `GET /webhooks/{webhookId}`
- **Auth**: `sigv4`
- **Signature**: `def get_webhook(webhook_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `webhook_id`
- **Params**: `webhook_id` — path `webhookId`
- **Returns (parsed)**: `GetWebhookResult`
- **Returns (raw)**: `ApiResult[GetWebhookResult, GetWebhookErrorBody]`
- **Error**: `GetWebhookErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `LimitExceededException` [429] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetWebhookResult` | `amazon_amplify/models/get_webhook_result.py` |
| `GetWebhookErrorBody` | `amazon_amplify/errors/get_webhook_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `NotFoundException` | `amazon_amplify/models/not_found_exception.py` |
| `LimitExceededException` | `amazon_amplify/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |

### client.webhooks_api.list_webhooks

- **Route**: `GET /apps/{appId}/webhooks`
- **Auth**: `sigv4`
- **Signature**: `def list_webhooks(app_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_id`
- **Params**: `app_id` — path `appId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListWebhooksResult`
- **Returns (raw)**: `ApiResult[ListWebhooksResult, ListWebhooksErrorBody]`
- **Error**: `ListWebhooksErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `LimitExceededException` [429] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListWebhooksResult` | `amazon_amplify/models/list_webhooks_result.py` |
| `ListWebhooksErrorBody` | `amazon_amplify/errors/list_webhooks_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `LimitExceededException` | `amazon_amplify/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |

### client.webhooks_api.update_webhook

- **Route**: `POST /webhooks/{webhookId}`
- **Auth**: `sigv4`
- **Signature**: `def update_webhook(webhook_id: str, *, body: WebhooksRequest | WebhooksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `webhook_id`
- **Params**: `webhook_id` — path `webhookId` · `body` — JSON body
- **Returns (parsed)**: `UpdateWebhookResult`
- **Returns (raw)**: `ApiResult[UpdateWebhookResult, UpdateWebhookErrorBody]`
- **Error**: `UpdateWebhookErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `InternalFailureException` [500] · `DependentServiceFailureException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WebhooksRequest` | `amazon_amplify/models/webhooks_request.py` |
| `WebhooksRequestDict` | `amazon_amplify/models/webhooks_request.py` |
| `UpdateWebhookResult` | `amazon_amplify/models/update_webhook_result.py` |
| `UpdateWebhookErrorBody` | `amazon_amplify/errors/update_webhook_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `NotFoundException` | `amazon_amplify/models/not_found_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |
| `DependentServiceFailureException` | `amazon_amplify/models/dependent_service_failure_exception.py` |

