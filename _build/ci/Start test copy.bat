@echo off
rem Starts this copy of EventGhost with its own settings, stored in the
rem "config" folder next to this file. An installed EventGhost keeps its own
rem settings, but close it first: only one copy can run at a time.
start "" "%~dp0EventGhost.exe" -configdir "%~dp0config"
