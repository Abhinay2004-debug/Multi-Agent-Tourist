# 🚀 Deploying Tourism AI Agent

The easiest way to deploy your Streamlit app is using **Streamlit Community Cloud**. It's free and connects directly to your GitHub repository.

## Prerequisites

1.  **GitHub Account**: You need a GitHub account.
2.  **Project on GitHub**: Your project must be pushed to a public GitHub repository (which we prepared in the previous step).

## Steps to Deploy

1.  **Push to GitHub** (if you haven't already):
    ```bash
    git init
    git add .
    git commit -m "Ready for deployment"
    # Follow GitHub's instructions to push to your new repository
    ```

2.  **Sign up/Login to Streamlit Cloud**:
    *   Go to [share.streamlit.io](https://share.streamlit.io/).
    *   Click "Sign up" or "Log in" and continue with **GitHub**.

3.  **Deploy the App**:
    *   Click the **"New app"** button.
    *   Select **"Use existing repo"**.
    *   **Repository**: Start typing the name of your repo (e.g., `tourism-agent`) and select it from the list.
    *   **Branch**: Leave as `main`.
    *   **Main file path**: Enter `app.py` (this is the most important part!).
    *   Click **"Deploy!"**.

4.  **Wait for Build**:
    *   Streamlit will install the dependencies from `requirements.txt`.
    *   Once finished, your app will be live! You'll get a URL (e.g., `https://tourism-ai-agent.streamlit.app`) that you can share with anyone.

## Troubleshooting

*   **ModuleNotFoundError**: If the app fails saying a module is missing, ensure it is listed in `requirements.txt`.
*   **White Screen**: If the app loads but is blank, check the "Manage app" logs in the bottom right corner of the Streamlit dashboard.

## 📤 How to Submit/Share

Once you have deployed, you will need two links to share with your company:

1.  **GitHub Repository Link**:
    *   Go to your repository page on GitHub.
    *   Copy the URL from your browser address bar.
    *   Format: `https://github.com/<your-username>/<your-repo-name>`

2.  **Live App Link**:
    *   After deploying on Streamlit Cloud, you will see your app running.
    *   Copy the URL from your browser address bar.
    *   Format: `https://<your-repo-name>.streamlit.app` (or similar)

**Tip**: Test both links in an "Incognito" or "Private" window to make sure they are publicly accessible!

## 🔓 Making Links Public

To ensure everyone (including your company) can access these links:

1.  **GitHub**: When creating your repository, make sure to select **Public** (not Private).
    *   If you already created it as Private, go to **Settings** > **General** > **Danger Zone** > **Change repository visibility** and switch to **Public**.

2.  **Streamlit**: Streamlit apps deployed from public repositories are **public by default**. Anyone with the link can view them.
