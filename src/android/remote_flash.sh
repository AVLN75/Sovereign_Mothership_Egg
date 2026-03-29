#!/bin/bash
cloudflared access tcp --hostname flash.sovereign.egg --url localhost:5037 &
fastboot flash system sealed_rom.img
fastboot reboot
