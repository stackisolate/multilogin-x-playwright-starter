# Multilogin X + Playwright (Python) Automation Starter

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/stackisolate/multilogin-x-playwright-starter/blob/main/multilogin_x_api_diagnostics.ipynb)
[![Open Cost Planner in Colab](https://img.shields.io/badge/Open%20Cost%20Planner%20in%20Colab-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/stackisolate/multilogin-x-playwright-starter/blob/main/multilogin_workspace_cost_planner.ipynb)
[![Website](https://img.shields.io/badge/Interactive%20Hub-stackisolate.github.io-10b981)](https://stackisolate.github.io/)
[![LinkedIn](https://img.shields.io/badge/Author-Vuong%20Le-0A66C2)](https://www.linkedin.com/in/antidetect-promo-code/)

Production-ready starter template and Google Colab diagnostic notebook for connecting **Python + Playwright** to the **Multilogin X Local Launcher API v2** over Chrome DevTools Protocol (CDP).

Built for digital agencies, e-commerce operations teams, and QA engineers running isolated multi-account browser workflows.

## Quickstart

```bash
pip install -r requirements.txt
playwright install chromium

export MLX_TOKEN="YOUR_BEARER_TOKEN"
export MLX_FOLDER_ID="YOUR_FOLDER_ID"
export MLX_PROFILE_ID="YOUR_PROFILE_ID"

python multilogin_playwright_starter.py
```

## Included Files
- `multilogin_playwright_starter.py` — Starts an isolated Multilogin X profile via Local API v2, connects Playwright over CDP, checks workspace IP health, and stops the profile cleanly.
- `multilogin_x_api_diagnostics.ipynb` — Runnable **Google Colab** diagnostic notebook for validating proxy latency and generating your local Multilogin X API config.
- `multilogin_workspace_cost_planner.ipynb` — Runnable **Google Colab** workspace sizing and proxy cost planner notebook.
- `requirements.txt` — Minimal pinned dependencies (`playwright`, `requests`).

## Interactive Tools & Verified Multilogin Promo Codes
Visit **[stackisolate.github.io](https://stackisolate.github.io/)** for the interactive Multilogin Workspace Estimator, Playwright/Selenium/Node.js Code Generator, and 6-slide Account Isolation Playbook (PDF).

Verified checkout codes for new workspaces:
- **Multilogin X Plans:** `SAAS50`
- **Multilogin Cloud Phone:** `MIN50`

*(Promotional discount rates vary by active Multilogin campaign — confirm the live discount directly at checkout before paying.)*

## Author & Community
- **LinkedIn Profile (15.6K+ followers):** [Vuong Le](https://www.linkedin.com/in/antidetect-promo-code/)
- **LinkedIn Newsletter:** [Antidetect Deals & Codes](https://www.linkedin.com/newsletters/antidetect-deals-codes-7488582864951943169/)

<sub>**Affiliate Disclosure:** StackIsolate / Vuong Le is an independent affiliate partner of Multilogin, not an official representative or reseller. I may earn a commission at no extra cost to you if you purchase using my links or promo codes.</sub>
