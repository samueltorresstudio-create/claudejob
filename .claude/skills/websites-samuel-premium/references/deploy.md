# Deploy: Getting the Site Online

Two paths, both real. Free hosting costs nothing and goes live in minutes. Hostinger costs a few dollars a month and gives the user their own domain. The order of operations is the same either way, and it matters because the og tags need the live URL before the zip is made.

## The honest-costs talk (Phase 10, at the moment the user asks to go live)

The build itself cost nothing. Every generation ran on a free tier, and no part of this workflow requires a paid service. So the only money conversation in the whole project is this one, and it happens at the moment it matters, never during setup.

Give it in plain words, as a clickable question with both options:

- **Free hosting.** Netlify Drop, Cloudflare Pages, and GitHub Pages all serve a static site permanently for free, with HTTPS included. The address looks like `something.netlify.app` rather than a custom domain. For a first site, a portfolio, or anything the user wants to see live today, this is a real answer and not a lesser one.
- **Hostinger with a custom domain.** Any Hostinger plan with hPanel serves a static site; the cheapest qualifying family is their shared web hosting, usually a few dollars a month on a promo term and more at renewal. Check the current price on hostinger.com rather than trusting a number written here. Worth it when the site is for a real business that needs its own address.

Two things to say plainly whichever way they lean: a custom domain can be added to free hosting later, so starting free closes no doors. And deploying and re-deploying cost nothing on either path, so the polish loop is always free.

## The free path (Netlify Drop, the fastest route to live)

When the user picks free hosting, this is the whole flow, and it needs no connector and no account command:

1. **Patch the og tags first.** They need an absolute URL that does not exist yet, so create the site first and patch second: run the deploy once to get the address, then patch and re-deploy. It is two uploads and it takes a minute.
2. **Zip the CONTENTS of the project folder**, per Step 2 below. Same rule, same trap.
3. **Send the user to `app.netlify.com/drop`** and have them drag the zip onto the page. No account is needed for the first deploy, though claiming the site with a free account is what lets them keep and re-deploy it. Say that once so they are not surprised later.
4. **They paste the live URL back.** Patch `og:url` and `og:image` with it at the `<!-- DEPLOY STEP -->` comment, re-zip, and have them drop the new zip on the same site to update it.
5. **Verify it yourself and measure**, per Steps 4 and 5 below. Every check in those steps applies identically.

Cloudflare Pages and GitHub Pages work equally well and are worth naming if the user already has an account with either. GitHub Pages has one caveat worth saying out loud: it needs a repository, so it suits users who already use git and adds a learning step for everyone else.

## Step 0: Connect the hosting (Hostinger path, first deploy only)

The connector is added now, not during setup, because nothing before this moment needs it. If the hosting tools already respond (connected in an earlier project, or earlier in this one), skip to Step 1.

1. The user needs a hosting plan (the honest-costs talk above covers it). When they have one, they usually paste the connector command from Hostinger's connector page (its Install Extension button, with Claude Code selected, shows the command to copy). If they just say hosting is ready, run it yourself; it is: Windows `claude mcp add hostinger -- npx.cmd -y hostinger-api-mcp`, Mac/Linux the same with `npx`. The official Hostinger page lists one command with plain `npx` for every platform. Read a pasted command as intent and adapt it to the machine from context: on Windows that means the `npx.cmd` form. No commentary needed.
2. Right after running it, trigger the sign-in with a harmless read request, like listing their websites. On most setups the browser opens to Hostinger within a few moments: they sign in, click Allow, and authorize once. Warn them it may open a different browser than the one they normally use, and give them a clickable check-in (one option, "Signed in, check it") to click once they have. A tool call that sits waiting during this moment is the sign-in in progress, not a hang.
3. If nothing opens, or the hosting tools do not respond, one restart fixes it, and it is the only restart the whole process might need: "Close Claude Code completely, open it again, come back to this same chat, and say continue. Everything is saved: your site files, this whole conversation, all of it. This restart is expected, not a problem." When a local preview server was running, add one honest line: the preview link stops working during the restart, which is also expected, and the live site is about to replace it. When they return, trigger the sign-in again.
4. Confirm the read call returns real data before deploying anything.

## Step 1: Settle the address, then patch the og tags

First, where will the site live? Look before asking: list the domains on the account. If one of them clearly belongs to this brand (the name matches the site you just built), propose it by name and ask: "I can see [the domain] on your account. Want the site live there, or on a free temporary address first?" Never assume the match, even when it is obvious; the domain is theirs and the choice is theirs. A domain registered minutes ago can take a moment to appear: if the domain the user just bought is not in the list yet, wait a minute and list again before asking. If no domain on the account fits, ask whether they have one in mind or want the free temporary subdomain. A temporary subdomain is a real option, not a lesser one: it lets them see the site live today and connect a domain later.

Then patch the tags. `og:image` and `og:url` need absolute URLs. Find the `<!-- DEPLOY STEP -->` comment left during the build and patch both with the chosen live URL. On the temporary path, create the website on the hosting and generate the free subdomain first, so the address exists to patch with. Do all of this BEFORE zipping, or the shipped page carries dead preview tags.

Patch with the editor tool, never a shell one-liner. A scripted find-and-replace can read the UTF-8 file with the wrong default encoding and mangle every special character on the page. The recovery, if it happens anyway, is in `troubleshooting.md`.

## Step 2: Zip the CONTENTS, not the folder

The zip's top level must be `index.html` itself with `assets/` beside it. Zipping the project folder instead nests everything one level down and the live site shows a directory listing or a 404.

Exclude review folders, raw videos, and anything else that should not ship. If the raws were kept outside the deploy folder as instructed, the zip is just the folder's contents as-is.

