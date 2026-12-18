# Shekel Tracker

A household grocery spending tracker for Hebrew receipts. It runs on a Raspberry Pi 5 with a single Flask service and a local SQLite database. The iPhone-friendly web interface works in Hebrew (right to left) and English.

Add a receipt by taking a photo, selecting one from your library, or entering the items manually. Review the supermarket, purchase date, products, quantities, prices, and discounts before saving. Enter the **extended line price before the line discount**. For example, two items at ₪5 each with a ₪1 discount have a line price of ₪10 and a line discount of ₪1. Enter a separate receipt-wide discount only if it has not already been applied to individual lines. A mismatch requires an explicit confirmation and appears as a separate adjustment in the reports. Price history shows the price per unit after the line discount, before receipt-wide discounts.

The Overview groups spending by month, category, and supermarket. Receipts shows the saved details. Products lets you search previously purchased names and view prices across stores and dates. The tracker groups names using Unicode normalization, whitespace and punctuation cleanup, and case folding. It retains the original receipt wording and remembers the category of each normalized product.

## Develop locally

Use Python 3.12. From the checkout:

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install --only-binary=:all: -r requirements.txt
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/flask --app shekel run --host 127.0.0.1 --port 8765
```

Open `http://127.0.0.1:8765`. The development database is created under `data/`. Manual receipt entry, reporting and price history work without Azure. Use `SHEKEL_DATABASE` to point at a different database. Keep unauthenticated development on loopback.

## Configure Azure receipt scanning

Create an Azure AI Document Intelligence resource. Provide its HTTPS resource endpoint and access key using `AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT` and `AZURE_DOCUMENT_INTELLIGENCE_KEY`. On the Pi, enter them in `/srv/shekel/tracker.env`. For local development, export them securely before starting Flask. Keep the key out of Git, logs, and client-side code.

- OpenCV reduces shadows and noise, enhances local contrast, looks for receipt corners, corrects perspective, and estimates rotation. iPhone JPEG and HEIC are supported alongside PNG and WebP. Photograph the whole receipt in even light for best results.
- The primary request uses Azure Document Intelligence **`prebuilt-receipt` v4.0**, REST API version `2024-11-30`. Structured Hebrew recognition varies with model language coverage and receipt layout. The app also parses Hebrew OCR text and can issue a second request to Azure `prebuilt-read` when receipt analysis yields no line items. Check live accuracy by scanning representative receipts from your stores and comparing quantities, discounts and totals before saving.
- The processed photo leaves the Pi for Azure. The app stores only the reviewed data and strips photo metadata during preprocessing. Review your Azure resource's regional, retention, and cost settings before scanning personal receipts. Manual entry keeps receipt details entirely on the Pi.
- The provider adapter lives in `shekel/ocr.py`. An alternative implements `extract(jpeg_bytes)` and returns the same editable draft, with money in shekels and date in ISO format. Set the app factory's `OCR_PROVIDER` config to the provider factory to wire it in. Storage uses integer agorot, while quantities preserve up to three decimal places.

## Deploy on Raspberry Pi 5

Use 64-bit Raspberry Pi OS or another 64-bit Debian-based OS, Docker Engine with Compose v2, and a private Tailscale network. Set up Git and keep your checkout separate from persistent state. An SSD is preferable for long-term database storage.

Run these commands on the Pi from the checkout as the deployment user. This account needs access to Docker. Docker access grants administrative control of the Pi, so use a dedicated trusted host and keep the deployment repository private.

```sh
sudo install -d -m 0750 -o "$(id -u)" -g "$(id -g)" /srv/shekel
sudo install -d -m 0700 -o 10001 -g 10001 /srv/shekel/data /srv/shekel/backups
umask 077
cp -n .env.example /srv/shekel/tracker.env
chmod 600 /srv/shekel/tracker.env
```

Edit `/srv/shekel/tracker.env` with a random unique password at least 16 characters long (for example, generate one with `openssl rand -hex 24`). Add the Azure settings if using scanning. Compose requires authentication and binds its HTTP port to Pi loopback.

```sh
bash deploy/pi-release.sh "$(git rev-parse HEAD)"
curl --fail http://127.0.0.1:8765/healthz
sudo tailscale serve --bg http://127.0.0.1:8765
tailscale serve status
```

Enable HTTPS certificates for the tailnet when prompted. Limit access to the Pi using your tailnet policy. Use Tailscale **Serve** for private access, and leave the Pi's router ports closed. The app prompts for the username and password from `tracker.env` over HTTPS. On the iPhone, join the same tailnet, open that HTTPS address in Safari, and choose **Share → Add to Home Screen**. Receipt data is kept out of the offline cache and the installed app needs a connection to the Pi.

## GitHub Actions

The workflow tests Python and builds the container on hosted x86-64 and ARM64 runners. A successful push to `main` then deploys on a repository-scoped ARM64 runner on the Pi.

1. Keep the GitHub repository private. Protect `main` and restrict the `raspberry-pi` Actions environment to that branch. Restrict who can change workflows and who can access the Pi runner.
2. Under the repository's **Settings → Actions → Runners**, register a Linux ARM64 runner on the Pi with the custom label `shekel-pi`. Run it as a service under the deployment account used above. Keep the runtime configuration on the Pi.
3. Push the initial commit to `main`. The workflow builds the commit-tagged image, takes a SQLite backup if the existing service is running, switches the container, waits for health, and restores the previous image if startup fails. Keep the previous local release image available for rollback.

Only the deployment job uses the Pi runner. Pull requests run checks on GitHub-hosted runners. The database and backups live under `/srv/shekel` outside the Git checkout and container filesystem.

## Back up and restore

The release script takes a pre-deployment backup. Take periodic backups even when the code has not changed:

```sh
export SHEKEL_CONFIG=/srv/shekel/tracker.env
export SHEKEL_IMAGE="$(cat /srv/shekel/active-image)"
docker compose --project-name shekel-tracker exec -T tracker \
  flask --app shekel backup "/backups/manual-$(date -u +%Y%m%dT%H%M%SZ).sqlite3"
```

Backups use SQLite's online backup API and pass an integrity check. Copy them to a private, encrypted off-device destination and keep multiple versions. To restore, stop the service with `docker compose --project-name shekel-tracker stop tracker`. Move the current database and any `-wal` or `-shm` sidecars together to a separate protected directory. Install the chosen backup as `/srv/shekel/data/shekel.sqlite3` with owner/group `10001:10001` and mode `0600`. Restart with `docker compose --project-name shekel-tracker up -d --no-build --wait` and verify the latest expected receipt in the application. Keep `SHEKEL_CONFIG` and `SHEKEL_IMAGE` exported for these commands.
