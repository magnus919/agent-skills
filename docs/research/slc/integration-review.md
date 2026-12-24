# SLC integration review

Baseline b0ee09a220e6cfdbe84324b0a7c82df28667ca82. The initial screen used 216 root skills. After rebasing onto 105c5c6f, all 16 candidate destinations remained first among 218 root skills. This change gives release scope to product-shaping and founder investment to solo-startup. It creates no dependency on a particular tool, community or paid resource.

## Discovery

The [probe set](integration-probes.tsv) was selected before metadata edits. Base descriptions and evals can be recovered with `git show b0ee09a2:solo-startup/SKILL.md` and the corresponding paths for both skills. Preserve Shape Up, appetite, grab-bag, pitch, circuit breaker, scope hammering, agent budgets and handoffs. Preserve service capacity, distribution, support, AI-assisted businesses and solo economics. No route intentionally retired.

Offline lexical screen on 2026-12-24. Rank each root skill using BM25 on name plus parsed description. Tokenize lowercase ASCII alphanumeric runs, use unique query words, k1 1.2 and b 0.75. Weight each term by ln((N+1)/(document frequency+0.5)). Break ties by skill name. First-ranked intended destinations changed from 9/16 to 16/16. The six neighboring probes stayed first. These are authored development prompts with shared wording, not held-out selection evidence. For a bare request about shipping, inspect whether the user needs a scope review, operating decision or deployment help.

## Walkthroughs

| Materials available | Fixed input | Expected decision from reading the guidance |
|---|---|---|
| Shaping only | Editor paid $12, founder fixed duplicate filenames | Hold self-service. Keep collision recovery and verify usable output. No sales interview required. |
| Founder only | Same facts | Preserve who intervened. Bound an unaided test or price an assisted service. No assumption about recurring use. |
| Both | Same facts | Carry the failed independent completion check into the founder record. Recalculate setup cost if delivery stays assisted. |
| Founder only | Six hours for setup, two hours each, $75 price, $15 cash cost, $35/hour | Three setups at most, $60 before labor and a $10 deficit after. Rework terms before increasing demand. |

The walkthroughs check written paths. No models or live accounts were used. Original manifests each contained nine cases. Their parsed entries remain unchanged. The ten new cases have 27 semantic assertions with challenge examples. Manifest validation and the presence of review examples cannot establish execution, semantic success or release readiness. Use independent output review for those judgments.
