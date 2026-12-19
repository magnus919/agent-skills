# Open Plantbook first use

Run commands from the installed houseplants directory. Load on first-use setup, credentials_missing, credentials_invalid, credentials_insecure or oauth_required. Ordinary plant care works offline.

## Recover a blocked lookup

1. Remember the original read. On exit 3 inspect the structured error. Only credentials_missing starts first-use setup. If the keeper already requested setup, proceed. Otherwise offer to open Open Plantbook and save credentials locally. Explain that OAuth also enables writes. Consent to setup covers no plant changes.
2. Run `python3 scripts/openplantbook.py auth setup --open-browser --json` once on the keeper's computer. This opens [API keys](https://open.plantbook.io/apikey/) and starts a private local credential dialog. If the browser fails, present that same link. Hand control to the keeper before sign-in. Never inspect the page, dialog, clipboard or credential file.
3. Say “Sign in or register with Open Plantbook, generate a client ID and client secret under API keys, and paste both into the local Open Plantbook setup window. Choose Save, then tell me when you’re done. The secret is shown only once. Keep the page open until Save succeeds. Keep both values out of chat.”
4. If no local GUI is available, give the link and the absolute installed script path for the keeper to run privately with `auth setup --terminal` on the CLI host. Both prompts require a user-controlled terminal with echo disabled. Never run that mode through agent logs. For unattended systems use secret injection instead.
5. On completion run `python3 scripts/openplantbook.py auth check --json`. On verified success retry the original read once. For a pending mutation return to preview and authorization. On cancellation stop setup and offer offline help. On network failure preserve configuration and report the failure. Never loop or regenerate credentials automatically.

## Other errors

Use `auth status --json` for source and mode only. Partial environment settings override file lookup and must be corrected privately. For unsafe files report the permission problem. For rejected credentials direct the keeper to verify their existing pair privately. A restricted token can still do lookups. Explain OAuth before changing access. Never overwrite a working configuration on first use.

## Storage and recovery

The [API](https://open.plantbook.io/api/docs/) uses the OAuth client credentials grant. There is no browser callback. The local dialog requires Tk and a desktop. Close it to cancel. It times out after ten minutes. Save tests a real search before publishing the file without replacement. Verify with `auth check` after the dialog closes.

On POSIX the default is `~/.config/openplantbook/credentials.json` under a private 0700 directory, or use an absolute XDG_CONFIG_HOME instead of ~/.config. The owner-only 0600 file holds plaintext client_id and client_secret. Other processes under the same account can read it. Use an isolated account for untrusted agents. For rotation, revoke the old credentials at the provider and have the keeper secure the old file outside the active path before setup. Never remove or display the file on their behalf.

For automation inject OPB_CLIENT_ID and OPB_CLIENT_SECRET into the CLI environment through a secret manager. Alternatively supply OPB_API_TOKEN alone for search and detail. Any of these variables takes precedence over the entire file. Mixed or incomplete sets fail. Avoid command arguments, shell tracing, environment dumps and shared logs. The client obtains short-lived bearer tokens in memory as needed. A successful check proves read access only.
