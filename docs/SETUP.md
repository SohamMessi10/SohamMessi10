# Profile maintenance

The profile is self-contained: static proof cards, readable Markdown, and paired daily-generated contribution cards. SVG images use inline CSS cursor, status and chart animations and a reduced-motion override. No JavaScript or remote assets are required. GitHub may cache images or suppress some animation depending on the client.

## First live refresh (review branch and production)

1. In GitHub profile settings, enable private contribution visibility if desired. Only counts are intended for publication.
2. Create a personal access token (classic) with the minimal `read:user` scope. GitHub documents this scope for contributions including private/internal repositories: https://docs.github.com/en/graphql/reference/users#contributionscollection. Token visibility, account settings and organization policies can affect the totals. Do not grant broad repository permissions just to populate a profile.
3. Save it as the repository Actions secret `PROFILE_TOKEN` under Settings → Secrets and variables → Actions. Do not commit the token or send it in chat.
4. A trusted push to the proof-of-work-readme branch also refreshes its own card for review, without changing main. After the branch is merged, manually run **Refresh profile cards** from Actions on main, then review the totals against the GitHub profile. Scheduled runs refresh once daily.
5. If no token is set, the refresh fails without replacing the previous card. No fake numbers are used.

The API query asks only for dates and contribution counts, with no repository details. The daily graph displays combined public and available private counts; it does not separate or add a private count twice. The query uses UTC dates. The current streak treats an empty current day as incomplete. No raw private repository data or API payload is written. The refresh job only commits the two generated activity SVGs and runs on main after a scheduled or manual trigger, or on the dedicated review branch after a trusted push or manual dispatch. It never uses the secret on pull_request events.

## Local review

```sh
node scripts/render_static.mjs
python3 -m unittest discover -s tests -v
python3 scripts/render_activity.py --sample
```

Open docs/sample/contributions-3d-dark.svg or its light counterpart to see a labeled demonstration (never used in README). Edit scripts/render_static.mjs and README together, then regenerate static cards when updating project measurements; benchmark claims should keep their sources and limitations. The README uses native picture sources with a v=2 cache key; increment it when revising styling. GitHub client rendering and cache behavior may vary. The static proof cards report the documented figures verified on December 6, 2026; they are not automatically rerun.
