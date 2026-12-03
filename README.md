# Let's Read!

A reading and spelling app for young children, with a natural American voice.

**Download:** [LetsRead.apk](https://github.com/rasel2339/letsread/raw/main/LetsRead.apk) (Android)

- **Read** – 600 sentences in 6 levels
- **Stories** – 24 short stories with questions
- **School** – Year 1 practice for the class books: English Skills, Workbook, Spelling, and four story books. 65 lessons with 100 questions each, asked 10 at a time
- **Practice** – the words your child tapped for help

## Updating the app on a phone

Open **Settings → App Updates**. When a new version is here, a red dot shows on the gear. Tap **Download Version …**, open the file and choose **Install**. Stars and progress stay.

## What is in this repository

| Folder | What it holds |
|---|---|
| `app/index.html` | The whole app: screens, styles and code (one page) |
| `app/audio/` | The voice recordings, one bundle per level, plus `stories` and `school` |
| `content/` | Sentences, words, stories and School questions (`school.py` makes `school.json`) |
| `voice/` | Scripts that make the recordings with the Kokoro voice `af_heart` |
| `fonts/` | The reading fonts built into the app |
| `android/` | The Android app shell (a WebView), for apktool |
| `ios/` | The iPhone Xcode project and the iPhone home-screen web app |
| `tools/build.py` | Builds everything |
| `LetsRead.apk`, `version.json` | The newest Android version, and the file the app checks for updates |

## Building

```
python3 content/school.py            # only after changing School questions
python3 voice/gen_school.py          # make recordings for new School phrases (needs kokoro-onnx,
                                     #   KOKORO_MODEL and KOKORO_VOICES set to the model files)
python3 tools/build.py               # builds dist/web/index.html and dist/LetsRead.apk
python3 tools/build.py --release --notes="What changed"
                                     # same, then raises the version and updates LetsRead.apk
                                     #   and version.json here; commit and push to publish
```

The APK is signed with the uber-apk-signer 1.3.0 debug key (SHA-256 `1e08a903…5953`). Every version must use the same key, or phones cannot update over the old app. `tools/build.py` checks this.
