# Writing and publishing catalog releases

Use [v0.12.0](https://github.com/magnus919/agent-skills/releases/tag/v0.12.0)
as the editorial example. A reader should understand what changed, which
skills are useful to them, and whether they need to change their installation.

## Write the announcement

1. Begin with `## What’s new in vX.Y.Z` and a short overview in plain English.
   Feature **anything substantially new**. There is no limit on highlights.
   Describe significant improvements to existing skills and the catalog too.
2. Name and link every new skill. Give each a short description of its broad
   capability in the overview or a two-column table under a `###` domain heading.
   Group related skills so readers can scan larger releases. Use the actual
   skill name as the link text, the release tag and the full directory path,
   including any bundle directories.
3. Under `### Updates to existing skills`, name and link the changed skills
   with meaningful improvements. Explain what users gain. The inventory includes
   changes to scripts, tests and references. Group routine changes and explain
   their significance briefly. Omit this section when no existing skill changed.
4. Explain migrations, renames and compatibility changes where relevant.
   Include each retired name in backticks and identify its replacement or explain
   what to do if there is none. Use a separate migration heading when helpful.
5. Leave a blank line and retain the generated changelog at the end, including
   its version heading, links, entries and order. Keep editorial prose in the
   release draft so regeneration of the release PR cannot overwrite it.

Read each relevant README and SKILL.md at the release commit. Check changes
against the previous published tag. Avoid marketing language, internal jargon,
contrived scenarios and descriptions that reduce a whole skill to one task.
For example, “Information security management, risk treatment, control selection,
internal audits, and certification scope” describes the breadth of ISO 27001.

A domain table looks like this in Markdown.

```markdown
### Management systems and certification

| Skill | What it covers |
| --- | --- |
| [`compliance-iso27001`](https://github.com/magnus919/agent-skills/tree/v0.12.0/compliance-iso27001) | Information security management, risk treatment, control selection, internal audits, and certification scope. |
```

## Prepare and check a draft

Release Please maintains the version and changelog. Merging a release PR creates
a **draft**. Finish that draft before merging another release PR. Use a current
full checkout of main with tags, Python 3.10+, and GitHub CLI authenticated
with repository write access. Run these commands from the repository root.

```sh
git fetch origin main --tags
git switch main
git merge --ff-only origin/main
gh api repos/magnus919/agent-skills/releases --jq '.[] | select(.draft) | [.id,.tag_name,.target_commitish]'
# Set ID to the numeric draft ID shown above.
python3 scripts/release_notes.py inventory "$ID"
```

Use the printed revisions with `git diff PREVIOUS SHA -- PATH` and
`git show SHA:PATH/README.md`. Review the release PR and its CI at the
same commit. Prepend the announcement in the GitHub draft editor and **save
as draft**. Run the check and review the complete text it prints before using the digest.

```sh
python3 scripts/release_notes.py check "$ID"
```

The check compares the latest published stable tag with the draft commit,
including nested skills. It checks the version, section structure, release
links against the Git tree, names of removed skills and unchanged changelog.
Use inline Markdown links to skill directories in the announcement.
The author or reviewer judges accuracy, significance, readability, and
whether each description conveys the full capability. A passing check alone
does not authorize publication.

## Publish and verify

After release approval, set DIGEST to the SHA-256 printed by the check.
Run **Publish reviewed release** on main through Actions or the CLI.

```sh
gh workflow run publish-release.yml --ref main -f release_id="$ID" -f digest="$DIGEST"
```

The workflow checks the live draft again, creates the tag at the reviewed
commit, publishes the reviewed body and verifies the tag. Direct publication through GitHub's editor or
another API client bypasses the workflow. Use the workflow for releases.
If a check fails, inspect the draft, fix it and repeat review. For an existing
tag or interrupted publication, inspect the published state and exact commit
before retrying. If only tag creation succeeded, verify its SHA and the
draft digest before rerunning the workflow. It accepts an existing lightweight
tag only at the reviewed commit. Avoid simultaneous draft edits or tag changes
during publication. GitHub updates the tag and release in separate operations. Never move a published tag to repair the notes.

Verify the public release, changelog and links. To correct prose after
publication, preserve the existing notes, change only the introduction,
and read the release back to confirm the changelog is unchanged.
