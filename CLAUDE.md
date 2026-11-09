# CLAUDE.md

USB link inspector for Android. What it does and how it builds: `README.md`.

## Rules
- Work on `main`. Every push builds a signed APK in GitHub Actions and publishes a GitHub Release. For a change that doesn't touch the app (docs only), put `[skip ci]` in the commit message so no release is made.
- The APK file name always carries the version: `Linkscope-v<version>.apk` in the Gradle output (`archivesName`), the CI artifact and the Release. Keep it that way in anything new that produces a build.
- The signing key is never in the repo. CI reads it from the repository secrets `KEYSTORE_BASE64` and `KEYSTORE_PASSWORD`. It is the same key that signs Passage (`eribssz/Passage`). The keystore that was once committed here is retired; don't use it.
- This repo is public. Never commit a personal email address. Commit with a noreply identity.
- Hand builds to the owner as an attachment in the conversation or as the Release link. Don't save them to his PC unless he asks.
- Code, comments, strings and file names are in English.
