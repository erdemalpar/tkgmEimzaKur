#!/bin/bash
sudo launchctl stop   signNativeOsService
sudo launchctl unload /Library/LaunchDaemons/tr.com.turksat.signNativeOsService.plist
sudo rm /Library/LaunchDaemons/tr.com.turksat.signNativeOsService.plist
cd /
sudo rm -rf /Library/TurksatImzaServis
sudo rm -rf /tmp/TurksatImzaServis