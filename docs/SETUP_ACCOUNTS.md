# Setting up accounts (sign-in) for Starvane

The game now has a small server part (`worker/index.js`) that runs on your Cloudflare Worker.
It handles sign-in with **email + password**, **Google** and **Facebook**, and stores each player's
**username** (unique) and **kingdom name** in a Cloudflare **D1** database.

Do the steps in this order. Email sign-in works after steps 1–3; Google and Facebook are optional extras.

---

## 1. Create the database (once)

1. In Cloudflare, open **Storage & databases → D1 SQL database → Create database**.
2. Name it `starvane-db` and create it.
3. Copy its **Database ID** (a long code like `a1b2c3d4-...`).
4. On GitHub, open `wrangler.jsonc`, click the ✏️ pencil, and replace
   `PASTE-YOUR-D1-DATABASE-ID-HERE` with your Database ID. Commit.

The tables are created automatically the first time someone opens the game.

## 2. Upload the new files to GitHub

| File | Where |
|---|---|
| `worker/index.js` | new folder `worker` at the top level |
| `wrangler.jsonc` | top level (replace — but keep your Database ID from step 1!) |
| `.assetsignore` | top level (keeps the server code and tools from being downloadable) |
| `index.html` | top level (replace) |
| `art/preview.html` | `art` folder (replace) |

> Tip: upload `wrangler.jsonc` from the zip **first**, then paste the Database ID into it on GitHub (step 1.4), so it isn't overwritten.

## 3. Check it works

1. Wait for the new deployment in Cloudflare (**Deployments** tab, "Success").
2. Open the game → **New here? Create an account** → enter an email and a password (8+ characters).
3. Pick a username and kingdom name → **Found my kingdom**.
4. Reload: it should say "Welcome back" and go straight in.

If the sign-in screen shows "Preview: sign-in is simulated", the server isn't running yet — check the build log.

---

## 4. Google sign-in (optional)

1. Go to **console.cloud.google.com** → create a project, e.g. "Starvane".
2. **APIs & Services → OAuth consent screen** (or "Google Auth Platform"):
   - User type **External**, app name **Starvane**, your support email.
   - Scopes: the basic ones (`openid`, `email`, `profile`) — no review needed for these.
   - When ready for everyone, press **Publish app** (in "Testing" only listed test users can sign in).
3. **Credentials → Create credentials → OAuth client ID → Web application**:
   - **Authorized redirect URI:** `https://starvane.foxfrosted.workers.dev/api/auth/google/callback`
     (add one more later for your own domain, e.g. `https://starvane.com/api/auth/google/callback`).
4. Copy the **Client ID** and **Client secret**.
5. In Cloudflare: **starvane → Settings → Variables and Secrets → Add**, type **Secret**:
   - `GOOGLE_CLIENT_ID` = the Client ID
   - `GOOGLE_CLIENT_SECRET` = the Client secret
6. Reload the game: the **Continue with Google** button appears automatically.

## 5. Facebook sign-in (optional)

1. Go to **developers.facebook.com → My Apps → Create app**, use case **"Authenticate and request data from users with Facebook Login"**.
2. In **Facebook Login → Settings**, add the **Valid OAuth Redirect URI**:
   `https://starvane.foxfrosted.workers.dev/api/auth/facebook/callback`
3. In **App settings → Basic**, copy the **App ID** and **App secret**.
   To switch the app to **Live** (so everyone can use it), Facebook requires a **privacy policy URL**
   and a **data deletion** URL or instructions.
4. In Cloudflare add two more **Secrets**: `FACEBOOK_APP_ID` and `FACEBOOK_APP_SECRET`.
5. Reload the game: the **Continue with Facebook** button appears.

---

## How it works (for reference)

- **Passwords** are never stored — only a salted PBKDF2-SHA256 hash (100,000 rounds).
- **Sessions** are random tokens in a secure, HttpOnly cookie; the database stores only a hash of each token.
  "Keep me signed in" = 30 days; otherwise the session ends when the browser closes.
- **Brute-force protection:** after 8 wrong passwords for one email (or 30 from one connection) in 15 minutes, sign-in pauses.
- **Same email = same account:** signing in with Google or Facebook using an email that already has an account links them.
- **Usernames** are unique (case-insensitive), 3–16 letters, numbers or `_`. Kingdom names don't need to be unique.
- **Guests** are saved on their device only.
- **Island saves:** each signed-in player's island (buildings and positions, levels, timers, resources, storage, quests, gifts, orders) is saved as one document in the `saves` table — automatically a few seconds after every change, every 30 seconds, and when the page is closed. Timers use real clock time, so upgrades and baking finish while the player is away. Guests get the same save on their device.

### Still to do before a public launch
- **Privacy policy & Impressum** (you now store email addresses — required under GDPR).
- **"Forgot password"** emails (needs an email service, e.g. Cloudflare Email Service).

