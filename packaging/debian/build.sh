#!/usr/bin/env bash
# Builds dist/macify_<version>_all.deb.
# Usage: packaging/debian/build.sh   (or: make deb)
set -euo pipefail
umask 022

APP_DIR="$(cd "$(dirname "$0")/../.." && pwd)"
SRC="$APP_DIR/src"
VERSION="$(python3 -c "import re,sys; print(re.search(r'__version__ = \"(.+)\"', open(sys.argv[1]).read()).group(1))" "$SRC/macify/__init__.py")"
PKG="macify_${VERSION}_all"
STAGE="$(mktemp -d)"
trap 'rm -rf "$STAGE"' EXIT
ROOT="$STAGE/$PKG"

# Código Python en /usr/lib/macify
install -d "$ROOT/usr/lib/macify"
cp -r "$SRC/macify" "$ROOT/usr/lib/macify/"
find "$ROOT" -name "__pycache__" -type d -prune -exec rm -rf {} +


# Comando de terminal y acceso en el menú de aplicaciones
install -d "$ROOT/usr/bin" "$ROOT/usr/share/applications" "$ROOT/usr/share/icons/hicolor/scalable/apps"
install -m 644 "$SRC/macify/data/dev.macify.Macify.svg" "$ROOT/usr/share/icons/hicolor/scalable/apps/"
cat > "$ROOT/usr/bin/macify" <<'SH'
#!/bin/sh
PYTHONPATH=/usr/lib/macify exec /usr/bin/python3 -m macify "$@"
SH
chmod 755 "$ROOT/usr/bin/macify"
cat > "$ROOT/usr/share/applications/dev.macify.Macify.desktop" <<'DESK'
[Desktop Entry]
Name=Macify
Comment=Make Ubuntu look like a Mac in one click
Comment[es]=Convierte Ubuntu en un Mac con un clic
Exec=macify
Icon=dev.macify.Macify
Terminal=false
Type=Application
Categories=Settings;DesktopSettings;
StartupWMClass=dev.macify.Macify
DESK

# Metadatos del paquete: las dependencias las instala apt automáticamente
install -d "$ROOT/DEBIAN"
cat > "$ROOT/DEBIAN/control" <<CTRL
Package: macify
Version: ${VERSION}
Section: gnome
Priority: optional
Architecture: all
Maintainer: Jose David Carranza Angarita <ing.josedavidcarranzaangarita@gmail.com>
Homepage: https://ubuntutools.github.io/macify/
Depends: python3, python3-gi, python3-pil, 7zip | p7zip-full, gir1.2-gtk-4.0, gir1.2-adw-1, pkexec | policykit-1, libglib2.0-bin, fontconfig, sassc, libxml2-utils, libglib2.0-dev-bin, curl
Description: One-click macOS look for Ubuntu
 Assistant that turns the Ubuntu GNOME desktop into a macOS look: window
 buttons, icons, cursor, Inter and JetBrains Mono fonts, animated dock, menu bar with
 app menus and Live Activities, wallpapers and accent colors. Everything is
 backed up first and can be restored or uninstalled without a trace.
CTRL

# Al instalar, las carpetas que ya existían (de versiones viejas) también quedan sólo para root:
# dpkg no cambia los permisos de una carpeta existente.
cat > "$ROOT/DEBIAN/postinst" <<'POST'
#!/bin/sh
set -e
if [ "$1" = configure ] && [ -d /usr/lib/macify ]; then
    chmod -R go-w /usr/lib/macify
fi
POST

# Permisos limpios: nada escribible salvo por root; sólo los programas son ejecutables.
chmod -R u=rwX,go=rX "$ROOT"
find "$ROOT/usr" -type f -exec chmod 644 {} +
chmod 755 "$ROOT/usr/bin/macify" "$ROOT/usr/lib/macify/macify/data/root/macify-root.sh" "$ROOT/DEBIAN/postinst"

install -d "$APP_DIR/dist"
dpkg-deb --build --root-owner-group "$ROOT" "$APP_DIR/dist/${PKG}.deb"
(cd "$APP_DIR/dist" && sha256sum "${PKG}.deb" > "${PKG}.deb.sha256")
echo "Built $APP_DIR/dist/${PKG}.deb"
