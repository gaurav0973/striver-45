@echo off
rem Opens Claude Code here, with the DSA book and the video studio at hand.
cd /d "%~dp0"
claude --add-dir "%~dp0..\projects\dsa" --add-dir "%~dp0..\projects\workflows"
