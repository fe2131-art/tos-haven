# haven for TOS 7 (TerraMaster App Center package)

A TOS 7 Docker application package for haven 4.32.0-1,
packaged unmodified from the official upstream Docker image.
Official site: https://github.com/ancsemi/Haven
Help / documentation: https://github.com/ancsemi/Haven
Source repository: https://github.com/fe2131-art/tos-haven
Publisher: fe2131-art

## Package contents

The submitted package (`haven-fe2131art.tar.gz`, attached to this
repository's Releases) contains exactly four files at the root:
`config.ini`, `haven-fe2131art.lang`, `haven-fe2131art.svg` and
`docker-compose.yml`, per Chapter 9 of the TOS 7 Application
Development Guide. This repository holds the package sources
(`src/`), the build script (`build_packages.py`) and the upstream
licence text (`upstream-LICENSE.txt`).

## Privacy policy

Privacy policy: this package stores all application data only in its TOS data folder on this NAS. The packager collects no personal data. Retention period: data is retained only until the user deletes it in the application or uninstalls with data deletion; nothing is retained by the packager. User rights: users can access, correct and delete all of their data at any time through the application and the NAS file manager. Deletion channel: delete the data in the application, remove the app data folder in the NAS file manager, or uninstall with data deletion. Third-party sharing: no data is shared with third parties except as stated in the third-party API disclosure below, and the data actually sent at runtime is limited to what that disclosure states. Security measures: keep the NAS and this application updated, protect the NAS account with a strong password, and use the application on a trusted network as described above. Privacy policy URL: https://github.com/fe2131-art/tos-haven#privacy-policy Licence: packaged unmodified from the official upstream Docker image under the GNU Affero General Public License v3.0 licence; the full licence text and attribution are in the public source repository https://github.com/fe2131-art/tos-haven (upstream-LICENSE.txt) and all trademarks belong to their owners. Third-party API disclosure: outbound traffic, by default: when a message contains a link, the server fetches that URL (User-Agent HavenBot/2.1) to build a link preview, and fetches remote media URLs in messages through the media proxy (enabled by default; fetched media is cached on disk under /data). The posted URL is sent to that link's host; X/Twitter links are fetched via api.fxtwitter.com, YouTube links via www.youtube.com/oembed, Pixiv links via embed.pixiv.net/oembed.php, and Bluesky links via public.api.bsky.app. Admin-triggered only: the update check calls api.github.com/repos/ancsemi/Haven/releases (when an admin opens Settings > Admin > Updates), and the plugin/theme update check calls haven-app.com/blocklist.json and api.github.com (when an admin checks for extension updates). Optional integrations, all off by default and only active when the admin configures them: GIF search (GIPHY/Tenor/Klippy APIs, search text sent), Spotify Listen Together (accounts.spotify.com, api.spotify.com), Discord bridge/import (discord.com/api/v10, cdn.discordapp.com, media.discordapp.net), OIDC login (admin-configured provider), TURN relay, S3 media storage, push notifications (FCM: fcm.googleapis.com, oauth2.googleapis.com, relay us-central1-amni-haven.cloudfunctions.net), Turnstile CAPTCHA (challenges.cloudflare.com), DDNS (api.ipify.org, ipv4.icanhazip.com, checkip.amazonaws.com, plus DuckDNS/Cloudflare DNS), Cloudflare Tunnel (github.com/cloudflare/cloudflared releases). No telemetry is sent. Destinations are the providers' global endpoints (US/EU).

## Licence

Upstream licence: GNU Affero General Public License v3.0
(full text in `upstream-LICENSE.txt`). This packaging is not
affiliated with or endorsed by the upstream project; all
trademarks belong to their owners.

## Third-party API disclosure

Third-party API disclosure: outbound traffic, by default: when a message contains a link, the server fetches that URL (User-Agent HavenBot/2.1) to build a link preview, and fetches remote media URLs in messages through the media proxy (enabled by default; fetched media is cached on disk under /data). The posted URL is sent to that link's host; X/Twitter links are fetched via api.fxtwitter.com, YouTube links via www.youtube.com/oembed, Pixiv links via embed.pixiv.net/oembed.php, and Bluesky links via public.api.bsky.app. Admin-triggered only: the update check calls api.github.com/repos/ancsemi/Haven/releases (when an admin opens Settings > Admin > Updates), and the plugin/theme update check calls haven-app.com/blocklist.json and api.github.com (when an admin checks for extension updates). Optional integrations, all off by default and only active when the admin configures them: GIF search (GIPHY/Tenor/Klippy APIs, search text sent), Spotify Listen Together (accounts.spotify.com, api.spotify.com), Discord bridge/import (discord.com/api/v10, cdn.discordapp.com, media.discordapp.net), OIDC login (admin-configured provider), TURN relay, S3 media storage, push notifications (FCM: fcm.googleapis.com, oauth2.googleapis.com, relay us-central1-amni-haven.cloudfunctions.net), Turnstile CAPTCHA (challenges.cloudflare.com), DDNS (api.ipify.org, ipv4.icanhazip.com, checkip.amazonaws.com, plus DuckDNS/Cloudflare DNS), Cloudflare Tunnel (github.com/cloudflare/cloudflared releases). No telemetry is sent. Destinations are the providers' global endpoints (US/EU).
