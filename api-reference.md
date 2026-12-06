# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonAmplifyClient](amazon_amplify/client.py)

## Apps

> Source: [Apps](amazon_amplify/apis/apps.py)

<details>
<summary><code>def create_app(*, body: AppsRequest | AppsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateAppResult</code></summary>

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
try:
    response = client.apps.create_app()
    # TODO: Handle 'response' of type CreateAppResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAppErrorBody
```

**Async**

```python
try:
    response = await async_client.apps.create_app()
    # TODO: Handle 'response' of type CreateAppResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAppErrorBody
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

**OnSuccess**: <code>[CreateAppResult](amazon_amplify/models/create_app_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[CreateAppErrorBody](amazon_amplify/errors/create_app_error.py)&#93;</code>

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
<summary><code>def create_branch(app_id: str, *, body: AppsBranchesRequest | AppsBranchesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateBranchResult</code></summary>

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
try:
    response = client.apps.create_branch("some example string")
    # TODO: Handle 'response' of type CreateBranchResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateBranchErrorBody
```

**Async**

```python
try:
    response = await async_client.apps.create_branch("some example string")
    # TODO: Handle 'response' of type CreateBranchResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateBranchErrorBody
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

**OnSuccess**: <code>[CreateBranchResult](amazon_amplify/models/create_branch_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[CreateBranchErrorBody](amazon_amplify/errors/create_branch_error.py)&#93;</code>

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
<summary><code>def create_domain_association(app_id: str, *, body: AppsDomainsRequest | AppsDomainsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateDomainAssociationResult</code></summary>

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
try:
    response = client.apps.create_domain_association("some example string")
    # TODO: Handle 'response' of type CreateDomainAssociationResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDomainAssociationErrorBody
```

**Async**

```python
try:
    response = await async_client.apps.create_domain_association("some example string")
    # TODO: Handle 'response' of type CreateDomainAssociationResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDomainAssociationErrorBody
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

**OnSuccess**: <code>[CreateDomainAssociationResult](amazon_amplify/models/create_domain_association_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[CreateDomainAssociationErrorBody](amazon_amplify/errors/create_domain_association_error.py)&#93;</code>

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
<summary><code>def delete_app(app_id: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteAppResult</code></summary>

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
try:
    response = client.apps.delete_app("some example string")
    # TODO: Handle 'response' of type DeleteAppResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAppErrorBody
```

**Async**

```python
try:
    response = await async_client.apps.delete_app("some example string")
    # TODO: Handle 'response' of type DeleteAppResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAppErrorBody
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

**OnSuccess**: <code>[DeleteAppResult](amazon_amplify/models/delete_app_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[DeleteAppErrorBody](amazon_amplify/errors/delete_app_error.py)&#93;</code>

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
<summary><code>def get_app(app_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetAppResult</code></summary>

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
try:
    response = client.apps.get_app("some example string")
    # TODO: Handle 'response' of type GetAppResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAppErrorBody
```

**Async**

```python
try:
    response = await async_client.apps.get_app("some example string")
    # TODO: Handle 'response' of type GetAppResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAppErrorBody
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

**OnSuccess**: <code>[GetAppResult](amazon_amplify/models/get_app_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[GetAppErrorBody](amazon_amplify/errors/get_app_error.py)&#93;</code>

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
<summary><code>def list_apps(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListAppsResult</code></summary>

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
try:
    response = client.apps.list_apps()
    # TODO: Handle 'response' of type ListAppsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAppsErrorBody
```

**Async**

```python
try:
    response = await async_client.apps.list_apps()
    # TODO: Handle 'response' of type ListAppsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAppsErrorBody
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

**OnSuccess**: <code>[ListAppsResult](amazon_amplify/models/list_apps_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[ListAppsErrorBody](amazon_amplify/errors/list_apps_error.py)&#93;</code>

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
<summary><code>def list_branches(app_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListBranchesResult</code></summary>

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
try:
    response = client.apps.list_branches("some example string")
    # TODO: Handle 'response' of type ListBranchesResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListBranchesErrorBody
```

**Async**

```python
try:
    response = await async_client.apps.list_branches("some example string")
    # TODO: Handle 'response' of type ListBranchesResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListBranchesErrorBody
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

**OnSuccess**: <code>[ListBranchesResult](amazon_amplify/models/list_branches_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[ListBranchesErrorBody](amazon_amplify/errors/list_branches_error.py)&#93;</code>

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
<summary><code>def list_domain_associations(app_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListDomainAssociationsResult</code></summary>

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
try:
    response = client.apps.list_domain_associations("some example string")
    # TODO: Handle 'response' of type ListDomainAssociationsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDomainAssociationsErrorBody
```

**Async**

```python
try:
    response = await async_client.apps.list_domain_associations("some example string")
    # TODO: Handle 'response' of type ListDomainAssociationsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDomainAssociationsErrorBody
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

**OnSuccess**: <code>[ListDomainAssociationsResult](amazon_amplify/models/list_domain_associations_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[ListDomainAssociationsErrorBody](amazon_amplify/errors/list_domain_associations_error.py)&#93;</code>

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
<summary><code>def update_app(app_id: str, *, body: AppsRequestUpdateApp | AppsRequestUpdateAppDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateAppResult</code></summary>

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
try:
    response = client.apps.update_app("some example string")
    # TODO: Handle 'response' of type UpdateAppResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAppErrorBody
```

**Async**

```python
try:
    response = await async_client.apps.update_app("some example string")
    # TODO: Handle 'response' of type UpdateAppResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAppErrorBody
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

**OnSuccess**: <code>[UpdateAppResult](amazon_amplify/models/update_app_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[UpdateAppErrorBody](amazon_amplify/errors/update_app_error.py)&#93;</code>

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
<summary><code>def create_backend_environment(app_id: str, *, body: AppsBackendenvironmentsRequest | AppsBackendenvironmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateBackendEnvironmentResult</code></summary>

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
try:
    response = client.backendenvironments.create_backend_environment("some example string")
    # TODO: Handle 'response' of type CreateBackendEnvironmentResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateBackendEnvironmentErrorBody
```

**Async**

```python
try:
    response = await async_client.backendenvironments.create_backend_environment("some example string")
    # TODO: Handle 'response' of type CreateBackendEnvironmentResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateBackendEnvironmentErrorBody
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

**OnSuccess**: <code>[CreateBackendEnvironmentResult](amazon_amplify/models/create_backend_environment_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[CreateBackendEnvironmentErrorBody](amazon_amplify/errors/create_backend_environment_error.py)&#93;</code>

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
<summary><code>def delete_backend_environment(app_id: str, environment_name: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteBackendEnvironmentResult</code></summary>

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
try:
    response = client.backendenvironments.delete_backend_environment("some example string", "some example string")
    # TODO: Handle 'response' of type DeleteBackendEnvironmentResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteBackendEnvironmentErrorBody
```

**Async**

```python
try:
    response = await async_client.backendenvironments.delete_backend_environment(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type DeleteBackendEnvironmentResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteBackendEnvironmentErrorBody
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

**OnSuccess**: <code>[DeleteBackendEnvironmentResult](amazon_amplify/models/delete_backend_environment_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[DeleteBackendEnvironmentErrorBody](amazon_amplify/errors/delete_backend_environment_error.py)&#93;</code>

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
<summary><code>def get_backend_environment(app_id: str, environment_name: str, *, request_options: RequestOptionsOrDict | None = None) -> GetBackendEnvironmentResult</code></summary>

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
try:
    response = client.backendenvironments.get_backend_environment("some example string", "some example string")
    # TODO: Handle 'response' of type GetBackendEnvironmentResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBackendEnvironmentErrorBody
```

**Async**

```python
try:
    response = await async_client.backendenvironments.get_backend_environment(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetBackendEnvironmentResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBackendEnvironmentErrorBody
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

**OnSuccess**: <code>[GetBackendEnvironmentResult](amazon_amplify/models/get_backend_environment_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[GetBackendEnvironmentErrorBody](amazon_amplify/errors/get_backend_environment_error.py)&#93;</code>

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
<summary><code>def list_backend_environments(app_id: str, *, environment_name: str | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListBackendEnvironmentsResult</code></summary>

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
try:
    response = client.backendenvironments.list_backend_environments("some example string")
    # TODO: Handle 'response' of type ListBackendEnvironmentsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListBackendEnvironmentsErrorBody
```

**Async**

```python
try:
    response = await async_client.backendenvironments.list_backend_environments("some example string")
    # TODO: Handle 'response' of type ListBackendEnvironmentsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListBackendEnvironmentsErrorBody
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

**OnSuccess**: <code>[ListBackendEnvironmentsResult](amazon_amplify/models/list_backend_environments_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[ListBackendEnvironmentsErrorBody](amazon_amplify/errors/list_backend_environments_error.py)&#93;</code>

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
<summary><code>def create_branch2(app_id: str, *, body: AppsBranchesRequest | AppsBranchesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateBranchResult</code></summary>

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
try:
    response = client.branches.create_branch2("some example string")
    # TODO: Handle 'response' of type CreateBranchResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateBranch2ErrorBody
```

**Async**

```python
try:
    response = await async_client.branches.create_branch2("some example string")
    # TODO: Handle 'response' of type CreateBranchResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateBranch2ErrorBody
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

**OnSuccess**: <code>[CreateBranchResult](amazon_amplify/models/create_branch_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[CreateBranch2ErrorBody](amazon_amplify/errors/create_branch2_error.py)&#93;</code>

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
<summary><code>def delete_branch(app_id: str, branch_name: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteBranchResult</code></summary>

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
try:
    response = client.branches.delete_branch("some example string", "some example string")
    # TODO: Handle 'response' of type DeleteBranchResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteBranchErrorBody
```

**Async**

```python
try:
    response = await async_client.branches.delete_branch("some example string", "some example string")
    # TODO: Handle 'response' of type DeleteBranchResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteBranchErrorBody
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

**OnSuccess**: <code>[DeleteBranchResult](amazon_amplify/models/delete_branch_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[DeleteBranchErrorBody](amazon_amplify/errors/delete_branch_error.py)&#93;</code>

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
<summary><code>def get_branch(app_id: str, branch_name: str, *, request_options: RequestOptionsOrDict | None = None) -> GetBranchResult</code></summary>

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
try:
    response = client.branches.get_branch("some example string", "some example string")
    # TODO: Handle 'response' of type GetBranchResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBranchErrorBody
```

**Async**

```python
try:
    response = await async_client.branches.get_branch("some example string", "some example string")
    # TODO: Handle 'response' of type GetBranchResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBranchErrorBody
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

**OnSuccess**: <code>[GetBranchResult](amazon_amplify/models/get_branch_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[GetBranchErrorBody](amazon_amplify/errors/get_branch_error.py)&#93;</code>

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
<summary><code>def list_branches2(app_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListBranchesResult</code></summary>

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
try:
    response = client.branches.list_branches2("some example string")
    # TODO: Handle 'response' of type ListBranchesResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListBranches2ErrorBody
```

**Async**

```python
try:
    response = await async_client.branches.list_branches2("some example string")
    # TODO: Handle 'response' of type ListBranchesResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListBranches2ErrorBody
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

**OnSuccess**: <code>[ListBranchesResult](amazon_amplify/models/list_branches_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[ListBranches2ErrorBody](amazon_amplify/errors/list_branches2_error.py)&#93;</code>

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
<summary><code>def update_branch(app_id: str, branch_name: str, *, body: AppsBranchesRequestUpdateBranch | AppsBranchesRequestUpdateBranchDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateBranchResult</code></summary>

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
try:
    response = client.branches.update_branch("some example string", "some example string")
    # TODO: Handle 'response' of type UpdateBranchResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateBranchErrorBody
```

**Async**

```python
try:
    response = await async_client.branches.update_branch("some example string", "some example string")
    # TODO: Handle 'response' of type UpdateBranchResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateBranchErrorBody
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

**OnSuccess**: <code>[UpdateBranchResult](amazon_amplify/models/update_branch_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[UpdateBranchErrorBody](amazon_amplify/errors/update_branch_error.py)&#93;</code>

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
<summary><code>def create_domain_association2(app_id: str, *, body: AppsDomainsRequest | AppsDomainsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateDomainAssociationResult</code></summary>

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
try:
    response = client.domains.create_domain_association2("some example string")
    # TODO: Handle 'response' of type CreateDomainAssociationResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDomainAssociation2ErrorBody
```

**Async**

```python
try:
    response = await async_client.domains.create_domain_association2("some example string")
    # TODO: Handle 'response' of type CreateDomainAssociationResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDomainAssociation2ErrorBody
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

**OnSuccess**: <code>[CreateDomainAssociationResult](amazon_amplify/models/create_domain_association_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[CreateDomainAssociation2ErrorBody](amazon_amplify/errors/create_domain_association2_error.py)&#93;</code>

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
<summary><code>def delete_domain_association(app_id: str, domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteDomainAssociationResult</code></summary>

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
try:
    response = client.domains.delete_domain_association("some example string", "some example string")
    # TODO: Handle 'response' of type DeleteDomainAssociationResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDomainAssociationErrorBody
```

**Async**

```python
try:
    response = await async_client.domains.delete_domain_association("some example string", "some example string")
    # TODO: Handle 'response' of type DeleteDomainAssociationResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDomainAssociationErrorBody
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

**OnSuccess**: <code>[DeleteDomainAssociationResult](amazon_amplify/models/delete_domain_association_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[DeleteDomainAssociationErrorBody](amazon_amplify/errors/delete_domain_association_error.py)&#93;</code>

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
<summary><code>def get_domain_association(app_id: str, domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> GetDomainAssociationResult</code></summary>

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
try:
    response = client.domains.get_domain_association("some example string", "some example string")
    # TODO: Handle 'response' of type GetDomainAssociationResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDomainAssociationErrorBody
```

**Async**

```python
try:
    response = await async_client.domains.get_domain_association("some example string", "some example string")
    # TODO: Handle 'response' of type GetDomainAssociationResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDomainAssociationErrorBody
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

**OnSuccess**: <code>[GetDomainAssociationResult](amazon_amplify/models/get_domain_association_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[GetDomainAssociationErrorBody](amazon_amplify/errors/get_domain_association_error.py)&#93;</code>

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
<summary><code>def list_domain_associations2(app_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListDomainAssociationsResult</code></summary>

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
try:
    response = client.domains.list_domain_associations2("some example string")
    # TODO: Handle 'response' of type ListDomainAssociationsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDomainAssociations2ErrorBody
```

**Async**

```python
try:
    response = await async_client.domains.list_domain_associations2("some example string")
    # TODO: Handle 'response' of type ListDomainAssociationsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDomainAssociations2ErrorBody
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

**OnSuccess**: <code>[ListDomainAssociationsResult](amazon_amplify/models/list_domain_associations_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[ListDomainAssociations2ErrorBody](amazon_amplify/errors/list_domain_associations2_error.py)&#93;</code>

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
<summary><code>def update_domain_association(app_id: str, domain_name: str, *, body: AppsDomainsRequestUpdateDomainAssociation | AppsDomainsRequestUpdateDomainAssociationDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateDomainAssociationResult</code></summary>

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
try:
    response = client.domains.update_domain_association("some example string", "some example string")
    # TODO: Handle 'response' of type UpdateDomainAssociationResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDomainAssociationErrorBody
```

**Async**

```python
try:
    response = await async_client.domains.update_domain_association("some example string", "some example string")
    # TODO: Handle 'response' of type UpdateDomainAssociationResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDomainAssociationErrorBody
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

**OnSuccess**: <code>[UpdateDomainAssociationResult](amazon_amplify/models/update_domain_association_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[UpdateDomainAssociationErrorBody](amazon_amplify/errors/update_domain_association_error.py)&#93;</code>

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
<summary><code>def delete_job(app_id: str, branch_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteJobResult</code></summary>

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
try:
    response = client.jobs.delete_job("some example string", "some example string", "some example string")
    # TODO: Handle 'response' of type DeleteJobResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteJobErrorBody
```

**Async**

```python
try:
    response = await async_client.jobs.delete_job("some example string", "some example string", "some example string")
    # TODO: Handle 'response' of type DeleteJobResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteJobErrorBody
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

**OnSuccess**: <code>[DeleteJobResult](amazon_amplify/models/delete_job_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[DeleteJobErrorBody](amazon_amplify/errors/delete_job_error.py)&#93;</code>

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
<summary><code>def get_job(app_id: str, branch_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetJobResult</code></summary>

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
try:
    response = client.jobs.get_job("some example string", "some example string", "some example string")
    # TODO: Handle 'response' of type GetJobResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetJobErrorBody
```

**Async**

```python
try:
    response = await async_client.jobs.get_job("some example string", "some example string", "some example string")
    # TODO: Handle 'response' of type GetJobResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetJobErrorBody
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

**OnSuccess**: <code>[GetJobResult](amazon_amplify/models/get_job_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[GetJobErrorBody](amazon_amplify/errors/get_job_error.py)&#93;</code>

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
<summary><code>def list_jobs(app_id: str, branch_name: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListJobsResult</code></summary>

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
try:
    response = client.jobs.list_jobs("some example string", "some example string")
    # TODO: Handle 'response' of type ListJobsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListJobsErrorBody
```

**Async**

```python
try:
    response = await async_client.jobs.list_jobs("some example string", "some example string")
    # TODO: Handle 'response' of type ListJobsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListJobsErrorBody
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

**OnSuccess**: <code>[ListJobsResult](amazon_amplify/models/list_jobs_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[ListJobsErrorBody](amazon_amplify/errors/list_jobs_error.py)&#93;</code>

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
<summary><code>def start_job(app_id: str, branch_name: str, *, body: AppsBranchesJobsRequest | AppsBranchesJobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartJobResult</code></summary>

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
try:
    response = client.jobs.start_job("some example string", "some example string")
    # TODO: Handle 'response' of type StartJobResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartJobErrorBody
```

**Async**

```python
try:
    response = await async_client.jobs.start_job("some example string", "some example string")
    # TODO: Handle 'response' of type StartJobResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartJobErrorBody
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

**OnSuccess**: <code>[StartJobResult](amazon_amplify/models/start_job_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[StartJobErrorBody](amazon_amplify/errors/start_job_error.py)&#93;</code>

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
<summary><code>def create_deployment(app_id: str, branch_name: str, *, body: AppsBranchesDeploymentsRequest | AppsBranchesDeploymentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateDeploymentResult</code></summary>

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
try:
    response = client.operations.create_deployment("some example string", "some example string")
    # TODO: Handle 'response' of type CreateDeploymentResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDeploymentErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.create_deployment("some example string", "some example string")
    # TODO: Handle 'response' of type CreateDeploymentResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDeploymentErrorBody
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

**OnSuccess**: <code>[CreateDeploymentResult](amazon_amplify/models/create_deployment_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[CreateDeploymentErrorBody](amazon_amplify/errors/create_deployment_error.py)&#93;</code>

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
<summary><code>def generate_access_logs(app_id: str, *, body: AppsAccesslogsRequest | AppsAccesslogsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GenerateAccessLogsResult</code></summary>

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
try:
    response = client.operations.generate_access_logs("some example string")
    # TODO: Handle 'response' of type GenerateAccessLogsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GenerateAccessLogsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.generate_access_logs("some example string")
    # TODO: Handle 'response' of type GenerateAccessLogsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GenerateAccessLogsErrorBody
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

**OnSuccess**: <code>[GenerateAccessLogsResult](amazon_amplify/models/generate_access_logs_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[GenerateAccessLogsErrorBody](amazon_amplify/errors/generate_access_logs_error.py)&#93;</code>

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
<summary><code>def get_artifact_url(artifact_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetArtifactUrlResult</code></summary>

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
try:
    response = client.operations.get_artifact_url("some example string")
    # TODO: Handle 'response' of type GetArtifactUrlResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetArtifactUrlErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_artifact_url("some example string")
    # TODO: Handle 'response' of type GetArtifactUrlResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetArtifactUrlErrorBody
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

**OnSuccess**: <code>[GetArtifactUrlResult](amazon_amplify/models/get_artifact_url_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[GetArtifactUrlErrorBody](amazon_amplify/errors/get_artifact_url_error.py)&#93;</code>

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
<summary><code>def list_artifacts(app_id: str, branch_name: str, job_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListArtifactsResult</code></summary>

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
try:
    response = client.operations.list_artifacts("some example string", "some example string", "some example string")
    # TODO: Handle 'response' of type ListArtifactsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListArtifactsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_artifacts(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type ListArtifactsResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListArtifactsErrorBody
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

**OnSuccess**: <code>[ListArtifactsResult](amazon_amplify/models/list_artifacts_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[ListArtifactsErrorBody](amazon_amplify/errors/list_artifacts_error.py)&#93;</code>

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
<summary><code>def start_deployment(app_id: str, branch_name: str, *, body: AppsBranchesDeploymentsStartRequest | AppsBranchesDeploymentsStartRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartDeploymentResult</code></summary>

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
try:
    response = client.operations.start_deployment("some example string", "some example string")
    # TODO: Handle 'response' of type StartDeploymentResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartDeploymentErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.start_deployment("some example string", "some example string")
    # TODO: Handle 'response' of type StartDeploymentResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartDeploymentErrorBody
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

**OnSuccess**: <code>[StartDeploymentResult](amazon_amplify/models/start_deployment_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[StartDeploymentErrorBody](amazon_amplify/errors/start_deployment_error.py)&#93;</code>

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
<summary><code>def stop_job(app_id: str, branch_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None) -> StopJobResult</code></summary>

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
try:
    response = client.operations.stop_job("some example string", "some example string", "some example string")
    # TODO: Handle 'response' of type StopJobResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopJobErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.stop_job(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type StopJobResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopJobErrorBody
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

**OnSuccess**: <code>[StopJobResult](amazon_amplify/models/stop_job_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[StopJobErrorBody](amazon_amplify/errors/stop_job_error.py)&#93;</code>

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
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ListTagsForResourceResponse</code></summary>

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
try:
    response = client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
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

**OnSuccess**: <code>[ListTagsForResourceResponse](amazon_amplify/models/list_tags_for_resource_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[ListTagsForResourceErrorBody](amazon_amplify/errors/list_tags_for_resource_error.py)&#93;</code>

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
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[TagResourceErrorBody](amazon_amplify/errors/tag_resource_error.py)&#93;</code>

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
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[UntagResourceErrorBody](amazon_amplify/errors/untag_resource_error.py)&#93;</code>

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
<summary><code>def create_webhook(app_id: str, *, body: AppsWebhooksRequest | AppsWebhooksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateWebhookResult</code></summary>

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
try:
    response = client.webhooks_api.create_webhook("some example string")
    # TODO: Handle 'response' of type CreateWebhookResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateWebhookErrorBody
```

**Async**

```python
try:
    response = await async_client.webhooks_api.create_webhook("some example string")
    # TODO: Handle 'response' of type CreateWebhookResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateWebhookErrorBody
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

**OnSuccess**: <code>[CreateWebhookResult](amazon_amplify/models/create_webhook_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[CreateWebhookErrorBody](amazon_amplify/errors/create_webhook_error.py)&#93;</code>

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
<summary><code>def delete_webhook(webhook_id: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteWebhookResult</code></summary>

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
try:
    response = client.webhooks_api.delete_webhook("some example string")
    # TODO: Handle 'response' of type DeleteWebhookResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteWebhookErrorBody
```

**Async**

```python
try:
    response = await async_client.webhooks_api.delete_webhook("some example string")
    # TODO: Handle 'response' of type DeleteWebhookResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteWebhookErrorBody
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

**OnSuccess**: <code>[DeleteWebhookResult](amazon_amplify/models/delete_webhook_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[DeleteWebhookErrorBody](amazon_amplify/errors/delete_webhook_error.py)&#93;</code>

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
<summary><code>def get_webhook(webhook_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetWebhookResult</code></summary>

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
try:
    response = client.webhooks_api.get_webhook("some example string")
    # TODO: Handle 'response' of type GetWebhookResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetWebhookErrorBody
```

**Async**

```python
try:
    response = await async_client.webhooks_api.get_webhook("some example string")
    # TODO: Handle 'response' of type GetWebhookResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetWebhookErrorBody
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

**OnSuccess**: <code>[GetWebhookResult](amazon_amplify/models/get_webhook_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[GetWebhookErrorBody](amazon_amplify/errors/get_webhook_error.py)&#93;</code>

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
<summary><code>def list_webhooks(app_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListWebhooksResult</code></summary>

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
try:
    response = client.webhooks_api.list_webhooks("some example string")
    # TODO: Handle 'response' of type ListWebhooksResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListWebhooksErrorBody
```

**Async**

```python
try:
    response = await async_client.webhooks_api.list_webhooks("some example string")
    # TODO: Handle 'response' of type ListWebhooksResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListWebhooksErrorBody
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

**OnSuccess**: <code>[ListWebhooksResult](amazon_amplify/models/list_webhooks_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[ListWebhooksErrorBody](amazon_amplify/errors/list_webhooks_error.py)&#93;</code>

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
<summary><code>def update_webhook(webhook_id: str, *, body: WebhooksRequest | WebhooksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateWebhookResult</code></summary>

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
try:
    response = client.webhooks_api.update_webhook("some example string")
    # TODO: Handle 'response' of type UpdateWebhookResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateWebhookErrorBody
```

**Async**

```python
try:
    response = await async_client.webhooks_api.update_webhook("some example string")
    # TODO: Handle 'response' of type UpdateWebhookResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateWebhookErrorBody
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

**OnSuccess**: <code>[UpdateWebhookResult](amazon_amplify/models/update_webhook_result.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_amplify/core/exceptions.py)&#91;[UpdateWebhookErrorBody](amazon_amplify/errors/update_webhook_error.py)&#93;</code>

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

