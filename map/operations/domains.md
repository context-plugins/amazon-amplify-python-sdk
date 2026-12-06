<!-- Generated file — do not edit; regenerated with the SDK. -->

# Domains — operations

Accessor: `client.domains` · Source: `amazon_amplify/apis/domains.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.domains.create_domain_association2

- **Route**: `POST /apps/{appId}/domains`
- **Auth**: `sigv4`
- **Signature**: `def create_domain_association2(app_id: str, *, body: AppsDomainsRequest | AppsDomainsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_id`
- **Params**: `app_id` — path `appId` · `body` — JSON body
- **Returns (parsed)**: `CreateDomainAssociationResult`
- **Returns (raw)**: `ApiResult[CreateDomainAssociationResult, CreateDomainAssociation2ErrorBody]`
- **Error**: `CreateDomainAssociation2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `LimitExceededException` [429] · `InternalFailureException` [500] · `DependentServiceFailureException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AppsDomainsRequest` | `amazon_amplify/models/apps_domains_request.py` |
| `AppsDomainsRequestDict` | `amazon_amplify/models/apps_domains_request.py` |
| `CreateDomainAssociationResult` | `amazon_amplify/models/create_domain_association_result.py` |
| `CreateDomainAssociation2ErrorBody` | `amazon_amplify/errors/create_domain_association2_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `NotFoundException` | `amazon_amplify/models/not_found_exception.py` |
| `LimitExceededException` | `amazon_amplify/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |
| `DependentServiceFailureException` | `amazon_amplify/models/dependent_service_failure_exception.py` |

### client.domains.delete_domain_association

- **Route**: `DELETE /apps/{appId}/domains/{domainName}`
- **Auth**: `sigv4`
- **Signature**: `def delete_domain_association(app_id: str, domain_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_id`, `domain_name`
- **Params**: `app_id` — path `appId` · `domain_name` — path `domainName`
- **Returns (parsed)**: `DeleteDomainAssociationResult`
- **Returns (raw)**: `ApiResult[DeleteDomainAssociationResult, DeleteDomainAssociationErrorBody]`
- **Error**: `DeleteDomainAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `InternalFailureException` [500] · `DependentServiceFailureException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDomainAssociationResult` | `amazon_amplify/models/delete_domain_association_result.py` |
| `DeleteDomainAssociationErrorBody` | `amazon_amplify/errors/delete_domain_association_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `NotFoundException` | `amazon_amplify/models/not_found_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |
| `DependentServiceFailureException` | `amazon_amplify/models/dependent_service_failure_exception.py` |

### client.domains.get_domain_association

- **Route**: `GET /apps/{appId}/domains/{domainName}`
- **Auth**: `sigv4`
- **Signature**: `def get_domain_association(app_id: str, domain_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_id`, `domain_name`
- **Params**: `app_id` — path `appId` · `domain_name` — path `domainName`
- **Returns (parsed)**: `GetDomainAssociationResult`
- **Returns (raw)**: `ApiResult[GetDomainAssociationResult, GetDomainAssociationErrorBody]`
- **Error**: `GetDomainAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDomainAssociationResult` | `amazon_amplify/models/get_domain_association_result.py` |
| `GetDomainAssociationErrorBody` | `amazon_amplify/errors/get_domain_association_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `NotFoundException` | `amazon_amplify/models/not_found_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |

### client.domains.list_domain_associations2

- **Route**: `GET /apps/{appId}/domains`
- **Auth**: `sigv4`
- **Signature**: `def list_domain_associations2(app_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_id`
- **Params**: `app_id` — path `appId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListDomainAssociationsResult`
- **Returns (raw)**: `ApiResult[ListDomainAssociationsResult, ListDomainAssociations2ErrorBody]`
- **Error**: `ListDomainAssociations2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListDomainAssociationsResult` | `amazon_amplify/models/list_domain_associations_result.py` |
| `ListDomainAssociations2ErrorBody` | `amazon_amplify/errors/list_domain_associations2_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |

### client.domains.update_domain_association

- **Route**: `POST /apps/{appId}/domains/{domainName}`
- **Auth**: `sigv4`
- **Signature**: `def update_domain_association(app_id: str, domain_name: str, *, body: AppsDomainsRequestUpdateDomainAssociation | AppsDomainsRequestUpdateDomainAssociationDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_id`, `domain_name`
- **Params**: `app_id` — path `appId` · `domain_name` — path `domainName` · `body` — JSON body
- **Returns (parsed)**: `UpdateDomainAssociationResult`
- **Returns (raw)**: `ApiResult[UpdateDomainAssociationResult, UpdateDomainAssociationErrorBody]`
- **Error**: `UpdateDomainAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `InternalFailureException` [500] · `DependentServiceFailureException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AppsDomainsRequestUpdateDomainAssociation` | `amazon_amplify/models/apps_domains_request_update_domain_association.py` |
| `AppsDomainsRequestUpdateDomainAssociationDict` | `amazon_amplify/models/apps_domains_request_update_domain_association.py` |
| `UpdateDomainAssociationResult` | `amazon_amplify/models/update_domain_association_result.py` |
| `UpdateDomainAssociationErrorBody` | `amazon_amplify/errors/update_domain_association_error.py` |
| `BadRequestException` | `amazon_amplify/models/bad_request_exception.py` |
| `UnauthorizedException` | `amazon_amplify/models/unauthorized_exception.py` |
| `NotFoundException` | `amazon_amplify/models/not_found_exception.py` |
| `InternalFailureException` | `amazon_amplify/models/internal_failure_exception.py` |
| `DependentServiceFailureException` | `amazon_amplify/models/dependent_service_failure_exception.py` |