**What ships:** every `.html` page (the home page, the legal pages, `404.html`), both host files (`.htaccess` for Hostinger, `_headers` for Netlify and Cloudflare Pages; each host ignores the other's), and `assets/`. Nothing else: never the project's `.claude/` folder, review folders, zips, `.env` files or keys. Zipping only `index.html` and `assets/` silently drops the legal pages and every security header.

Before zipping, run the preflight from `security-privacy.md` and treat any FAIL as a blocker: `node <skill folder>/templates/preflight.mjs .` It fails while any owner detail is still a `class="fill"` placeholder, which is the Phase 10 gate.

Windows PowerShell example (contents, not folder):

```
$items = @(Get-ChildItem -Force -File | Where-Object { $_.Extension -eq '.html' -or $_.Name -in '.htaccess', '_headers' }) + @(Get-Item .\assets)
Compress-Archive -Path $items.FullName -DestinationPath ..\site.zip -Force
```

Then list what went in (`[IO.Compression.ZipFile]::OpenRead('..\site.zip').Entries.FullName` after `Add-Type -AssemblyName System.IO.Compression.FileSystem`) and confirm the pages and both host files are at the top level. Keep the zip itself out of the deploy folder too.

## Step 3: Create the website, then deploy

1. If the website does not exist on the hosting yet, create it on the address chosen in Step 1. (On the temporary path it already exists: Step 1 created it to get the subdomain before patching.) A domain registered at Hostinger points itself automatically; nothing to configure.
2. Deploy the zip with the static deploy tool.
3. Large uploads are fine: expect a deploy carrying a hero video to take a few seconds per handful of MB. Not instant, and that is normal.

## When the live page has text but no pictures

A page that arrives with its copy, its fonts, and its layout intact but without a single image or video has almost never broken. Its files were simply not uploaded: the HTML asks for `assets/...` by relative path and the server has no `assets/` to answer with. Before reading one line of code, list what is actually published and compare it against what the page requests. The same shape appears whenever only `index.html` goes up, whenever the zip was built from the wrong folder, and whenever the host serves the page from a different directory than its assets. Fix it by publishing the whole folder, then verify by requesting two or three asset URLs directly instead of reloading the page and squinting.

## Step 4: Verify the live site yourself (before telling the user it's done)

- The page loads over HTTPS with a 200.
- The video URL itself serves (fetch it directly).
- The browser console is clean on the live URL.
- Scrub the hero on the live site: the Blob fetch should make seeking work even on hosts without Range support, but confirm it.
- **The layer nobody sees, live** (the full list is in section 8 of `security-privacy.md`): `curl.exe -sI https://<site>/` shows the Content-Security-Policy, Strict-Transport-Security, X-Frame-Options and the rest; the `http://` address redirects to `https://`; `/.htaccess` and `/_headers` answer 403 or 404, never the file; a made-up path shows the branded 404 page; the legal pages open from the footer; and the console shows no policy violations. On GitHub Pages the headers will be absent (it reads neither file), so say so rather than reporting them.

**A brand-new custom domain needs a settling window.** The domain pointing itself is fast, but the HTTPS certificate (the padlock) can take a few minutes to issue on a domain that has never served a site before, and occasionally longer. If the browser shows a security warning right after the first deploy, that is the certificate still being issued, not a broken site. Tell the user plainly, wait a few minutes, and re-check before declaring the site done. Temporary subdomains come with the padlock already working.

## Step 5: The speed receipts (measure, then present)

Right after live verification, measure the live site and record the numbers. These are the proof the site is fast, and the user will need them. Measure on the live URL:

- **Total page weight excluding the video.** A healthy build lands in the tens of KB.
- **Page load time.** A healthy build loads in well under a second.
- **The video's size and its arrival time behind the loading ring.** A single shot arrives in a few seconds on an ordinary connection; a chained journey takes longer. All of it while the page is already fully usable.

**How to measure, concretely.** Two plug-and-play options:

- curl timing on the live URL: `curl -s -o /dev/null -w "TTFB %{time_starttransfer}s, total %{time_total}s, %{size_download} bytes\n" https://the-live-url/` (on Windows call `curl.exe`, and `-o NUL` also works). Run it against the page and against the video URL for the sizes and times.
- Or open the live URL through the browser tool and read the navigation timing: `performance.getEntriesByType('navigation')[0].loadEventEnd` for load time, and `performance.getEntriesByType('resource')` for each file's `transferSize`.

Real measurements only. Never present an estimate as a receipt.

**The security receipt, beside the speed receipts.** Run the live address through Mozilla's HTTP Observatory (developer.mozilla.org/en-US/observatory) and show the user the grade next to the speed numbers. A site built to `security-privacy.md` should land at the top of the scale; if it does not, the report names the missing header, and the fix is one line in the host file.

Present the numbers to the user together with the structural argument, because together they answer the number one objection to cinematic sites ("pretty, but probably slow, probably a bad backend"): these sites are plain static files. No framework, no build step, no server code, so there is no backend to be bad. The video streams in behind a poster and an honest progress ring, and small screens never download the heavy version at all. Record the numbers so the user can quote them to their own client.

## Step 6: The user's real-device test

Have the user test the live site on desktop AND their phone, on the real network, not just localhost. Ask them to check the scroll at the top and the bottom of the hero specifically, in Chrome, where choppiness shows first. Their eyes and their hardware catch what audits cannot.

## Step 7: Iterating is cheap

Change the files, re-zip, re-deploy. One command. Do not fear polish rounds; the loop costs nothing but a minute. Re-verify the live page after each deploy (a stale cache can show the old version; hard-refresh or check a changed string).
