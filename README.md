# S.K. Jewellers, Meerut - website

One file website: `index.html` (gold and silver rates, photo collection, calculator, contact, QR codes).

## Put it live on GitHub Pages (free)
1. Sign in at github.com, click **New repository**. Name it e.g. `sk-jewellers`, set **Public**, click **Create repository**.
2. Click **uploading an existing file**, drag `index.html` and `rates.js` in, then click **Commit changes**.
3. Go to **Settings > Pages**. Under **Build and deployment** choose **Deploy from a branch**, branch **main**, folder **/ (root)**, click **Save**.
4. Wait 1-2 minutes. Your website is at `https://YOUR-USERNAME.github.io/sk-jewellers/`.
5. Open that address on a phone and check the Visit tab: the QR code there now points to your website.

## Update the daily rates
Open `rates.js` on GitHub, click the pencil icon, change the two numbers and click **Commit changes**:

    window.SK_RATES = { gold24: 128010, silver999: 154300 };

- `gold24` = 24K gold per 10 g
- `silver999` = silver 999 per kg
Digits only, no commas. 22K, 18K and silver per 10 g are worked out automatically. The site shows the new rates in 1-2 minutes.

## Other things you can edit in `index.html`
- Phone numbers and WhatsApp number: search `918445697171` and `918273151902`.
- Address: search `Shajahan Colony`.
- Team names: search `Our team`.

## Good to know
- Live movement of the prices on the page is simulated around the two numbers above. It is not a market feed.
- Needs internet for the 3D coins (three.js from cdnjs).

## Automatic daily update from Goodreturns (optional)
Files: `update_rates.py` (repository root) and `.github/workflows/update-rates.yml`.
1. In your repository click **Add file > Create new file**, type `update_rates.py`, paste the file contents, commit.
2. Create another new file named exactly `.github/workflows/update-rates.yml` (typing the slashes creates the folders), paste the contents, commit.
3. Open the **Actions** tab, choose **Update daily rates**, click **Run workflow** to test. A green tick means it worked; open `rates.js` to see the new numbers.
4. After that it runs by itself every day at 10:00 AM India time. If Goodreturns cannot be read, the old rates stay and the run shows a warning.
You can still edit `rates.js` by hand at any time.
