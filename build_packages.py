#!/usr/bin/env python3
"""Rebuild the haven TOS packages deterministically into dist/."""
import gzip, hashlib, io, json, re, tarfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent
KEY = 'haven'; APP_ID = 'haven-fe2131art'; VERSION = '4.32.0-1'
HOST_PORT = 19571; PUBLISHER = 'fe2131-art'
HELP_URL = 'https://github.com/ancsemi/Haven'; OFFICIAL_URL = 'https://github.com/ancsemi/Haven'
CATEGORY = 'Utilities'
PLATFORMS = ("x86_64", "aarch64")
DISCLOSURE = " Privacy policy: this package stores all application data only in its TOS data folder on this NAS. The packager collects no personal data. Retention period: data is retained only until the user deletes it in the application or uninstalls with data deletion; nothing is retained by the packager. User rights: users can access, correct and delete all of their data at any time through the application and the NAS file manager. Deletion channel: delete the data in the application, remove the app data folder in the NAS file manager, or uninstall with data deletion. Third-party sharing: no data is shared with third parties except as stated in the third-party API disclosure below, and the data actually sent at runtime is limited to what that disclosure states. Security measures: keep the NAS and this application updated, protect the NAS account with a strong password, and use the application on a trusted network as described above. Privacy policy URL: https://github.com/fe2131-art/tos-haven#privacy-policy Licence: packaged unmodified from the official upstream Docker image under the GNU Affero General Public License v3.0 licence; the full licence text and attribution are in the public source repository https://github.com/fe2131-art/tos-haven (upstream-LICENSE.txt) and all trademarks belong to their owners. Third-party API disclosure: outbound traffic, by default: when a message contains a link, the server fetches that URL (User-Agent HavenBot/2.1) to build a link preview, and fetches remote media URLs in messages through the media proxy (enabled by default; fetched media is cached on disk under /data). The posted URL is sent to that link's host; X/Twitter links are fetched via api.fxtwitter.com, YouTube links via www.youtube.com/oembed, Pixiv links via embed.pixiv.net/oembed.php, and Bluesky links via public.api.bsky.app. Admin-triggered only: the update check calls api.github.com/repos/ancsemi/Haven/releases (when an admin opens Settings > Admin > Updates), and the plugin/theme update check calls haven-app.com/blocklist.json and api.github.com (when an admin checks for extension updates). Optional integrations, all off by default and only active when the admin configures them: GIF search (GIPHY/Tenor/Klippy APIs, search text sent), Spotify Listen Together (accounts.spotify.com, api.spotify.com), Discord bridge/import (discord.com/api/v10, cdn.discordapp.com, media.discordapp.net), OIDC login (admin-configured provider), TURN relay, S3 media storage, push notifications (FCM: fcm.googleapis.com, oauth2.googleapis.com, relay us-central1-amni-haven.cloudfunctions.net), Turnstile CAPTCHA (challenges.cloudflare.com), DDNS (api.ipify.org, ipv4.icanhazip.com, checkip.amazonaws.com, plus DuckDNS/Cloudflare DNS), Cloudflare Tunnel (github.com/cloudflare/cloudflared releases). No telemetry is sent. Destinations are the providers' global endpoints (US/EU)."
def config_ini(platform):
    cfg = {"id": APP_ID, "icon": f"/images/icons/{APP_ID}.svg",
        "publisher": PUBLISHER, "path": "http://${ip}:%d" % HOST_PORT,
        "exec": True, "open_path": True, "resize": True, "maxmin": True,
        "width": 0, "height": 0, "help": HELP_URL, "version": VERSION,
        "beta": False, "low_version": "TOS7.0", "category": [CATEGORY],
        "depend": ["DockerEngine"], "relation": ["docker", "DockerEngine"],
        "platform": platform, "official": OFFICIAL_URL,
        "application_type": "docker", "system_id": "", "package": "",
        "compose_project": APP_ID, "user": APP_ID,
        "allow_open_in_mobile": False}
    return json.dumps(cfg, indent=2, ensure_ascii=False) + "\n"
def inject(lang):
    block = DISCLOSURE.replace('"', "'")
    out = []
    for line in lang.splitlines():
        m = re.match(r'^(\s*descript\s*=\s*")(.*)("\s*)$', line)
        if m and "Privacy policy:" not in m.group(2):
            line = m.group(1) + m.group(2) + block + m.group(3)
        else:
            m2 = re.match(r"^(\s*descript\s*=\s*)(\S.*)$", line)
            if m2 and "Privacy policy:" not in m2.group(2):
                line = m2.group(1) + m2.group(2) + block
        out.append(line)
    return "\n".join(out) + ("\n" if lang.endswith("\n") else "")
def render_files(platform):
    src = ROOT / "src" / KEY
    lang = (src / f"{KEY}.lang").read_text(encoding="utf-8")
    assert "__PUBLISHER__" in lang
    lang = inject(lang).replace("__PUBLISHER__", PUBLISHER)
    compose = (src / "docker-compose.yml").read_text(encoding="utf-8")
    assert "__APP_ID__" in compose
    compose = compose.replace("__APP_ID__", APP_ID)
    icon = (src / f"{KEY}.svg").read_bytes()
    return {"config.ini": config_ini(platform), f"{APP_ID}.lang": lang,
            f"{APP_ID}.svg": icon, "docker-compose.yml": compose}
def write_tar(tar_path, files):
    with open(tar_path, "wb") as raw:
        with gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) as gz:
            with tarfile.open(fileobj=gz, mode="w") as tar:
                for name in sorted(files):
                    data = files[name]
                    if isinstance(data, str):
                        data = data.encode("utf-8")
                    info = tarfile.TarInfo(name)
                    info.size = len(data); info.mtime = 0
                    info.uid = info.gid = 0
                    info.uname = info.gname = ""; info.mode = 0o644
                    tar.addfile(info, io.BytesIO(data))
def main():
    for platform in PLATFORMS:
        out = ROOT / "dist" / platform
        out.mkdir(parents=True, exist_ok=True)
        tar_path = out / f"{KEY}_{platform}.tar.gz"
        write_tar(tar_path, render_files(platform))
        print(tar_path, hashlib.sha256(tar_path.read_bytes()).hexdigest())
if __name__ == "__main__":
    main()
