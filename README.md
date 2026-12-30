![](assets/Bottom_up.svg)

<br>

<h1 align="center">Hi, I'm Thales 👋</h1>

<p align="center">
  <b>English</b> · <a href="README.zh-CN.md">简体中文</a>
</p>

<p align="center">
  From low-level systems & high-speed transport protocols to modern frontend engineering & cross-platform desktop apps
</p>

<p align="center">
  <a href="https://github.com/iithales">GitHub</a> ·
  <a href="https://t.me/iithales">Telegram</a> ·
  <a href="mailto:elarion96@gmail.com">Email</a> ·
  Blog (Coming Soon)
</p>

<div align="center">
  <a href="https://github.com/iithales?tab=followers">
    <img src="https://img.shields.io/github/followers/iithales?label=Followers&style=flat-square&logo=github&logoColor=white&labelColor=0D1117&color=6366F1" alt="GitHub Followers" />
  </a>
  <img src="https://views.whatilearened.today/views/github/iithales/iithales.svg" alt="Profile Views" />
  <img src="https://img.shields.io/badge/Blog-Coming_Soon-38BDF8?style=flat-square&logo=gitbook&logoColor=white&labelColor=0D1117" alt="Blog Coming Soon" />
  <a href="https://t.me/iithales">
    <img src="https://img.shields.io/badge/Telegram-@iithales-26A5E4?style=flat-square&logo=telegram&logoColor=white&labelColor=0D1117" alt="Telegram" />
  </a>
  <a href="mailto:elarion96@gmail.com">
    <img src="https://img.shields.io/badge/Email-elarion96@gmail.com-10B981?style=flat-square&logo=gmail&logoColor=white&labelColor=0D1117" alt="Email" />
  </a>
</div>

<br>

### 👨‍💻 About Me

I'm **Thales (`iithales`)**, a full-stack and systems engineer focused on engineering depth and cross-domain execution. My work spans **Rust systems programming & high-throughput networking**, **TypeScript / Vue / React / Svelte frontend engineering**, **Tauri & Electron cross-platform desktop apps**, **on-device voice AI**, as well as **Linux desktop automation and Android system customization**.

