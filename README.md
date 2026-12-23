<div align="center">

<img src="assets/header.svg" width="100%" alt="Shokhzod — AI Engineer. Voice assistants, Telegram bots and Windows software in Uzbek." />

<br/>

<a href="https://www.linkedin.com/in/shokhzod-masharipov/"><img src="https://img.shields.io/badge/LinkedIn-Shokhzod_Masharipov-4338ca?style=for-the-badge&logo=linkedin&logoColor=white" /></a>
<a href="https://t.me/shohzod_m"><img src="https://img.shields.io/badge/Telegram-@shohzod__m-4f46e5?style=for-the-badge&logo=telegram&logoColor=white" /></a>
<a href="https://shokhzod-dev.github.io/yangi-alifbo/"><img src="https://img.shields.io/badge/Live_Demo-Yangi_Alifbo-7c3aed?style=for-the-badge&logo=googlechrome&logoColor=white" /></a>

<img src="https://komarev.com/ghpvc/?username=shokhzod-dev&style=flat-square&color=7c3aed&label=Profile+Views" />
<img src="https://img.shields.io/github/followers/shokhzod-dev?style=flat-square&color=6366f1&logo=github&label=Followers" />
<img src="https://img.shields.io/github/stars/shokhzod-dev?style=flat-square&color=8b5cf6&logo=github&label=Stars" />

</div>

<br/>

<img src="assets/title-about.svg" width="100%" alt="01 About" />

<img src="assets/about.svg" width="100%" alt="whoami: Shokhzod, AI engineer from Uzbekistan. Voice assistants that speak natural Uzbek, Telegram bots powered by Google Gemini, Windows desktop software from idea to installer. 2,200+ tests, fully offline. Open to AI engineering roles, freelance and Uzbek language technology." />

<br/><br/>

<img src="assets/title-impact.svg" width="100%" alt="02 Impact" />

<img src="assets/impact.svg" width="100%" alt="2,200+ automated tests · 4 products built end to end · about 1 second for a 17 MB Word file · 0 bytes of audio sent before the wake word" />

<br/><br/>

<img src="assets/title-projects.svg" width="100%" alt="03 Featured Projects" />

<div align="center">
<img src="assets/card-jarvis.svg" width="49%" alt="Jarvis — personal AI voice assistant, 1,700+ offline tests" />
<img src="assets/card-mytelegram.svg" width="49%" alt="MyTelegram — Telegram client for Windows on TDLib, 80+ offline tests" />
<a href="https://github.com/shokhzod-dev/yangi-alifbo"><img src="assets/card-alifbo.svg" width="49%" alt="Yangi Alifbo — new Uzbek alphabet converter, open source" /></a>
<img src="assets/card-tutor.svg" width="49%" alt="AI Russian Tutor — Telegram bot, 400+ tests" />
</div>

<br/>

<details>
<summary><b>Project deep-dives: stack, scale, performance, security</b></summary>

<br/>

<details>
<summary><b>Jarvis: personal AI voice assistant</b></summary>

<br/>

A personal assistant that runs on a Windows PC and in Telegram and speaks natural Uzbek.

| | |
|:---|:---|
| **Stack** | Python, aiogram 3, Gemini API, PySide6 (Qt), ONNX Runtime, openWakeWord, Vosk, NumPy, miniaudio, SQLite, edge-tts, Tavily, Windows API |
| **Scale** | One shared brain across the tray app, voice and Telegram: memory, reminders, screen time, a Russian course and a daily briefing |
| **Performance** | Parallel backup transcription, offline ASR fallback, parallel chunked TTS so the voice starts sooner |
| **Security** | Audio stays on the PC until the wake word; PC control through a strict whitelist; power actions need confirmation and have a cancellable countdown |
| **Impact** | **1,700+ automated tests**, all offline (AI, Telegram, weather and speech are faked) |
| **Repository** | Private |

Hands-free activation with **«Xey Jarvis»** uses a custom model trained on the owner's voice, alongside a pretrained detector. A second personal model stops Jarvis mid-sentence on **«Bas» / «Toʻxta»**. Jarvis opens apps, sites and folders, plays music, searches the web, takes screenshots and controls browser tabs. It also keeps long-term memory, tracks screen time with daily limits and weekly reports, and gives a morning briefing with weather, exchange rates, markets and the economic calendar. A full-screen animated HUD shows system, network and market status. All data is backed up automatically every day.

</details>

<details>
<summary><b>MyTelegram: personal Telegram client for Windows</b></summary>

<br/>

An unofficial Telegram desktop app with an Uzbek interface, built from scratch on **TDLib**.

