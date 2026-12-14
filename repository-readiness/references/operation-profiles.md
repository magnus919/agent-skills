# Selecting checks

Select by ID using this table. Assign a local accountable owner to each instance.

| Profile | Starting scope | Expand for |
|---|---|---|
| local-patch | 01–24, 55–60, 64–69 | 25–30 regression or user behavior, 31–33 stored data |
| publish | local-patch plus 34–39, 49–51 | 46–48 remote effects, 61–63 dependency changes, 70 artifact publication |
| rollout | publish plus 40–48, 70–75 | 31–33 migrations, 52–54 incident follow-up |
| maintain | 49–54, 67–69 | every expired or changed dependency |

A profile selects questions. It does not classify their importance. For each instance mark mandatory if its failure can defeat the operation or a required control, advisory for improvements, or inapplicable with a reason and revisit trigger. Explain every omission, grouping identical exclusions by ID range. Expand even beyond the starters for critical dependencies.

For diagnosis start with 01–09, 37–42 and 60. For documentation add preview, examples and links to local-patch. Dependency maintenance includes 11–12 and 61–63. Interface changes include 05 and 28–30 across supported pairs. Migration adds 31–33 and 45–46. Incident repair includes 40–54 and 73–75. Derive additional local requirements with distinct IDs. Keep original check meanings stable.
