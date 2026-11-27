# NEXA VIDEO HOST — Vercel Webhook Edition

Telegram private-channel video hosting with Firebase Realtime Database and a Firebase-authenticated admin dashboard.

## 1) Vercel Environment Variables

Set these in **Vercel → Project → Settings → Environment Variables**. Never commit secrets to GitHub.

| Variable | Value |
|---|---|
| `BOT_TOKEN` | New bot token from @BotFather (revoke any token previously shared publicly) |
| `BOT_USERNAME` | `FX_VIDEO322_BOT` (without @) |
| `CHANNEL_ID` | `-1004308342058` |
| `WEBHOOK_SECRET` | Random 32–64 character letters/numbers/underscore/hyphen; Telegram accepts 1–256 chars |
| `SETUP_SECRET` | A different long random secret for one-time webhook setup |
| `APP_BASE_URL` | Your deployed Vercel URL, e.g. `https://your-project.vercel.app` |
| `FIREBASE_API_KEY` | Exact Web API key from Firebase project settings |
| `FIREBASE_AUTH_DOMAIN` | `bota-1aaba.firebaseapp.com` |
| `FIREBASE_DATABASE_URL` | `https://bota-1aaba-default-rtdb.firebaseio.com` |
| `FIREBASE_PROJECT_ID` | `bota-1aaba` |
| `FIREBASE_STORAGE_BUCKET` | `bota-1aaba.firebasestorage.app` |
| `FIREBASE_MESSAGING_SENDER_ID` | `928998515135` |
| `FIREBASE_APP_ID` | `1:928998515135:web:fd1dcae7ffdb6e5c75410a` |
| `FIREBASE_SERVICE_ACCOUNT_JSON` | Entire service-account JSON as one-line JSON string (private key included) |

The service account is server-only. Create/download it from Firebase Console → Project settings → Service accounts. Do not put it in frontend HTML or GitHub.

## 2) Firebase setup

1. Enable **Authentication → Sign-in method → Email/Password**.
2. Create the admin user in Firebase Authentication.
3. Copy the user's UID and add Realtime Database value `/admins/YOUR_UID = true` (boolean, not text).
4. Publish `firebase.rules.json` rules in Realtime Database → Rules.
5. Add your Vercel domain to Firebase Authentication → Settings → Authorized domains.
6. Confirm `FIREBASE_API_KEY` is copied exactly from the same Firebase project. If `auth/api-key-not-valid` appears, check the key and Google Cloud API restrictions.

## 3) Deploy

1. Push this folder to a GitHub repository.
2. Import the repository into Vercel; Framework Preset: Other; Root Directory: project root.
3. Add all environment variables above and redeploy.
4. Add the bot as an **administrator** in the private Telegram channel with permission to post messages.
5. Set webhook once using:

```bash
curl -X POST https://YOUR-VERCEL-DOMAIN/api/setup \
  -H 'Content-Type: application/json' \
  -d '{"secret":"YOUR_SETUP_SECRET"}'
```

A successful Telegram response contains `"ok": true`.

## 4) Use

- Open `https://YOUR-VERCEL-DOMAIN/admin` and sign in with the Firebase admin account.
- Post a video or a video document in the configured channel. The bot saves its `file_id` and replies with a deep link.
- Users open that link and press Start; the bot sends the stored video in private chat.

## Notes

- This is a webhook app for Vercel; do not run `getUpdates` polling alongside it.
- Videos are not downloaded or re-uploaded; Telegram `file_id` is stored in Firebase.
- Keep bot token, service-account JSON, and setup secrets out of GitHub. Rotate any token that was exposed.
- The bot must be able to receive channel posts (admin in the channel). Test with a newly posted video after webhook setup.
- If your service account has insufficient permissions, grant the service account appropriate Firebase Realtime Database access through the project's IAM configuration.
