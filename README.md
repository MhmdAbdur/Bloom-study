# Bloom Study

A small, responsive study-space web application built with Python and Flask. It gives students three useful sections: an overview dashboard, a task planner, and study resources. Planner tasks are saved in the browser with local storage.

## Run locally

Requires Python 3.10 or newer.

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open http://localhost:8000. The app listens on port 8000 and Waitress serves it so the same startup command works on Azure App Service.

## GitHub setup

Create an empty GitHub repository, then from this folder run:

```bash
git init
git add .
git commit -m "Build Bloom Study web app"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

## Create and connect Azure App Service

1. In Azure Portal create a Linux Web App using **Code**, **Python 3.12**, and a region and plan available to your subscription. A free or low-cost plan may not be available in every region.
2. Set the application startup command to `python app.py` in **Configuration → General settings → Startup Command**. In **Configuration → Application settings**, add `SCM_DO_BUILD_DURING_DEPLOYMENT` with value `true` so App Service installs packages from `requirements.txt` during deployment. The included `startup.txt` documents the startup command.
3. In the Web App's **Overview**, copy its **Publish Profile**. Treat this file as a password; do not commit it.
4. In GitHub repository **Settings → Secrets and variables → Actions**, add repository secret `AZURE_WEBAPP_PUBLISH_PROFILE` with the full publish profile XML. Add repository variable `AZURE_WEBAPP_NAME` with the exact Web App name.
5. Push to `main` or manually run **Build and deploy Bloom Study to Azure** from the repository's Actions tab. The workflow installs requirements and deploys the checked-out app to App Service.
6. Wait for the workflow to succeed, then open `https://YOUR-WEBAPP-NAME.azurewebsites.net` and try Overview, My planner, and Resources.

The assignment's Deployment Center can also connect a repository and generate a workflow. If using that route, follow the portal's prompts and avoid maintaining two competing deploy workflows. This repository includes its own GitHub Actions workflow for a repeatable setup.

## Demonstrate automatic deployment

After the first successful deployment, make a small visible edit (for example, change the dashboard greeting in `templates/index.html`), commit and push it to `main`. GitHub Actions runs on every push to `main`; after it succeeds, refresh the public URL and confirm the new greeting. Save a screenshot of the successful Actions run and the updated live page for submission. The app already displays a `v2.0` update note as an example visible update.

**Why does the update happen automatically?** The workflow listens for pushes to `main`. Each push triggers GitHub Actions to check out the new source, install dependencies, and deploy it to the configured Azure App Service using the repository's publish-profile secret. No second manual deployment in the Azure Portal is needed.

## Assignment evidence checklist

- [ ] App runs locally and all three sections work.
- [ ] Source, README, and workflow are committed in the GitHub repository.
- [ ] Azure Web App is running and its public URL opens.
- [ ] GitHub Actions deployment run succeeds.
- [ ] A follow-up commit triggers a second successful run and the live update is visible.
- [ ] Screenshots of the successful runs and public page are saved for submission.

## Project structure

```text
app.py
templates/       Flask pages: overview, planner, resources
static/          responsive styling and planner interactions
.github/workflows/azure-webapp.yml
requirements.txt
startup.txt
README.md
```
