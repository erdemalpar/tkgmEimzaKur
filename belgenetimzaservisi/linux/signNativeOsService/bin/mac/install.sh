#!/bin/bash
sudo cp -f /Library/TurksatImzaServis/tr.com.turksat.signNativeOsService.plist /Library/LaunchDaemons/tr.com.turksat.signNativeOsService.plist
sudo launchctl load /Library/LaunchDaemons/tr.com.turksat.signNativeOsService.plist
sudo launchctl start signNativeOsService