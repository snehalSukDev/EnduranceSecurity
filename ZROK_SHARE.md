# Share Site with zrok

Steps to create a public shareable link for the Endurance Security site.

---

## One-Time Setup

Only do this once, or if you get a `401 shareUnauthorized` error.

Open **Git Bash** in the project folder:

```bash
cd "C:\Users\snehal\OneDrive\Documents\Endurance"
```

Disable any old environment first:

```bash
./zrok.exe disable
```

Enable with your account token:

```bash
./zrok.exe enable Hfxd9sarc1Hu
```

You should see: `the zrok environment was successfully enabled`

---

## Share the Site

### Step 1 — Start the local HTTP server

```bash
python -m http.server 8000 > server.log 2>&1 &
```

Verify it's running:

```bash
curl -s http://localhost:8000 > /dev/null 2>&1 && echo "server running"
```

### Step 2 — Start zrok share

```bash
./zrok.exe share public --headless http://localhost:8000 > zrok-live.log 2>&1 &
```

### Step 3 — Get the public URL

Wait ~8 seconds, then run:

```bash
sleep 8 && cat zrok-live.log
```

Look for a line like:

```
"msg":"access your zrok share at the following endpoints:\n https://xxxxxxxxxxxx.share.zrok.io"
```

That URL is your shareable link.

---

## Stop the Share

Close Git Bash, or run:

```bash
pkill -f "zrok"
pkill -f "http.server"
```

---

## Notes

- The URL changes every time you start a new share session
- Keep Git Bash open — closing it stops the share
- If you get a `401 shareUnauthorized` error, repeat the One-Time Setup steps above