- 🔭 **Currently Building**: On-device AI & cross-platform voice apps ([EchoChat](https://github.com/iithales/echochat) / **Kids Voice AI**), Rust systems & hardware-level desktop tools ([linux-packager](https://github.com/iithales/linux-packager) / [MonoSwitch](https://github.com/iithales/monoswitch)), self-hosted & LAN real-time collaboration (**Linkora** / **HyperLAN**), plus frontend bundler architecture and Linux / Android tooling
- 🌱 **Core Stack**: **Rust** · **TypeScript** · **Vue 3 / React / Svelte 5** · **Tauri / Electron** · **Python** · **Shell** · **C / C++**
- 🚀 **Areas of Focus**: On-device real-time voice AI pipelines (VAD / streaming ASR / local LLM / GGML TTS scheduling), high-performance networking (reliable UDP / congestion control / gRPC / custom erasure coding / Noise protocol), multi-bundler frontend libraries (Vite / Rollup / Webpack), cross-platform `musl` compilation, DDC/CI hardware control, Linux automation, and Android KernelSU
- 📫 **Reach Me**: [Telegram (@iithales)](https://t.me/iithales) · [elarion96@gmail.com](mailto:elarion96@gmail.com) · Blog (Under Construction 🚧)
- 💬 **Collaboration**: Open to technical discussions, open-source collaboration, and interesting engineering challenges ~

<br>

<h3 align="center">✨ Featured Open-Source</h3>

<p align="center">
  <a href="https://github.com/iithales/vite-build-packages">
    <img src="https://img.shields.io/badge/vite--build--packages_★93-646CFF?style=for-the-badge&logo=vite&logoColor=white" alt="vite-build-packages" />
  </a>
  <a href="https://github.com/iithales/linux-packager">
    <img src="https://img.shields.io/badge/linux--packager-CE422B?style=for-the-badge&logo=rust&logoColor=white" alt="linux-packager" />
  </a>
  <a href="https://github.com/iithales/monoswitch">
    <img src="https://img.shields.io/badge/MonoSwitch-10B981?style=for-the-badge&logo=googlechrome&logoColor=white" alt="MonoSwitch" />
  </a>
  <a href="https://github.com/iithales/hey-google-ksu">
    <img src="https://img.shields.io/badge/Hey_Google_KSU-3DDC84?style=for-the-badge&logo=android&logoColor=white" alt="hey-google-ksu" />
  </a>
</p>

<br>

### 🚀 Selected Projects

#### 🧠 On-Device AI & Cross-Platform Voice
- **[EchoChat](https://github.com/iithales/echochat)** `Rust · Tauri 2 · Svelte 5 · ONNX · GGML` — Fully local end-to-end real-time voice AI desktop app (zero cloud dependency): integrates Silero VAD, Zipformer streaming ASR, Ollama local inference, and a native Qwen3-TTS GGML worker with adaptive playback buffering and memory-aware lifecycle management.
- **Kids Voice AI (小芽)** `Rust · Tauri 2 · Vue 3 · Kotlin · Swift` — Offline-first cross-platform children's voice companion combining native Android/iOS Tauri plugins (on-device ASR & TTS), OS-level credential vaults, content safety filtering, and a strict zero-billing quota engine.

#### ⚡ Real-Time Communication & Collaboration
- **Linkora** `Rust · Tauri · React · PostgreSQL · gRPC · LiveKit` — Self-hosted messaging and resumable large file/folder transfer platform built on a custom reliable UDP transport (error correction & congestion control) and durable chunked file services.
- **HyperLAN** `Rust · Vue 3 · TypeScript` ([Public Info](https://github.com/iithales/hyperlan-public)) — Zero-client LAN file/folder sharing and multi-user chat tool; one host starts a room and any desktop or mobile browser joins instantly.
- **Nova Games** `Rust · Tauri · Vue · WebSocket` — Fully decoupled multiplayer desktop framework featuring an independent Rust WebSocket server, versioned protocol snapshots, multi-client state sync, and reconnection handling.

#### 🦀 Rust Tooling & Hardware / Desktop Engineering
- **[linux-packager](https://github.com/iithales/linux-packager)** `Rust · WSL2 · Zig · musl` — Reusable Rust library for cross-compiling and packaging Linux `musl` releases from Windows, Linux, and macOS with archives, SHA-256 checksums, and JSON manifests.
- **[monoswitch](https://github.com/iithales/monoswitch)** `Rust · Vue 3 · TypeScript · DDC/CI` — Chrome extension paired with a local Rust controller to switch dual-host monitor inputs via hardware DDC/CI (`VCP 0x60`), with live host telemetry and optional LAN keyboard/mouse sharing.
- **[node-vue3 (TCMT)](https://github.com/iithales/node-vue3)** `Electron · Vue 3 · TypeScript · SQLite3` — Production-grade cross-platform desktop template featuring Knex, auto-updates, Jest unit tests, and Cypress E2E testing.

#### 📦 Frontend Architecture & OS Customization
- **Nova Plus Multi-Bundler Component Matrix** `TypeScript · Vue 3` — One Vue 3 component library engineered across all three major bundlers: [vite-build-packages](https://github.com/iithales/vite-build-packages) (⭐ 93), [rollup-build-packages](https://github.com/iithales/rollup-build-packages), and [webpack-build-packages](https://github.com/iithales/webpack-build-packages) (ESM / CJS / UMD + Monaco & VXE Table wrappers).
- **[hey-google-ksu](https://github.com/iithales/hey-google-ksu)** `Shell · KernelSU / Magisk` — Lightweight module for Xiaomi HyperOS China ROMs enabling automated Google App systemization, privileged hotword permissions, and mount-backend adaptation.
- **Manjaro Desktop Provisioning Suite** `Python · Shell` — Automated environment migration across KDE / Xfce / GNOME and X11 / Wayland: [app-bootstrap](https://github.com/iithales/manjaro-app-bootstrap) · [terminal-kit](https://github.com/iithales/manjaro-terminal-kit) · [shortcut-kit](https://github.com/iithales/manjaro-shortcut-kit) · [music-kit](https://github.com/iithales/manjaro-music-kit).

<br>

### 🛠️ Tech Stack

<p align="center">
  <img src="https://skillicons.dev/icons?i=rust,ts,vue,react,svelte,js,py,c,cpp,tauri,electron,vite,webpack,nodejs,postgres,sqlite,docker,linux,bash,git&perline=10&theme=dark" alt="Tech Stack" />
</p>

<br>

### 📊 GitHub Analytics

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iithales/iithales/output/stats-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/iithales/iithales/output/stats-light.svg" />
    <img height="165" src="https://raw.githubusercontent.com/iithales/iithales/output/stats-light.svg" alt="Thales's GitHub Stats" />
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iithales/iithales/output/top-langs-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/iithales/iithales/output/top-langs-light.svg" />
    <img height="165" src="https://raw.githubusercontent.com/iithales/iithales/output/top-langs-light.svg" alt="Top Languages" />
  </picture>
</div>

<br>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com?user=iithales&hide_border=true&background=0d1117&ring=6366F1&fire=38BDF8&currStreakLabel=38BDF8" />
    <img height="165" src="https://streak-stats.demolab.com?user=iithales&hide_border=true&background=f6f8fa&ring=6366F1&fire=0284C7&currStreakLabel=0284C7" alt="GitHub Streak" />
  </picture>
</div>

<br>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iithales/iithales/output/github-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/iithales/iithales/output/github-snake.svg" />
    <img src="https://raw.githubusercontent.com/iithales/iithales/output/github-snake.svg" alt="github-snake" width="100%" />
  </picture>
</div>

<br>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iithales/iithales/main/profile-3d-contrib/profile-night-rainbow.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/iithales/iithales/main/profile-3d-contrib/profile-season-animate.svg" />
    <img src="https://raw.githubusercontent.com/iithales/iithales/main/profile-3d-contrib/profile-season-animate.svg" alt="3d contrib" width="100%" />
  </picture>
</div>

<br>

<p align="center">
  <img src="https://ghchart.rshah.org/6366F1/iithales" alt="GitHub Contribution Chart" />
</p>

<br>

<p align="center">
  <i>“Stay curious, dig deep into systems, build with craft. Open to connecting and collaborating ~”</i>
</p>

![](assets/Bottom_down.svg)
