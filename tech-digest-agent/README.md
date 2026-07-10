# Weekly Tech & AI Digest Agent

A Claude Code agent that gathers the week's most important AI and IT industry
news and produces a clean, self-contained HTML digest — new model releases,
research, enterprise IT trends, partnerships/funding/M&A, and notable product
launches. Runs on a weekly schedule via GitHub Actions, or on demand.

## What it does

Every run, the agent (instructed by [`CLAUDE.md`](./CLAUDE.md)):

1. Reads the curated source list in [`sources.md`](./sources.md).
2. Researches the last 7 days of news via `WebFetch`/`WebSearch` against those
   sources plus general web search.
3. Groups findings into four sections: AI Models & Research, Enterprise IT &
   Infrastructure, Partnerships/Funding/M&A, and Notable Launches.
4. Calls out cross-cutting trends rather than just listing headlines.
5. Writes a single self-contained HTML file to `digests/YYYY-MM-DD.html`.
6. Regenerates `index.html` to list all digests, newest first, with a
   one-sentence teaser for each.

## Running on demand

From the `tech-digest-agent/` directory (requires the
[Claude Code CLI](https://docs.claude.com/en/docs/claude-code) and an
`ANTHROPIC_API_KEY` in your environment):

```bash
./scripts/run_digest.sh
```

This creates `digests/` and `logs/` if they don't exist, runs the agent
headlessly, and writes the run log to `logs/last_run.json`. The new digest
file and updated `index.html` will appear once the run completes — review and
commit them as you would any other change.

## Weekly schedule

[`../.github/workflows/weekly-digest.yml`](../.github/workflows/weekly-digest.yml)
(at the repo root, since GitHub Actions only reads workflows from the
repository's top-level `.github/workflows/` directory) runs the digest every
**Monday at 08:00 UTC** and commits the result back to the repo automatically.
You can also trigger it manually any time from the **Actions** tab via
`workflow_dispatch` ("Run workflow") for an on-demand run outside the
schedule.

The workflow needs an `ANTHROPIC_API_KEY` repository secret — see below.

## Adding or removing sources

Edit [`sources.md`](./sources.md). It's read fresh on every run, so no code
changes are needed — add a link under the relevant category, or delete a line
to drop a source.

## Viewing digests

- Open `index.html` locally in a browser to see all digests, newest first.
- Or, if GitHub Pages is enabled for this repo (see below), view it at your
  Pages URL, e.g. `https://<username>.github.io/<repo>/tech-digest-agent/`.

### Enabling GitHub Pages

The workflow includes a `deploy-pages` job that attempts to publish this
directory automatically, but GitHub requires Pages to be turned on once per
repo before Actions can deploy to it:

1. Go to **Settings → Pages** in the GitHub repo.
2. Under **Build and deployment → Source**, select **GitHub Actions**.
3. Re-run the workflow (or wait for the next scheduled run) — the digest will
   then be published automatically after each run.

If Pages isn't enabled, the deploy step is skipped without failing the rest
of the workflow, so digest generation and commits still happen normally — but
the Pages job's summary will tell you it's not set up yet.

**Where to find the link:** after any run, open that run in the **Actions**
tab — the `deploy-pages` job's **Summary** shows either a direct link to the
published digest webpage, or a reminder to enable Pages if it isn't on yet.
This is the fastest way to get a rendered, clickable webpage rather than a raw
HTML file — a plain download of the `.html` file also opens fine in any
browser, but Pages gives you a stable, shareable URL that updates every week
automatically.

## Setup checklist

- [ ] Add `ANTHROPIC_API_KEY` as a repository secret (**Settings → Secrets and
      variables → Actions → New repository secret**).
- [ ] (Optional) Enable GitHub Pages as described above.
- [ ] Trigger a manual run from the Actions tab to generate the first digest,
      or run `./scripts/run_digest.sh` locally.
