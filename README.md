<p align="center">
  <img src="docs/images/banner.png" alt="Macify — A calm, Mac-inspired desktop for Ubuntu">
</p>

<p align="center">
  <a href="https://ubuntutools.github.io/macify/"><b>Website</b></a> ·
  <a href="https://github.com/UbuntuTools/macify/releases/latest"><b>Download</b></a> ·
  <a href="https://ubuntutools.github.io/macify/#demo">Demo</a> ·
  <a href="docs/GUIDE.md">Guide</a>
  <br><br>
  <a href="https://github.com/UbuntuTools/macify/actions/workflows/ci.yml"><img src="https://github.com/UbuntuTools/macify/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://github.com/UbuntuTools/macify/releases/latest"><img src="https://img.shields.io/github/v/release/UbuntuTools/macify?color=9b5cff" alt="Latest release"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-GPL--3.0-4f86ff" alt="GPL-3.0"></a>
</p>

Macify gives Ubuntu's GNOME desktop a calm, Mac-inspired look — from the boot screen to the dock —
in one click. Everything it changes is backed up first and can be undone in one click. Part of
[Ubuntu Tools](https://github.com/UbuntuTools).

## A guided setup

<p align="center">
  <img src="docs/images/welcome.png" width="49%" alt="Welcome">
  <img src="docs/images/appearance.png" width="49%" alt="Light or dark, with an accent color">
</p>

Pick light or dark, a wallpaper and your dock, see every change before it happens, and press
**Install**.

## Everything a desktop needs

<p align="center">
  <img src="docs/images/dock-icons.png" alt="The dock with rounded icons">
</p>

| | |
| --- | --- |
| 🧭 **Menu bar** | App menus for every app; battery, Wi‑Fi, Bluetooth and sound menus; Control Center |
| 🪄 **Dock** | Floating glass, magnification, magic-lamp minimize, window previews and badges |
| 🎵 **Live Activities** | Music, charging and connections at the top, with a volume bar per app |
| 🎨 **Look** | Rounded icons, window buttons, nine original wallpapers in light and dark, accent colors |
| 🚀 **Boot and login** | A progress bar that follows your real startup and a matching login screen |
| 📋 **Everyday touches** | Clipboard history (Super+V), screenshot thumbnails with crop, display switcher (Super+P) |
| 🩺 **Doctor & updates** | Finds and fixes problems; installs new versions, applying only what changed |
| 🎙️ **Dictado** (optional) | Private voice dictation — [learn more](https://ubuntutools.github.io/dictado/) |

## Install

Ubuntu 26.04 with GNOME 50. Download the
[**.deb**](https://github.com/UbuntuTools/macify/releases/latest), double-click it and choose
**Install**, then open **Macify** from your apps. Or with one command:

```bash
curl -fsSL https://ubuntutools.github.io/macify/install.sh | bash
```

To go back, open Macify and choose **Restore Original Settings** or **Uninstall Everything**.

## Safe by design

Settings are backed up before they change · downloads are verified with SHA-256 · one password,
root-only helper code · no kernel changes · no open ports. Details in the [guide](docs/GUIDE.md)
and the [privacy policy](PRIVACY.md).

## Development

```bash
make venv && make check    # tests (nothing touches your real settings)
make smoke                 # the extension in a headless GNOME Shell
make deb                   # dist/macify_<version>_all.deb
```

See the [contributing guide](https://github.com/UbuntuTools/.github/blob/main/CONTRIBUTING.md) and the
[changelog](CHANGELOG.md).

<sub>[GPL-3.0](LICENSE) © Jose David Carranza Angarita · [Notices](NOTICE) · macOS is a trademark of Apple Inc.; Macify is not affiliated with Apple or Canonical.</sub>
