# Password Generator with GUI

A self-contained browser password generator. Passwords are generated in the browser with the Web Crypto API; no password is sent to a server.

## Run on Windows

Double-click `start-password-generator.bat`. It starts a local server on an available port and opens the app in your browser. Keep the console window open while using it.

Requires Python 3 available as `python` on PATH. The app itself has no third-party dependencies.

## Deploy on Render

This repository includes `render.yaml` for a Render Static Site. It serves the project from the repository root and rewrites `/` to `password-generator.html`. There is no build step.
