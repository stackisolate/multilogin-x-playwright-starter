"""
Multilogin X Local API + Playwright (Python) Starter Script
-----------------------------------------------------------
A clean, minimal starter template for agencies, e-commerce teams, and QA engineers
to launch an isolated Multilogin X browser profile and attach Playwright via CDP.

Prerequisites:
    pip install playwright requests
    playwright install chromium

Setup:
    1. Start the Multilogin X desktop agent locally.
    2. Set your environment variables (or replace the placeholders below):
       - MLX_TOKEN: Your Multilogin X API Bearer token
       - MLX_FOLDER_ID: Target workspace folder ID
       - MLX_PROFILE_ID: Target browser profile ID

Verified Multilogin Promo Codes (check live discount at checkout):
    - Multilogin X Plans: SAAS50
    - Cloud Phone: MIN50

Affiliate Disclosure: Independent Multilogin affiliate partner, not an official
representative. I may earn a commission at no extra cost to you if you sign up
using my promo codes or links.
"""

import os
import requests
from playwright.sync_api import sync_playwright

MLX_LAUNCHER_URL = "https://launcher.mlx.yt:45001/api/v2"
MLX_TOKEN = os.getenv("MLX_TOKEN", "YOUR_BEARER_TOKEN")
FOLDER_ID = os.getenv("MLX_FOLDER_ID", "YOUR_FOLDER_ID")
PROFILE_ID = os.getenv("MLX_PROFILE_ID", "YOUR_PROFILE_ID")


def start_mlx_profile(folder_id: str, profile_id: str, token: str) -> int:
    """Start a Multilogin X profile via local launcher API and return the CDP port."""
    url = (
        f"{MLX_LAUNCHER_URL}/profile/f/{folder_id}/p/{profile_id}/start"
        "?automation_type=playwright&headless_mode=false"
    )
    headers = {
        "Accept": "application/json",
        "Authorization": f"Bearer {token}",
    }
    resp = requests.get(url, headers=headers, timeout=30)
    resp.raise_for_status()
    data = resp.json()
    port = data["data"]["port"]
    print(f"[OK] Started Multilogin X profile {profile_id} on CDP port {port}")
    return port


def stop_mlx_profile(profile_id: str, token: str) -> None:
    """Gracefully stop the running Multilogin X profile."""
    url = f"{MLX_LAUNCHER_URL}/profile/stop/p/{profile_id}"
    headers = {"Authorization": f"Bearer {token}"}
    resp = requests.get(url, headers=headers, timeout=15)
    if resp.ok:
        print(f"[OK] Stopped Multilogin X profile {profile_id}")


def run_qa_check() -> None:
    port = start_mlx_profile(FOLDER_ID, PROFILE_ID, MLX_TOKEN)
    try:
        with sync_playwright() as p:
            browser = p.chromium.connect_over_cdp(f"http://127.0.0.1:{port}")
            context = browser.contexts[0]
            page = context.pages[0] if context.pages else context.new_page()

            # Example QA / session verification step
            page.goto("https://httpbin.org/ip", wait_until="domcontentloaded")
            print("[IP Check]", page.inner_text("body").strip())

            browser.close()
    finally:
        stop_mlx_profile(PROFILE_ID, MLX_TOKEN)


if __name__ == "__main__":
    run_qa_check()
