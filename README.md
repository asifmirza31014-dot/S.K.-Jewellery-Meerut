# S.K. Jewellers, Meerut - website (version 3)

## Files
- `index.html` - the website
- `site-data.json` - address, phone numbers, team names, offer text and the list of photos (the Owner panel edits this)
- `photos/` - all jewellery photos
- `rates.js` - daily gold and silver rates (written by the hourly job, do not upload your old copy over it)
- `update_rates.py` + `.github/workflows/update-rates.yml` - hourly rate job (gold: Goodreturns Meerut, silver: Shriram Finance Meerut)

## Upload
In your repository: Add file > Upload files. Drag in `index.html`, `site-data.json`, `update_rates.py` and the whole `photos` folder. Commit.
Do NOT upload `rates.js` again.

## Owner panel (add or remove photos, change address and numbers)
1. Create a GitHub token: GitHub > your profile picture > Settings > Developer settings > Personal access tokens > Fine-grained tokens > Generate new token.
   - Repository access: Only select repositories > S.K.-Jewellery-Meerut
   - Permissions > Repository permissions > Contents: Read and write
   - Choose an expiry (for example 1 year), Generate, and copy the token (starts with github_pat_). Never share it with anyone.
2. Open your website address followed by `#admin`, or tap "Owner login" at the bottom of the Visit tab.
3. First time only: choose a username and password and paste the token. The token is stored on that phone, locked with your password.
4. Next time: log in with the username and password.
5. Add photos with the file picker, tap the cross to remove, edit the shop details, then Save. Changes show for everyone in about 1-2 minutes.
If you forget the password: use "Set up again" and paste a token again (make a new one if you lost it).
To stop all access at any time: delete the token in GitHub (Settings > Developer settings).
