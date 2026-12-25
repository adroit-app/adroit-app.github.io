#!/bin/sh
# Installs the release's disk image in the guest and starts its server.
set -eu
mnt=$(mktemp -d)
hdiutil attach -quiet -nobrowse -mountpoint "$mnt" "$1"
cp -R "$mnt/Adroit.app" /Applications/
hdiutil detach -quiet "$mnt"
xattr -dr com.apple.quarantine /Applications/Adroit.app
defaults write com.apple.dock autohide -bool true
defaults write com.apple.WindowManager StandardHideWidgets -bool true
defaults write com.apple.WindowManager StageManagerHideWidgets -bool true
killall Dock WindowManager || true
. "$HOME/.zprofile"
cd "$HOME"
adroit --version
adroit service enable
adroit service status
