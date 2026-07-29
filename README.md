# KENOBE - Ruijie Voucher Scanner v6.0

Ruijie Portal WiFi Voucher Scanner

---

## Requirements

| Dependency | Purpose |
|---|---|
| Python 3.13 | Required runtime |
| aiohttp | Async HTTP requests |
| opencv-python-headless | Image processing |
| ddddocr | CAPTCHA solving |
| numpy | Image manipulation |
| requests | Portal discovery |
| urllib3 | Warning suppression |

---

## Installation

```bash
sudo add-apt-repository -y ppa:deadsnakes/ppa
sudo apt update
sudo apt install python3.13 python3.13-venv

python3.13 -m venv venv
source venv/bin/activate

pip install aiohttp opencv-python-headless ddddocr numpy requests urllib3
