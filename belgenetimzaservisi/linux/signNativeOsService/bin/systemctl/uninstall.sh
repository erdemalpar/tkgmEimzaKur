#!/bin/sh
[ "$(whoami)" != "root" ] && exec sudo -- "$0" "$@"

sudo systemctl stop turksat-imza
sudo systemctl disable turksat-imza.service
sudo rm -rf /etc/systemd/system/turksat-imza.service
sudo rm -rf /usr/local/signNativeOsService
sudo systemctl daemon-reload

