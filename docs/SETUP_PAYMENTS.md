# Switching on password-reset emails, Stargem payments and the legal pages

Everything is already built. These steps only connect your own accounts. Until you do them, the game simply says
"not switched on yet" for those buttons, and everything else keeps working.

All secrets go into **Cloudflare → Workers & Pages → starvane → Settings → Variables and Secrets → Add** (type: **Secret**).

---

## 1. Fill in the legal pages (do this before launch)

Open `imprint.html`, `privacy.html` and `terms.html` and replace every yellow placeholder:

- `[Your full name]` / `[Ihr vollständiger Name]` / `[Tu nombre completo]`
- the street address (a German Impressum needs a real postal address, not a P.O. box)
- `[contact@your-domain.com]`

Each page has English, German and Spanish. These are solid starting texts, but they are not legal advice; have them
checked if you can (for example by an IT-law service).

---

## 2. Password-reset emails (Resend)

1. Create a free account at **resend.com**.
2. **Domains → Add domain**: add a domain you own and add the DNS records Resend shows you. Wait until it says *Verified*.
   (Without your own domain, Resend can only send to your own email address, which is fine for testing.)
3. **API Keys → Create API key** (permission: *Sending access*). Copy it.
4. In Cloudflare add two secrets:
   - `RESEND_API_KEY` = the key
   - `MAIL_FROM` = `Starvane <noreply@your-domain.com>`
5. Test: on the sign-in screen tap **Forgot your password?**, enter your email, and open the link in the email.

---

## 3. Stargem payments (Stripe)

1. Create an account at **stripe.com** and complete the business details (needed before real payouts).
2. Stay in **Test mode** first (toggle at the top right of the Stripe dashboard).
3. **Developers → API keys**: copy the **Secret key** (`sk_test_…`).
4. **Developers → Webhooks → Add endpoint**
   - Endpoint URL: `https://starvane.foxfrosted.workers.dev/api/pay/webhook`
   - Events: `checkout.session.completed` and `checkout.session.async_payment_succeeded`
   - Copy the **Signing secret** (`whsec_…`).
5. In Cloudflare add two secrets:
   - `STRIPE_SECRET_KEY` = `sk_test_…`
   - `STRIPE_WEBHOOK_SECRET` = `whsec_…`
6. Test: sign in with an account (guests can't buy), open the Shop, pick a pack, tick the box, and pay with the test card
   `4242 4242 4242 4242`, any future date, any CVC. You come back to the game and the Stargems fly in.
7. When everything works, switch Stripe to **Live mode**, create a live webhook the same way, and replace both secrets
   with the live values (`sk_live_…` and the live `whsec_…`).

**Prices** are set on the server in `worker/index.js` (`PACKS`, in euro cents) so nobody can change them in the browser.
If you change them, change the matching `PACKS` list in `tools/ui.py` too so the shop shows the same prices.

**Right of withdrawal:** before paying, the player must tick "I want my Stargems delivered right away. I know that this
ends my 14-day right of withdrawal." The time of that consent is stored with the payment in Stripe (`withdrawal_waiver`).

**Taxes:** Stripe can calculate EU VAT for you (Stripe Tax). The game shows prices "including VAT", so make sure your
Stripe tax settings match.

---

## 4. What players' data the server keeps

See `privacy.html`. In short: account (email, password hash or Google/Facebook ID, username, kingdom), the island save,
sign-in sessions, failed sign-in counters (15 minutes), reset links (1 hour), and purchases (pack, amount, date).
To delete a player's account, remove their rows from `users`, `sessions`, `saves`, `resets` and `purchases` in D1
(keep purchase records if tax law requires).
