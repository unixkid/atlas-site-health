# ATLAS Site Health Monitor
A small SRE portfolio project using Python and GitHub Actions. Checks public HTTP endpoints every six hours and reports status and response time. No external dependencies or cloud credentials required.

## Run locally
Requires Python 3.10 or newer. Edit `sites.json` with public HTTPS URLs you own or are authorized to monitor, then run `python monitor.py`. The report is saved to `health-report.md`. A failed check produces a nonzero exit code.

## Deploy on GitHub
Create a repository named `atlas-site-health`. Upload all files, including `.github/workflows/health.yml`, to its root. Open Actions > Site health check > Run workflow. View the run summary for results. Scheduled workflows may be delayed or disabled by GitHub. Free usage limits depend on repository visibility and plan.

## Limitations
A failed probe is not proof of an outage. Response time is measured through receipt of response headers, including redirects and connection setup. This is a periodic synthetic check, not continuous production monitoring. Use only public, authorized endpoints; never commit secrets or employer data.
