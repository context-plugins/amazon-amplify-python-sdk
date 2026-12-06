# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonAmplifyClient](amazon_amplify/client.py)

## Apps

> Source: [Apps](amazon_amplify/apis/apps.py)

<details>
<summary><code>def create_app(*, body: AppsRequest | AppsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateAppResult, CreateAppErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new Amplify app.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.apps.with_raw_response.create_app()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateAppResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAppErrorBody
```

**Async**

```python
result = await async_client.apps.with_raw_response.create_app()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateAppResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAppErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AppsRequest](amazon_amplify/models/apps_request.py) \| [AppsRequestDict](amazon_amplify/models/apps_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[CreateAppResult](amazon_amplify/models/create_app_result.py), [CreateAppErrorBody](amazon_amplify/errors/create_app_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateAppResult](amazon_amplify/models/create_app_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateAppErrorBody](amazon_amplify/errors/create_app_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 429 | <code>[LimitExceededException](amazon_amplify/models/limit_exceeded_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| 503 | <code>[DependentServiceFailureException](amazon_amplify/models/dependent_service_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_branch(app_id: str, *, body: AppsBranchesRequest | AppsBranchesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateBranchResult, CreateBranchErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new branch for an Amplify app.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.apps.with_raw_response.create_branch("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateBranchResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBranchErrorBody
```

**Async**

```python
result = await async_client.apps.with_raw_response.create_branch("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateBranchResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBranchErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_id</code> | <code>str</code> | The unique ID for an Amplify app. |
| <code>body</code> | <code>[AppsBranchesRequest](amazon_amplify/models/apps_branches_request.py) \| [AppsBranchesRequestDict](amazon_amplify/models/apps_branches_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[CreateBranchResult](amazon_amplify/models/create_branch_result.py), [CreateBranchErrorBody](amazon_amplify/errors/create_branch_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateBranchResult](amazon_amplify/models/create_branch_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateBranchErrorBody](amazon_amplify/errors/create_branch_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_amplify/models/not_found_exception.py)</code> |
| 429 | <code>[LimitExceededException](amazon_amplify/models/limit_exceeded_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| 503 | <code>[DependentServiceFailureException](amazon_amplify/models/dependent_service_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_domain_association(app_id: str, *, body: AppsDomainsRequest | AppsDomainsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateDomainAssociationResult, CreateDomainAssociationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new domain association for an Amplify app. This action associates a custom domain with the Amplify app

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.apps.with_raw_response.create_domain_association("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDomainAssociationResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDomainAssociationErrorBody
```

**Async**

```python
result = await async_client.apps.with_raw_response.create_domain_association("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDomainAssociationResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDomainAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_id</code> | <code>str</code> | The unique ID for an Amplify app. |
| <code>body</code> | <code>[AppsDomainsRequest](amazon_amplify/models/apps_domains_request.py) \| [AppsDomainsRequestDict](amazon_amplify/models/apps_domains_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[CreateDomainAssociationResult](amazon_amplify/models/create_domain_association_result.py), [CreateDomainAssociationErrorBody](amazon_amplify/errors/create_domain_association_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateDomainAssociationResult](amazon_amplify/models/create_domain_association_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateDomainAssociationErrorBody](amazon_amplify/errors/create_domain_association_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_amplify/models/not_found_exception.py)</code> |
| 429 | <code>[LimitExceededException](amazon_amplify/models/limit_exceeded_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| 503 | <code>[DependentServiceFailureException](amazon_amplify/models/dependent_service_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_app(app_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteAppResult, DeleteAppErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an existing Amplify app specified by an app ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.apps.with_raw_response.delete_app("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteAppResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAppErrorBody
```

**Async**

```python
result = await async_client.apps.with_raw_response.delete_app("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteAppResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAppErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_id</code> | <code>str</code> | The unique ID for an Amplify app. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[DeleteAppResult](amazon_amplify/models/delete_app_result.py), [DeleteAppErrorBody](amazon_amplify/errors/delete_app_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteAppResult](amazon_amplify/models/delete_app_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteAppErrorBody](amazon_amplify/errors/delete_app_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_amplify/models/not_found_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| 503 | <code>[DependentServiceFailureException](amazon_amplify/models/dependent_service_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_app(app_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetAppResult, GetAppErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns an existing Amplify app specified by an app ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.apps.with_raw_response.get_app("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAppResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAppErrorBody
```

**Async**

```python
result = await async_client.apps.with_raw_response.get_app("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAppResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAppErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_id</code> | <code>str</code> | The unique ID for an Amplify app. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[GetAppResult](amazon_amplify/models/get_app_result.py), [GetAppErrorBody](amazon_amplify/errors/get_app_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetAppResult](amazon_amplify/models/get_app_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetAppErrorBody](amazon_amplify/errors/get_app_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_amplify/models/not_found_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_apps(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAppsResult, ListAppsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of the existing Amplify apps.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.apps.with_raw_response.list_apps()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAppsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAppsErrorBody
```

**Async**

```python
result = await async_client.apps.with_raw_response.list_apps()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAppsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAppsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | A pagination token. If non-null, the pagination token is returned in a result. Pass its value in another request to retrieve more entries.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of records to list in a single response.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[ListAppsResult](amazon_amplify/models/list_apps_result.py), [ListAppsErrorBody](amazon_amplify/errors/list_apps_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAppsResult](amazon_amplify/models/list_apps_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAppsErrorBody](amazon_amplify/errors/list_apps_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_branches(app_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListBranchesResult, ListBranchesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the branches of an Amplify app.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.apps.with_raw_response.list_branches("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListBranchesResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBranchesErrorBody
```

**Async**

```python
result = await async_client.apps.with_raw_response.list_branches("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListBranchesResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBranchesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_id</code> | <code>str</code> | The unique ID for an Amplify app. |
| <code>next_token</code> | <code>str \| None</code> | A pagination token. Set to null to start listing branches from the start. If a non-null pagination token is returned in a result, pass its value in here to list more branches.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of records to list in a single response.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[ListBranchesResult](amazon_amplify/models/list_branches_result.py), [ListBranchesErrorBody](amazon_amplify/errors/list_branches_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListBranchesResult](amazon_amplify/models/list_branches_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListBranchesErrorBody](amazon_amplify/errors/list_branches_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_domain_associations(app_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDomainAssociationsResult, ListDomainAssociationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the domain associations for an Amplify app.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.apps.with_raw_response.list_domain_associations("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDomainAssociationsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDomainAssociationsErrorBody
```

**Async**

```python
result = await async_client.apps.with_raw_response.list_domain_associations("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDomainAssociationsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDomainAssociationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_id</code> | <code>str</code> | The unique ID for an Amplify app. |
| <code>next_token</code> | <code>str \| None</code> | A pagination token. Set to null to start listing apps from the start. If non-null, a pagination token is returned in a result. Pass its value in here to list more projects.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of records to list in a single response.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[ListDomainAssociationsResult](amazon_amplify/models/list_domain_associations_result.py), [ListDomainAssociationsErrorBody](amazon_amplify/errors/list_domain_associations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDomainAssociationsResult](amazon_amplify/models/list_domain_associations_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDomainAssociationsErrorBody](amazon_amplify/errors/list_domain_associations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_app(app_id: str, *, body: AppsRequestUpdateApp | AppsRequestUpdateAppDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateAppResult, UpdateAppErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing Amplify app.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.apps.with_raw_response.update_app("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateAppResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAppErrorBody
```

**Async**

```python
result = await async_client.apps.with_raw_response.update_app("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateAppResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAppErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_id</code> | <code>str</code> | The unique ID for an Amplify app. |
| <code>body</code> | <code>[AppsRequestUpdateApp](amazon_amplify/models/apps_request_update_app.py) \| [AppsRequestUpdateAppDict](amazon_amplify/models/apps_request_update_app.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[UpdateAppResult](amazon_amplify/models/update_app_result.py), [UpdateAppErrorBody](amazon_amplify/errors/update_app_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateAppResult](amazon_amplify/models/update_app_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateAppErrorBody](amazon_amplify/errors/update_app_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_amplify/models/not_found_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Backendenvironments

> Source: [Backendenvironments](amazon_amplify/apis/backendenvironments.py)

<details>
<summary><code>def create_backend_environment(app_id: str, *, body: AppsBackendenvironmentsRequest | AppsBackendenvironmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateBackendEnvironmentResult, CreateBackendEnvironmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new backend environment for an Amplify app. This API is available only to Amplify Gen 1 applications where the backend is created using Amplify Studio or the Amplify command line interface (CLI). This API isn’t available to Amplify Gen 2 applications. When you deploy an application with Amplify Gen 2, you provision the app's backend infrastructure using Typescript code.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.backendenvironments.with_raw_response.create_backend_environment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateBackendEnvironmentResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBackendEnvironmentErrorBody
```

**Async**

```python
result = await async_client.backendenvironments.with_raw_response.create_backend_environment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateBackendEnvironmentResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBackendEnvironmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_id</code> | <code>str</code> | The unique ID for an Amplify app. |
| <code>body</code> | <code>[AppsBackendenvironmentsRequest](amazon_amplify/models/apps_backendenvironments_request.py) \| [AppsBackendenvironmentsRequestDict](amazon_amplify/models/apps_backendenvironments_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[CreateBackendEnvironmentResult](amazon_amplify/models/create_backend_environment_result.py), [CreateBackendEnvironmentErrorBody](amazon_amplify/errors/create_backend_environment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateBackendEnvironmentResult](amazon_amplify/models/create_backend_environment_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateBackendEnvironmentErrorBody](amazon_amplify/errors/create_backend_environment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_amplify/models/not_found_exception.py)</code> |
| 429 | <code>[LimitExceededException](amazon_amplify/models/limit_exceeded_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_backend_environment(app_id: str, environment_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteBackendEnvironmentResult, DeleteBackendEnvironmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a backend environment for an Amplify app. This API is available only to Amplify Gen 1 applications where the backend is created using Amplify Studio or the Amplify command line interface (CLI). This API isn’t available to Amplify Gen 2 applications. When you deploy an application with Amplify Gen 2, you provision the app's backend infrastructure using Typescript code.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.backendenvironments.with_raw_response.delete_backend_environment(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteBackendEnvironmentResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBackendEnvironmentErrorBody
```

**Async**

```python
result = await async_client.backendenvironments.with_raw_response.delete_backend_environment(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteBackendEnvironmentResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBackendEnvironmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_id</code> | <code>str</code> | The unique ID of an Amplify app. |
| <code>environment_name</code> | <code>str</code> | The name of a backend environment of an Amplify app. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[DeleteBackendEnvironmentResult](amazon_amplify/models/delete_backend_environment_result.py), [DeleteBackendEnvironmentErrorBody](amazon_amplify/errors/delete_backend_environment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteBackendEnvironmentResult](amazon_amplify/models/delete_backend_environment_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteBackendEnvironmentErrorBody](amazon_amplify/errors/delete_backend_environment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_amplify/models/not_found_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| 503 | <code>[DependentServiceFailureException](amazon_amplify/models/dependent_service_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_backend_environment(app_id: str, environment_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetBackendEnvironmentResult, GetBackendEnvironmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a backend environment for an Amplify app. This API is available only to Amplify Gen 1 applications where the backend is created using Amplify Studio or the Amplify command line interface (CLI). This API isn’t available to Amplify Gen 2 applications. When you deploy an application with Amplify Gen 2, you provision the app's backend infrastructure using Typescript code.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.backendenvironments.with_raw_response.get_backend_environment(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetBackendEnvironmentResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBackendEnvironmentErrorBody
```

**Async**

```python
result = await async_client.backendenvironments.with_raw_response.get_backend_environment(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetBackendEnvironmentResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBackendEnvironmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_id</code> | <code>str</code> | The unique id for an Amplify app. |
| <code>environment_name</code> | <code>str</code> | The name for the backend environment. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[GetBackendEnvironmentResult](amazon_amplify/models/get_backend_environment_result.py), [GetBackendEnvironmentErrorBody](amazon_amplify/errors/get_backend_environment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetBackendEnvironmentResult](amazon_amplify/models/get_backend_environment_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetBackendEnvironmentErrorBody](amazon_amplify/errors/get_backend_environment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_amplify/models/not_found_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_backend_environments(app_id: str, *, environment_name: str | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListBackendEnvironmentsResult, ListBackendEnvironmentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the backend environments for an Amplify app. This API is available only to Amplify Gen 1 applications where the backend is created using Amplify Studio or the Amplify command line interface (CLI). This API isn’t available to Amplify Gen 2 applications. When you deploy an application with Amplify Gen 2, you provision the app's backend infrastructure using Typescript code.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.backendenvironments.with_raw_response.list_backend_environments("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListBackendEnvironmentsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBackendEnvironmentsErrorBody
```

**Async**

```python
result = await async_client.backendenvironments.with_raw_response.list_backend_environments("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListBackendEnvironmentsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBackendEnvironmentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_id</code> | <code>str</code> | The unique ID for an Amplify app. |
| <code>environment_name</code> | <code>str \| None</code> | The name of the backend environment<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | A pagination token. Set to null to start listing backend environments from the start. If a non-null pagination token is returned in a result, pass its value in here to list more backend environments.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of records to list in a single response.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[ListBackendEnvironmentsResult](amazon_amplify/models/list_backend_environments_result.py), [ListBackendEnvironmentsErrorBody](amazon_amplify/errors/list_backend_environments_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListBackendEnvironmentsResult](amazon_amplify/models/list_backend_environments_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListBackendEnvironmentsErrorBody](amazon_amplify/errors/list_backend_environments_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Branches

> Source: [Branches](amazon_amplify/apis/branches.py)

<details>
<summary><code>def create_branch2(app_id: str, *, body: AppsBranchesRequest | AppsBranchesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateBranchResult, CreateBranch2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new branch for an Amplify app.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.branches.with_raw_response.create_branch2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateBranchResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBranch2ErrorBody
```

**Async**

```python
result = await async_client.branches.with_raw_response.create_branch2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateBranchResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBranch2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_id</code> | <code>str</code> | The unique ID for an Amplify app. |
| <code>body</code> | <code>[AppsBranchesRequest](amazon_amplify/models/apps_branches_request.py) \| [AppsBranchesRequestDict](amazon_amplify/models/apps_branches_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[CreateBranchResult](amazon_amplify/models/create_branch_result.py), [CreateBranch2ErrorBody](amazon_amplify/errors/create_branch2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateBranchResult](amazon_amplify/models/create_branch_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateBranch2ErrorBody](amazon_amplify/errors/create_branch2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_amplify/models/not_found_exception.py)</code> |
| 429 | <code>[LimitExceededException](amazon_amplify/models/limit_exceeded_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| 503 | <code>[DependentServiceFailureException](amazon_amplify/models/dependent_service_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_branch(app_id: str, branch_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteBranchResult, DeleteBranchErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a branch for an Amplify app.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.branches.with_raw_response.delete_branch("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteBranchResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBranchErrorBody
```

**Async**

```python
result = await async_client.branches.with_raw_response.delete_branch("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteBranchResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBranchErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_id</code> | <code>str</code> | The unique ID for an Amplify app. |
| <code>branch_name</code> | <code>str</code> | The name of the branch. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[DeleteBranchResult](amazon_amplify/models/delete_branch_result.py), [DeleteBranchErrorBody](amazon_amplify/errors/delete_branch_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteBranchResult](amazon_amplify/models/delete_branch_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteBranchErrorBody](amazon_amplify/errors/delete_branch_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_amplify/models/not_found_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| 503 | <code>[DependentServiceFailureException](amazon_amplify/models/dependent_service_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_branch(app_id: str, branch_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetBranchResult, GetBranchErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a branch for an Amplify app.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.branches.with_raw_response.get_branch("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetBranchResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBranchErrorBody
```

**Async**

```python
result = await async_client.branches.with_raw_response.get_branch("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetBranchResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBranchErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_id</code> | <code>str</code> | The unique ID for an Amplify app. |
| <code>branch_name</code> | <code>str</code> | The name of the branch. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[GetBranchResult](amazon_amplify/models/get_branch_result.py), [GetBranchErrorBody](amazon_amplify/errors/get_branch_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetBranchResult](amazon_amplify/models/get_branch_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetBranchErrorBody](amazon_amplify/errors/get_branch_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_amplify/models/not_found_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_branches2(app_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListBranchesResult, ListBranches2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the branches of an Amplify app.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.branches.with_raw_response.list_branches2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListBranchesResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBranches2ErrorBody
```

**Async**

```python
result = await async_client.branches.with_raw_response.list_branches2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListBranchesResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBranches2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_id</code> | <code>str</code> | The unique ID for an Amplify app. |
| <code>next_token</code> | <code>str \| None</code> | A pagination token. Set to null to start listing branches from the start. If a non-null pagination token is returned in a result, pass its value in here to list more branches.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of records to list in a single response.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[ListBranchesResult](amazon_amplify/models/list_branches_result.py), [ListBranches2ErrorBody](amazon_amplify/errors/list_branches2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListBranchesResult](amazon_amplify/models/list_branches_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListBranches2ErrorBody](amazon_amplify/errors/list_branches2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_branch(app_id: str, branch_name: str, *, body: AppsBranchesRequestUpdateBranch | AppsBranchesRequestUpdateBranchDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateBranchResult, UpdateBranchErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a branch for an Amplify app.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.branches.with_raw_response.update_branch("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateBranchResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateBranchErrorBody
```

**Async**

```python
result = await async_client.branches.with_raw_response.update_branch("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateBranchResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateBranchErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_id</code> | <code>str</code> | The unique ID for an Amplify app. |
| <code>branch_name</code> | <code>str</code> | The name of the branch. |
| <code>body</code> | <code>[AppsBranchesRequestUpdateBranch](amazon_amplify/models/apps_branches_request_update_branch.py) \| [AppsBranchesRequestUpdateBranchDict](amazon_amplify/models/apps_branches_request_update_branch.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[UpdateBranchResult](amazon_amplify/models/update_branch_result.py), [UpdateBranchErrorBody](amazon_amplify/errors/update_branch_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateBranchResult](amazon_amplify/models/update_branch_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateBranchErrorBody](amazon_amplify/errors/update_branch_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_amplify/models/not_found_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| 503 | <code>[DependentServiceFailureException](amazon_amplify/models/dependent_service_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Domains

> Source: [Domains](amazon_amplify/apis/domains.py)

<details>
<summary><code>def create_domain_association2(app_id: str, *, body: AppsDomainsRequest | AppsDomainsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateDomainAssociationResult, CreateDomainAssociation2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new domain association for an Amplify app. This action associates a custom domain with the Amplify app

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domains.with_raw_response.create_domain_association2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDomainAssociationResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDomainAssociation2ErrorBody
```

**Async**

```python
result = await async_client.domains.with_raw_response.create_domain_association2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDomainAssociationResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDomainAssociation2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_id</code> | <code>str</code> | The unique ID for an Amplify app. |
| <code>body</code> | <code>[AppsDomainsRequest](amazon_amplify/models/apps_domains_request.py) \| [AppsDomainsRequestDict](amazon_amplify/models/apps_domains_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[CreateDomainAssociationResult](amazon_amplify/models/create_domain_association_result.py), [CreateDomainAssociation2ErrorBody](amazon_amplify/errors/create_domain_association2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateDomainAssociationResult](amazon_amplify/models/create_domain_association_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateDomainAssociation2ErrorBody](amazon_amplify/errors/create_domain_association2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_amplify/models/not_found_exception.py)</code> |
| 429 | <code>[LimitExceededException](amazon_amplify/models/limit_exceeded_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| 503 | <code>[DependentServiceFailureException](amazon_amplify/models/dependent_service_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_domain_association(app_id: str, domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteDomainAssociationResult, DeleteDomainAssociationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a domain association for an Amplify app.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domains.with_raw_response.delete_domain_association("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteDomainAssociationResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDomainAssociationErrorBody
```

**Async**

```python
result = await async_client.domains.with_raw_response.delete_domain_association(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteDomainAssociationResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDomainAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_id</code> | <code>str</code> | The unique id for an Amplify app. |
| <code>domain_name</code> | <code>str</code> | The name of the domain. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[DeleteDomainAssociationResult](amazon_amplify/models/delete_domain_association_result.py), [DeleteDomainAssociationErrorBody](amazon_amplify/errors/delete_domain_association_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteDomainAssociationResult](amazon_amplify/models/delete_domain_association_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteDomainAssociationErrorBody](amazon_amplify/errors/delete_domain_association_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_amplify/models/not_found_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| 503 | <code>[DependentServiceFailureException](amazon_amplify/models/dependent_service_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_domain_association(app_id: str, domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDomainAssociationResult, GetDomainAssociationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the domain information for an Amplify app.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domains.with_raw_response.get_domain_association("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDomainAssociationResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDomainAssociationErrorBody
```

**Async**

```python
result = await async_client.domains.with_raw_response.get_domain_association(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDomainAssociationResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDomainAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_id</code> | <code>str</code> | The unique id for an Amplify app. |
| <code>domain_name</code> | <code>str</code> | The name of the domain. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[GetDomainAssociationResult](amazon_amplify/models/get_domain_association_result.py), [GetDomainAssociationErrorBody](amazon_amplify/errors/get_domain_association_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDomainAssociationResult](amazon_amplify/models/get_domain_association_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDomainAssociationErrorBody](amazon_amplify/errors/get_domain_association_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_amplify/models/not_found_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_domain_associations2(app_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDomainAssociationsResult, ListDomainAssociations2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the domain associations for an Amplify app.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domains.with_raw_response.list_domain_associations2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDomainAssociationsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDomainAssociations2ErrorBody
```

**Async**

```python
result = await async_client.domains.with_raw_response.list_domain_associations2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDomainAssociationsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDomainAssociations2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_id</code> | <code>str</code> | The unique ID for an Amplify app. |
| <code>next_token</code> | <code>str \| None</code> | A pagination token. Set to null to start listing apps from the start. If non-null, a pagination token is returned in a result. Pass its value in here to list more projects.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of records to list in a single response.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[ListDomainAssociationsResult](amazon_amplify/models/list_domain_associations_result.py), [ListDomainAssociations2ErrorBody](amazon_amplify/errors/list_domain_associations2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDomainAssociationsResult](amazon_amplify/models/list_domain_associations_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDomainAssociations2ErrorBody](amazon_amplify/errors/list_domain_associations2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_domain_association(app_id: str, domain_name: str, *, body: AppsDomainsRequestUpdateDomainAssociation | AppsDomainsRequestUpdateDomainAssociationDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateDomainAssociationResult, UpdateDomainAssociationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new domain association for an Amplify app.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domains.with_raw_response.update_domain_association("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDomainAssociationResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDomainAssociationErrorBody
```

**Async**

```python
result = await async_client.domains.with_raw_response.update_domain_association(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDomainAssociationResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDomainAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_id</code> | <code>str</code> | The unique ID for an Amplify app. |
| <code>domain_name</code> | <code>str</code> | The name of the domain. |
| <code>body</code> | <code>[AppsDomainsRequestUpdateDomainAssociation](amazon_amplify/models/apps_domains_request_update_domain_association.py) \| [AppsDomainsRequestUpdateDomainAssociationDict](amazon_amplify/models/apps_domains_request_update_domain_association.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[UpdateDomainAssociationResult](amazon_amplify/models/update_domain_association_result.py), [UpdateDomainAssociationErrorBody](amazon_amplify/errors/update_domain_association_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateDomainAssociationResult](amazon_amplify/models/update_domain_association_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateDomainAssociationErrorBody](amazon_amplify/errors/update_domain_association_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_amplify/models/not_found_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| 503 | <code>[DependentServiceFailureException](amazon_amplify/models/dependent_service_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Jobs

> Source: [Jobs](amazon_amplify/apis/jobs.py)

<details>
<summary><code>def delete_job(app_id: str, branch_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteJobResult, DeleteJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a job for a branch of an Amplify app.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.jobs.with_raw_response.delete_job("some example string", "some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteJobResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteJobErrorBody
```

**Async**

```python
result = await async_client.jobs.with_raw_response.delete_job(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteJobResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_id</code> | <code>str</code> | The unique ID for an Amplify app. |
| <code>branch_name</code> | <code>str</code> | The name of the branch to use for the job. |
| <code>job_id</code> | <code>str</code> | The unique ID for the job. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[DeleteJobResult](amazon_amplify/models/delete_job_result.py), [DeleteJobErrorBody](amazon_amplify/errors/delete_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteJobResult](amazon_amplify/models/delete_job_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteJobErrorBody](amazon_amplify/errors/delete_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_amplify/models/not_found_exception.py)</code> |
| 429 | <code>[LimitExceededException](amazon_amplify/models/limit_exceeded_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_job(app_id: str, branch_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetJobResult, GetJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a job for a branch of an Amplify app.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.jobs.with_raw_response.get_job("some example string", "some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetJobResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetJobErrorBody
```

**Async**

```python
result = await async_client.jobs.with_raw_response.get_job(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetJobResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_id</code> | <code>str</code> | The unique ID for an Amplify app. |
| <code>branch_name</code> | <code>str</code> | The name of the branch to use for the job. |
| <code>job_id</code> | <code>str</code> | The unique ID for the job. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[GetJobResult](amazon_amplify/models/get_job_result.py), [GetJobErrorBody](amazon_amplify/errors/get_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetJobResult](amazon_amplify/models/get_job_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetJobErrorBody](amazon_amplify/errors/get_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_amplify/models/not_found_exception.py)</code> |
| 429 | <code>[LimitExceededException](amazon_amplify/models/limit_exceeded_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_jobs(app_id: str, branch_name: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListJobsResult, ListJobsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the jobs for a branch of an Amplify app.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.jobs.with_raw_response.list_jobs("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListJobsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListJobsErrorBody
```

**Async**

```python
result = await async_client.jobs.with_raw_response.list_jobs("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListJobsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListJobsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_id</code> | <code>str</code> | The unique ID for an Amplify app. |
| <code>branch_name</code> | <code>str</code> | The name of the branch to use for the request. |
| <code>next_token</code> | <code>str \| None</code> | A pagination token. Set to null to start listing steps from the start. If a non-null pagination token is returned in a result, pass its value in here to list more steps.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of records to list in a single response.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[ListJobsResult](amazon_amplify/models/list_jobs_result.py), [ListJobsErrorBody](amazon_amplify/errors/list_jobs_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListJobsResult](amazon_amplify/models/list_jobs_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListJobsErrorBody](amazon_amplify/errors/list_jobs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 429 | <code>[LimitExceededException](amazon_amplify/models/limit_exceeded_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_job(app_id: str, branch_name: str, *, body: AppsBranchesJobsRequest | AppsBranchesJobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartJobResult, StartJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a new job for a branch of an Amplify app.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.jobs.with_raw_response.start_job("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartJobResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartJobErrorBody
```

**Async**

```python
result = await async_client.jobs.with_raw_response.start_job("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartJobResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_id</code> | <code>str</code> | The unique ID for an Amplify app. |
| <code>branch_name</code> | <code>str</code> | The name of the branch to use for the job. |
| <code>body</code> | <code>[AppsBranchesJobsRequest](amazon_amplify/models/apps_branches_jobs_request.py) \| [AppsBranchesJobsRequestDict](amazon_amplify/models/apps_branches_jobs_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[StartJobResult](amazon_amplify/models/start_job_result.py), [StartJobErrorBody](amazon_amplify/errors/start_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartJobResult](amazon_amplify/models/start_job_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartJobErrorBody](amazon_amplify/errors/start_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_amplify/models/not_found_exception.py)</code> |
| 429 | <code>[LimitExceededException](amazon_amplify/models/limit_exceeded_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_amplify/apis/operations.py)

<details>
<summary><code>def create_deployment(app_id: str, branch_name: str, *, body: AppsBranchesDeploymentsRequest | AppsBranchesDeploymentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateDeploymentResult, CreateDeploymentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a deployment for a manually deployed Amplify app. Manually deployed apps are not connected to a Git repository. The maximum duration between the CreateDeployment call and the StartDeployment call cannot exceed 8 hours. If the duration exceeds 8 hours, the StartDeployment call and the associated Job will fail.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_deployment("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDeploymentResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDeploymentErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_deployment("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDeploymentResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDeploymentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_id</code> | <code>str</code> | The unique ID for an Amplify app. |
| <code>branch_name</code> | <code>str</code> | The name of the branch to use for the job. |
| <code>body</code> | <code>[AppsBranchesDeploymentsRequest](amazon_amplify/models/apps_branches_deployments_request.py) \| [AppsBranchesDeploymentsRequestDict](amazon_amplify/models/apps_branches_deployments_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[CreateDeploymentResult](amazon_amplify/models/create_deployment_result.py), [CreateDeploymentErrorBody](amazon_amplify/errors/create_deployment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateDeploymentResult](amazon_amplify/models/create_deployment_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateDeploymentErrorBody](amazon_amplify/errors/create_deployment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 429 | <code>[LimitExceededException](amazon_amplify/models/limit_exceeded_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def generate_access_logs(app_id: str, *, body: AppsAccesslogsRequest | AppsAccesslogsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GenerateAccessLogsResult, GenerateAccessLogsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the website access logs for a specific time range using a presigned URL.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.generate_access_logs("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GenerateAccessLogsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GenerateAccessLogsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.generate_access_logs("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GenerateAccessLogsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GenerateAccessLogsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_id</code> | <code>str</code> | The unique ID for an Amplify app. |
| <code>body</code> | <code>[AppsAccesslogsRequest](amazon_amplify/models/apps_accesslogs_request.py) \| [AppsAccesslogsRequestDict](amazon_amplify/models/apps_accesslogs_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[GenerateAccessLogsResult](amazon_amplify/models/generate_access_logs_result.py), [GenerateAccessLogsErrorBody](amazon_amplify/errors/generate_access_logs_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GenerateAccessLogsResult](amazon_amplify/models/generate_access_logs_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[GenerateAccessLogsErrorBody](amazon_amplify/errors/generate_access_logs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_amplify/models/not_found_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_artifact_url(artifact_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetArtifactUrlResult, GetArtifactUrlErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the artifact info that corresponds to an artifact id.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_artifact_url("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetArtifactUrlResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetArtifactUrlErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_artifact_url("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetArtifactUrlResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetArtifactUrlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>artifact_id</code> | <code>str</code> | The unique ID for an artifact. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[GetArtifactUrlResult](amazon_amplify/models/get_artifact_url_result.py), [GetArtifactUrlErrorBody](amazon_amplify/errors/get_artifact_url_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetArtifactUrlResult](amazon_amplify/models/get_artifact_url_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetArtifactUrlErrorBody](amazon_amplify/errors/get_artifact_url_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_amplify/models/not_found_exception.py)</code> |
| 429 | <code>[LimitExceededException](amazon_amplify/models/limit_exceeded_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_artifacts(app_id: str, branch_name: str, job_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListArtifactsResult, ListArtifactsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of end-to-end testing artifacts for a specified app, branch, and job. To return the build artifacts, use the GetJob API. For more information about Amplify testing support, see Setting up end-to-end Cypress tests for your Amplify application in the Amplify Hosting User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_artifacts(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListArtifactsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListArtifactsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_artifacts(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListArtifactsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListArtifactsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_id</code> | <code>str</code> | The unique ID for an Amplify app. |
| <code>branch_name</code> | <code>str</code> | The name of a branch that is part of an Amplify app. |
| <code>job_id</code> | <code>str</code> | The unique ID for a job. |
| <code>next_token</code> | <code>str \| None</code> | A pagination token. Set to null to start listing artifacts from start. If a non-null pagination token is returned in a result, pass its value in here to list more artifacts.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of records to list in a single response.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[ListArtifactsResult](amazon_amplify/models/list_artifacts_result.py), [ListArtifactsErrorBody](amazon_amplify/errors/list_artifacts_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListArtifactsResult](amazon_amplify/models/list_artifacts_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListArtifactsErrorBody](amazon_amplify/errors/list_artifacts_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 429 | <code>[LimitExceededException](amazon_amplify/models/limit_exceeded_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_deployment(app_id: str, branch_name: str, *, body: AppsBranchesDeploymentsStartRequest | AppsBranchesDeploymentsStartRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartDeploymentResult, StartDeploymentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a deployment for a manually deployed app. Manually deployed apps are not connected to a Git repository. The maximum duration between the CreateDeployment call and the StartDeployment call cannot exceed 8 hours. If the duration exceeds 8 hours, the StartDeployment call and the associated Job will fail.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.start_deployment("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartDeploymentResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartDeploymentErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_deployment("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartDeploymentResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartDeploymentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_id</code> | <code>str</code> | The unique ID for an Amplify app. |
| <code>branch_name</code> | <code>str</code> | The name of the branch to use for the deployment job. |
| <code>body</code> | <code>[AppsBranchesDeploymentsStartRequest](amazon_amplify/models/apps_branches_deployments_start_request.py) \| [AppsBranchesDeploymentsStartRequestDict](amazon_amplify/models/apps_branches_deployments_start_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[StartDeploymentResult](amazon_amplify/models/start_deployment_result.py), [StartDeploymentErrorBody](amazon_amplify/errors/start_deployment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartDeploymentResult](amazon_amplify/models/start_deployment_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartDeploymentErrorBody](amazon_amplify/errors/start_deployment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_amplify/models/not_found_exception.py)</code> |
| 429 | <code>[LimitExceededException](amazon_amplify/models/limit_exceeded_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_job(app_id: str, branch_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StopJobResult, StopJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops a job that is in progress for a branch of an Amplify app.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.stop_job(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StopJobResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopJobErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.stop_job(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StopJobResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_id</code> | <code>str</code> | The unique ID for an Amplify app. |
| <code>branch_name</code> | <code>str</code> | The name of the branch to use for the stop job request. |
| <code>job_id</code> | <code>str</code> | The unique id for the job. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[StopJobResult](amazon_amplify/models/stop_job_result.py), [StopJobErrorBody](amazon_amplify/errors/stop_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StopJobResult](amazon_amplify/models/stop_job_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[StopJobErrorBody](amazon_amplify/errors/stop_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_amplify/models/not_found_exception.py)</code> |
| 429 | <code>[LimitExceededException](amazon_amplify/models/limit_exceeded_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_amplify/apis/tags.py)

<details>
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of tags for a specified Amazon Resource Name (ARN).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) to use to list tags. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[ListTagsForResourceResponse](amazon_amplify/models/list_tags_for_resource_response.py), [ListTagsForResourceErrorBody](amazon_amplify/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTagsForResourceResponse](amazon_amplify/models/list_tags_for_resource_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_amplify/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_amplify/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Tags the resource with a tag key and value.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) to use to tag a resource. |
| <code>body</code> | <code>[TagsRequest](amazon_amplify/models/tags_request.py) \| [TagsRequestDict](amazon_amplify/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResourceErrorBody](amazon_amplify/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_amplify/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_amplify/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Untags a resource with a specified Amazon Resource Name (ARN).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) to use to untag a resource. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | The tag keys to use to untag a resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;dict&#91;str, Any&#93;, [UntagResourceErrorBody](amazon_amplify/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_amplify/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_amplify/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## WebhooksApi

> Source: [WebhooksApi](amazon_amplify/apis/webhooks_api.py)

<details>
<summary><code>def create_webhook(app_id: str, *, body: AppsWebhooksRequest | AppsWebhooksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateWebhookResult, CreateWebhookErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new webhook on an Amplify app.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.webhooks_api.with_raw_response.create_webhook("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateWebhookResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateWebhookErrorBody
```

**Async**

```python
result = await async_client.webhooks_api.with_raw_response.create_webhook("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateWebhookResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateWebhookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_id</code> | <code>str</code> | The unique ID for an Amplify app. |
| <code>body</code> | <code>[AppsWebhooksRequest](amazon_amplify/models/apps_webhooks_request.py) \| [AppsWebhooksRequestDict](amazon_amplify/models/apps_webhooks_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[CreateWebhookResult](amazon_amplify/models/create_webhook_result.py), [CreateWebhookErrorBody](amazon_amplify/errors/create_webhook_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateWebhookResult](amazon_amplify/models/create_webhook_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateWebhookErrorBody](amazon_amplify/errors/create_webhook_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_amplify/models/not_found_exception.py)</code> |
| 429 | <code>[LimitExceededException](amazon_amplify/models/limit_exceeded_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| 503 | <code>[DependentServiceFailureException](amazon_amplify/models/dependent_service_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_webhook(webhook_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteWebhookResult, DeleteWebhookErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a webhook.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.webhooks_api.with_raw_response.delete_webhook("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteWebhookResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteWebhookErrorBody
```

**Async**

```python
result = await async_client.webhooks_api.with_raw_response.delete_webhook("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteWebhookResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteWebhookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>webhook_id</code> | <code>str</code> | The unique ID for a webhook. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[DeleteWebhookResult](amazon_amplify/models/delete_webhook_result.py), [DeleteWebhookErrorBody](amazon_amplify/errors/delete_webhook_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteWebhookResult](amazon_amplify/models/delete_webhook_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteWebhookErrorBody](amazon_amplify/errors/delete_webhook_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_amplify/models/not_found_exception.py)</code> |
| 429 | <code>[LimitExceededException](amazon_amplify/models/limit_exceeded_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_webhook(webhook_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetWebhookResult, GetWebhookErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the webhook information that corresponds to a specified webhook ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.webhooks_api.with_raw_response.get_webhook("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetWebhookResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWebhookErrorBody
```

**Async**

```python
result = await async_client.webhooks_api.with_raw_response.get_webhook("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetWebhookResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWebhookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>webhook_id</code> | <code>str</code> | The unique ID for a webhook. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[GetWebhookResult](amazon_amplify/models/get_webhook_result.py), [GetWebhookErrorBody](amazon_amplify/errors/get_webhook_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetWebhookResult](amazon_amplify/models/get_webhook_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetWebhookErrorBody](amazon_amplify/errors/get_webhook_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_amplify/models/not_found_exception.py)</code> |
| 429 | <code>[LimitExceededException](amazon_amplify/models/limit_exceeded_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_webhooks(app_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListWebhooksResult, ListWebhooksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of webhooks for an Amplify app.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.webhooks_api.with_raw_response.list_webhooks("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListWebhooksResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWebhooksErrorBody
```

**Async**

```python
result = await async_client.webhooks_api.with_raw_response.list_webhooks("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListWebhooksResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWebhooksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_id</code> | <code>str</code> | The unique ID for an Amplify app. |
| <code>next_token</code> | <code>str \| None</code> | A pagination token. Set to null to start listing webhooks from the start. If non-null,the pagination token is returned in a result. Pass its value in here to list more webhooks.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of records to list in a single response.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[ListWebhooksResult](amazon_amplify/models/list_webhooks_result.py), [ListWebhooksErrorBody](amazon_amplify/errors/list_webhooks_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListWebhooksResult](amazon_amplify/models/list_webhooks_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListWebhooksErrorBody](amazon_amplify/errors/list_webhooks_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 429 | <code>[LimitExceededException](amazon_amplify/models/limit_exceeded_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_webhook(webhook_id: str, *, body: WebhooksRequest | WebhooksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateWebhookResult, UpdateWebhookErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a webhook.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.webhooks_api.with_raw_response.update_webhook("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateWebhookResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateWebhookErrorBody
```

**Async**

```python
result = await async_client.webhooks_api.with_raw_response.update_webhook("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateWebhookResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateWebhookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>webhook_id</code> | <code>str</code> | The unique ID for a webhook. |
| <code>body</code> | <code>[WebhooksRequest](amazon_amplify/models/webhooks_request.py) \| [WebhooksRequestDict](amazon_amplify/models/webhooks_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_amplify/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_amplify/core/results.py)&#91;[UpdateWebhookResult](amazon_amplify/models/update_webhook_result.py), [UpdateWebhookErrorBody](amazon_amplify/errors/update_webhook_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateWebhookResult](amazon_amplify/models/update_webhook_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateWebhookErrorBody](amazon_amplify/errors/update_webhook_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_amplify/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_amplify/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_amplify/models/not_found_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_amplify/models/internal_failure_exception.py)</code> |
| 503 | <code>[DependentServiceFailureException](amazon_amplify/models/dependent_service_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_amplify/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