| | |
|:---|:---|
| **Stack** | Python, PySide6 (Qt), TDLib, Windows API |
| **Scale** | Full messaging client: chats, media, voice messages, search, notifications |
| **Performance** | Gap-free history, drafts synced with the phone, live «typing…» status both ways |
| **Security** | Local database encrypted with a key protected by Windows DPAPI; hidden links ask before opening; only harmless file types open on click |
| **Impact** | **80+ automated tests**, all offline (TDLib is faked) |
| **Repository** | Private |

Sign-in works with a phone code, a two-step password or an email code. The client supports formatted messages, replies, editing that keeps formatting, forwarding, photos, files, stickers, GIFs and videos. Voice messages are recorded and played inside the app with a waveform. It shows Windows notifications that respect each chat's mute settings, a tray icon and an unread badge on the taskbar.

</details>

<details>
<summary><b>Yangi Alifbo: Uzbek new-alphabet converter</b></summary>

<br/>

A free Windows app and web page that converts Uzbek text from Old Latin or Cyrillic into the **new Uzbek alphabet** (Gʻ → Ğ, Oʻ → Ö, Sh → Ş, Ch → Ç).

| | |
|:---|:---|
| **Stack** | C# (.NET), WinForms, WebView2, JavaScript, HTML5, GitHub Pages |
| **Scale** | Windows desktop app with a one-click installer + web version |
| **Performance** | A 17 MB, 5,400-paragraph Word document converts in about 1 second |
| **Security** | Works fully offline: no text leaves the device; installs without admin rights |
| **Impact** | **50+ end-to-end tests** of the real app window; free and open source (MIT) |
| **Repository** | [shokhzod-dev/yangi-alifbo](https://github.com/shokhzod-dev/yangi-alifbo) · [Live demo](https://shokhzod-dev.github.io/yangi-alifbo/) · [Download](https://github.com/shokhzod-dev/yangi-alifbo/releases/latest/download/YangiAlifbo.zip) |

The converter handles every apostrophe variant and tricky cases such as *taʼlim*, *Is'hoq*, and *ye/e* and *ts/s* in Cyrillic. Changed letters are highlighted live as you type. Word documents keep their formatting, tables, images, headers and footers. The interface is fully in the new alphabet and has light and dark themes.

</details>

<details>
<summary><b>AI Russian Tutor: Telegram bot</b></summary>

<br/>

A Telegram bot that helps Uzbek speakers learn Russian.

| | |
|:---|:---|
| **Stack** | Python, aiogram 3, SQLite, Gemini API, edge-tts |
| **Scale** | 7 grammar sections, 32 topics, 128 quiz questions, 140 everyday phrases with audio |
| **Performance** | Instant audio for any Russian sentence |
| **Security** | Per-user data in SQLite |
| **Impact** | **400+ automated tests** |
| **Repository** | Private |

It translates Uzbek ⇄ Russian with word notes and meaning variants (иду / еду / лечу), and checks grammar with explanations in simple Uzbek. It also includes a grammar reference with quizzes and a phrasebook with audio.

</details>

</details>

<br/>

<img src="assets/title-ai.svg" width="100%" alt="04 AI / ML" />

<img src="assets/ai-pipeline.svg" width="100%" alt="Jarvis voice pipeline: mic → own ONNX wake-word model → Gemini speech-to-text with Vosk offline fallback → Gemini brain with memory, search and PC tools → edge-tts voice in parallel chunks" />

<details>
<summary><b>Expertise by domain</b></summary>

<br/>

<div align="center">

| Domain | Proficiency | Details |
|:---|:---:|:---|
| **LLM applications** | ![](https://img.shields.io/badge/Production-7c3aed?style=flat-square) | Google Gemini for assistants, translation, grammar checking and lesson generation |
| **Wake-word detection** | ![](https://img.shields.io/badge/Production-7c3aed?style=flat-square) | Custom on-device models trained on the owner's voice, ONNX Runtime + NumPy |
| **Speech recognition** | ![](https://img.shields.io/badge/Production-7c3aed?style=flat-square) | Gemini transcription with a parallel backup model, offline Uzbek ASR with Vosk |
| **Speech synthesis** | ![](https://img.shields.io/badge/Production-7c3aed?style=flat-square) | Natural Uzbek voices with edge-tts, parallel chunked synthesis for faster responses |
| **Retrieval & search** | ![](https://img.shields.io/badge/Applied-6366f1?style=flat-square) | Web search with fresh, ranked sources via Tavily |
| **Language technology** | ![](https://img.shields.io/badge/Applied-6366f1?style=flat-square) | Uzbek script conversion (Latin / Cyrillic → new alphabet), Uzbek ⇄ Russian learning tools |

</div>

</details>

<br/>

<img src="assets/title-stack.svg" width="100%" alt="05 Tech Stack" />

<div align="center">

<img src="https://skillicons.dev/icons?i=python,cs,js,html,css,powershell,qt,dotnet,sqlite,git,github,githubactions,vscode,windows&perline=14&theme=dark" />

<br/><br/>

<img src="https://img.shields.io/badge/Google_Gemini-6d28d9?style=flat-square&logo=googlegemini&logoColor=white" />
<img src="https://img.shields.io/badge/aiogram_3-4f46e5?style=flat-square&logo=telegram&logoColor=white" />
<img src="https://img.shields.io/badge/TDLib-6366f1?style=flat-square&logo=telegram&logoColor=white" />
<img src="https://img.shields.io/badge/ONNX_Runtime-4338ca?style=flat-square&logo=onnx&logoColor=white" />
<img src="https://img.shields.io/badge/Vosk-7c3aed?style=flat-square&logo=audacity&logoColor=white" />
<img src="https://img.shields.io/badge/NumPy-4c1d95?style=flat-square&logo=numpy&logoColor=white" />
<img src="https://img.shields.io/badge/asyncio_·_aiohttp-4338ca?style=flat-square&logo=aiohttp&logoColor=white" />
<img src="https://img.shields.io/badge/WebView2-6366f1?style=flat-square&logo=microsoftedge&logoColor=white" />
<img src="https://img.shields.io/badge/Pytest-6d28d9?style=flat-square&logo=pytest&logoColor=white" />

</div>

<br/>

<img src="assets/title-analytics.svg" width="100%" alt="06 GitHub Activity" />

<div align="center">

<img height="165" src="https://github-readme-stats.vercel.app/api?username=shokhzod-dev&show_icons=true&hide_border=true&bg_color=0d0a1f&title_color=a78bfa&icon_color=2dd4bf&text_color=c9c5ea&ring_color=8b5cf6" />
<img height="165" src="https://github-readme-stats.vercel.app/api/top-langs/?username=shokhzod-dev&layout=compact&hide_border=true&bg_color=0d0a1f&title_color=a78bfa&text_color=c9c5ea" />

<img src="https://streak-stats.demolab.com?user=shokhzod-dev&hide_border=true&background=0D0A1F&ring=8B5CF6&fire=2DD4BF&currStreakLabel=A78BFA&sideLabels=C4B5FD&dates=8B87B5&stroke=4C1D95&currStreakNum=FFFFFF&sideNums=FFFFFF" />

<img src="https://github-readme-activity-graph.vercel.app/graph?username=shokhzod-dev&bg_color=0d0a1f&color=a78bfa&line=8b5cf6&point=2dd4bf&area=true&area_color=4c1d95&hide_border=true" width="100%" />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/shokhzod-dev/shokhzod-dev/output/github-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/shokhzod-dev/shokhzod-dev/output/github-snake.svg" />
  <img alt="Contribution snake" src="https://raw.githubusercontent.com/shokhzod-dev/shokhzod-dev/output/github-snake-dark.svg" width="100%" />
</picture>

</div>

<br/>

<img src="assets/title-focus.svg" width="100%" alt="07 Current Focus" />

```yaml
building:
  - Jarvis installer: one Setup.exe, no Python needed, import from the old PC's backup
  - Jarvis: sending Telegram messages from the owner's account, with confirmation
  - Jarvis: voice-driven file organizing
deploying:
  - Moving both Telegram bots to a server for 24/7 availability
exploring:
  - On-device speech models for Uzbek
open_to:
  - AI engineering roles, freelance projects, open-source collaboration
```

<br/>

<img src="assets/title-connect.svg" width="100%" alt="08 Connect" />

<div align="center">

<a href="https://www.linkedin.com/in/shokhzod-masharipov/"><img src="https://img.shields.io/badge/LinkedIn-4338ca?style=for-the-badge&logo=linkedin&logoColor=white" /></a>
<a href="https://t.me/shohzod_m"><img src="https://img.shields.io/badge/Telegram-4f46e5?style=for-the-badge&logo=telegram&logoColor=white" /></a>
<a href="https://github.com/shokhzod-dev"><img src="https://img.shields.io/badge/GitHub-0d0a1f?style=for-the-badge&logo=github&logoColor=white" /></a>
<a href="https://shokhzod-dev.github.io/yangi-alifbo/"><img src="https://img.shields.io/badge/Live_Demo-7c3aed?style=for-the-badge&logo=googlechrome&logoColor=white" /></a>

<br/><br/>

<img src="assets/footer.svg" width="100%" alt="Build it. Test it. Ship it — in Uzbek." />

</div>
