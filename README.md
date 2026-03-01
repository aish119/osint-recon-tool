# OSINT Recon Tool

## Description
A Python-based OSINT (Open Source Intelligence) reconnaissance tool that
automates the process of gathering publicly available information on a
domain or IP address. Enter a target and the tool will resolve its hostname,
geolocate it, and check it against a live threat intelligence database —
making it faster and simpler to investigate suspicious domains or IPs.

## Features
- **Stage 1 — Recon:** Accepts a domain or IP address, resolves the IP,
  and retrieves the hostname using forward and reverse DNS lookup.

- **Stage 2 — Geolocation:** Queries IPinfo.io to retrieve the city, region,
  country, and location coordinates of the target IP.

- **Stage 3 — Threat Intelligence:** Checks the target IP against AbuseIPDB
  and returns an abuse confidence score, total reports, and a verdict on
  whether the IP poses a threat.

## Installation
1. Make sure Python 3 is installed on your machine.

2. Install the required library:
```bash
pip install requests
```

3. Sign up for a free API key at https://abuseipdb.com

4. Create a file called `config.py` in the project folder and add:
```python
ABUSEIPDB_KEY = "your_api_key_here"
```

5. Clone or download this repository to your machine.

## Usage
Run the tool from your terminal:
```bash
python recon.py
```
When prompted, enter a domain name or IP address. The tool will automatically return:
- IP address and hostname
- City, region, country, and coordinates
- Abuse confidence score and total reports
- A verdict on whether the IP is considered a threat

## Disclaimer
This tool is intended for educational purposes only. It is designed to
query publicly available data and should only be used on systems you own
or have explicit permission to investigate. The author is not responsible
for any misuse of this tool. Always ensure you are complying with the laws
and regulations in your jurisdiction before conducting any reconnaissance.
Built by Aishwarya Lalithkumar | Python | Cybersecurity