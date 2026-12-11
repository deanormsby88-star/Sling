# Publishing the Sling website to slingtalent.com

The site is plain HTML and CSS in `site/`. It is hosted free on **Netlify**, which publishes straight from this GitHub repository and adds HTTPS automatically. The domain stays registered at **GoDaddy**; we only point it at Netlify.

## 1. Before you start: protect business email

The slingtalent.com email addresses depend on DNS records at GoDaddy. In GoDaddy, open **My Products → slingtalent.com → DNS** and take a screenshot of every record, especially the **MX** and **TXT** records. Do not delete or change any MX or TXT record in the steps below. We only touch the records for the website.

## 2. Put the site on Netlify (about 10 minutes)

1. Go to app.netlify.com and sign up with your GitHub account.
2. Choose **Add new site → Import an existing project → GitHub**, and allow Netlify to see the `deanormsby88-star/Sling` repository.
3. Settings:
   - **Branch to deploy:** `claude/new-session-ansbf7` (until the site is moved to a `main` branch)
   - **Build command:** leave empty
   - **Publish directory:** `site` (this is also set in `netlify.toml`)
4. Click **Deploy**. Netlify gives the site a temporary address such as `sling-xxxx.netlify.app`. Open it and check every page.
5. Optional: under **Site configuration → Site details → Change site name**, rename it to `slingtalent` so the temporary address is `slingtalent.netlify.app`.

## 3. Connect the domain in Netlify

1. Add `slingtalent.com` to the project in Netlify if it isn't already connected.
2. Keep `slingtalent.com` as the primary domain. Netlify redirects `www.slingtalent.com` to the primary domain automatically. Do not add a separate redirect between the two hostnames in the repository; it can conflict with Netlify's redirect and cause a loop.
3. Netlify will show the DNS records it needs. They should match step 4.

## 4. Point GoDaddy at Netlify

In GoDaddy, **My Products → slingtalent.com → DNS → DNS Records**:

| Type | Name | Value | Action |
|---|---|---|---|
| A | `@` | `75.2.60.5` | Edit the existing `@` A record to this value. Delete any other A records on `@`. |
| CNAME | `www` | `<your-site-name>.netlify.app` | Edit the existing `www` record (GoDaddy usually has one pointing to `@`). |
| AAAA | `@` | – | Delete any AAAA records on `@` (Netlify does not use IPv6 for the bare domain). |

Also check **Forwarding** in GoDaddy and remove any domain forwarding, and make sure no GoDaddy "parked page" or Website Builder site is attached to the domain.

Leave every MX and TXT record exactly as it is.

## 5. Wait, then switch on HTTPS

DNS changes usually take effect within an hour or two (up to 48 hours). When Netlify shows the domain as verified, go to **Domain management → HTTPS** and click **Verify DNS configuration**, then **Provision certificate** if it has not happened automatically. Turn on **Force HTTPS**.

## 6. Check

- https://slingtalent.com opens over HTTPS.
- https://www.slingtalent.com redirects to https://slingtalent.com. Check an inner page as well to make sure its path is preserved.
- Send a test email to and from a slingtalent.com address to confirm email still works.

## After launch

Every change pushed to the deploy branch publishes automatically within a minute or so. Netlify also keeps every previous version, so a bad change can be rolled back from **Deploys** with one click.

### Before the site goes public, replace these placeholders

See `docs/OPEN-ITEMS.md`. The most visible are the contact email (`hello@example.com`), the company registration details in the footer, the Information Officer on the privacy page, and the privacy notice, which still needs legal review.
