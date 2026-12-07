# FandanGO - Example plugin

[![OSV Scanner](https://github.com/FragmentScreen/fandanGO-example/actions/workflows/osv-scanner.yml/badge.svg)](https://github.com/FragmentScreen/fandanGO-example/actions/workflows/osv-scanner.yml)

Example FandanGO plugin for a facility. Automates metadata collection from facility LIMS, generates structured JSON files, and transfers metadata to ARIA.

## Installation

Install FandanGO as explained in the [FandanGO Core documentation](https://github.com/FragmentScreen/fandanGO-core)

Install the `fandanGO-example` plugin into your FandanGO environment once:

```bash
git clone https://github.com/FragmentScreen/fandanGO-example.git

fandango install-plugin --plugin fandanGO-example
```

Set up your `plugin.cfg` and `.env` files based on the provided templates.

## Usage

1. Create a new FandanGO project:

   ```bash
   fandango create-project --name <project_name>
   ```

2. Check it was created:

   ```bash
   fandango list-projects
   ```

3. Link this project to the `fandanGO-example` plugin:

   ```bash
   fandango link-project --name <project_name> --plugin fandanGO-example
   ```

4. Check which "actions" can be executed for this project:

   ```bash
   fandango execute --name <project_name> --help
   ```

5. Generate project metadata from the LIMS system (will create `metadata.json` file):

   ```bash
   fandango execute --name <project_name> --action generate-metadata --lims-project-id 227
   ```

6. Inspect our project outputs:

   ```bash
   fandango execute --name <project_name> --action print-project
   ```

7. Send the previous file (`metadata.json`) to ARIA (e.g. for visit ID 2):

   ```bash
   fandango execute --name <project_name> --action send-metadata --visit-id 2
   ```

## Security Scanning

This repo uses [OSV Scanner](https://github.com/google/osv-scanner) for vulnerability detection.

**When it runs:**

- Daily at 03:00 UTC (full scan)
- On PRs targeting main (changed deps only)
- On push to main (full scan)

**If vulnerabilities are found:**

1. Check the [Security tab](../../security) for alerts
2. To ignore false positives, add entries to `osv-scanner.toml`:

   ```toml
   [[IgnoredVulns]]
   id = "GHSA-xxxx-xxxx-xxxx"
   reason = "Justification"
   ```

**References:**

- [OSV Scanner docs](https://google.github.io/osv-scanner/)
- [GitHub Action](https://github.com/google/osv-scanner-action)
- [OSV Database](https://osv.dev/)
