@echo off
rem Drag one or more .tif files onto this file to scale them (overwrites the originals).
for %%F in (%*) do powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0scale-geotiff.ps1" "%%~F"
pause
