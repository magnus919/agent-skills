# State Management

## State Classification

| State type | Where it lives | How to manage | Example |
|-----------|----------------|---------------|---------|
| Local UI state | Component | `useState`, `useReducer` | Form input values, toggle open/closed |
| Shared UI state | Context or store | `useContext`, Zustand, Redux | Theme preference, sidebar collapsed state |
| Server state | Cache layer | React Query, SWR, Apollo | User profile, product list, search results |
| URL state | Browser URL | `useRouter`, search params | Current page, sort order, active filters |
| Form state | Form library | React Hook Form, Formik | Form values, validation errors, submission status |

## Data Fetching Patterns

| Pattern | When to use | Loading | Error | Empty |
|---------|-------------|---------|-------|-------|
| Fetch on render | Data needed immediately on page load | Skeleton/spinner | Error toast or inline error | Empty state message |
| Fetch on interaction | Data needed after user action | Button loading state | Inline error next to trigger | Handle in response |
| Prefetch | Next likely interaction | Background fetch, no loading UI | Silent failure, retry on explicit action | Handle on navigation |
| Infinite scroll | Paginated lists | Loading indicator at bottom | Inline error with retry | "No more results" |
| Optimistic update | Actions with predictable success | Instant UI update, rollback on error | Revert optimistic update, show error toast | N/A |

## Caching Strategy

| Aspect | Approach |
|--------|----------|
| Cache duration | Configurable per query type (stale-while-revalidate) |
| Invalidation | On mutation success, optimistic update, or manual refetch |
| Deduplication | Identical in-flight queries share a single request |
| Garbage collection | Unused cache entries evicted after configurable TTL |

## Which response owns the screen?

For a [component design record](../templates/component-state-design-record.md),
identify the active request by generation as well as query. A → B → A
can reuse a query with a different generation. Record what a user may see
while pending and after error. Keep cache population distinct from authority
to update the active view. See [React's response ordering example](https://react.dev/reference/react/useEffect#fetching-data-with-effects).

| Schedule | Check |
|---|---|
| A finishes before B starts | Clean control, no overlap credit |
| A pending, B finishes, then A is ignored | B stays current through A handling |
| A briefly replaces B then B returns | Fail on witnessed stale content presented as current |
| A canceled before late handling | Verify cancellation separately and exercise the late handler elsewhere |
| Only final B survives in the capture | Leave transient correctness unresolved |
| B fails while A succeeds | Require the agreed fallback. Label older data explicitly when allowed. Escalate an unspecified policy. |

Correlate render observations and captured frames with request IDs. A DOM
write alone cannot prove a visible flash. Exercise stale errors as well as
stale successes. A late error must not clear a newer successful view unless
the product contract requires that behavior.
