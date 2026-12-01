#!/usr/bin/env python3
"""Static safety checks for the Android manifest template used by GeoCampo CI."""

from pathlib import Path
import sys
import xml.etree.ElementTree as ET

ANDROID = "{http://schemas.android.com/apk/res/android}"
TOOLS = "{http://schemas.android.com/tools}"
MANIFEST = Path("platform/android/AndroidManifest.xml.in")
NETWORK_CONFIG = Path("platform/android/res/xml/network_security_config.xml")


def fail(message: str) -> None:
    print(f"::error::{message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> None:
    if not MANIFEST.is_file() or not NETWORK_CONFIG.is_file():
        fail("Android manifest template or network security config is missing")
    try:
        root = ET.parse(MANIFEST).getroot()
        network = ET.parse(NETWORK_CONFIG).getroot()
    except ET.ParseError as exc:
        fail(f"Invalid Android XML: {exc}")
    if root.tag != "manifest":
        fail("Android manifest root element is not <manifest>")
    permissions = {item.get(ANDROID + "name"): item for item in root.findall("uses-permission")}
    for required in ("android.permission.INTERNET", "android.permission.ACCESS_FINE_LOCATION", "android.permission.ACCESS_COARSE_LOCATION"):
        if required not in permissions:
            fail(f"Required permission missing: {required}")
    background = permissions.get("android.permission.ACCESS_BACKGROUND_LOCATION")
    if background is None or background.get(TOOLS + "node") != "remove":
        fail("Background location must remain explicitly removed from the merged manifest")
    application = root.find("application")
    if application is None:
        fail("Android application element is missing")
    cleartext = application.get(ANDROID + "usesCleartextTraffic")
    base = network.find("base-config")
    if base is None:
        fail("Network security config has no base-config")
    anchors = {item.get("src") for item in base.findall("./trust-anchors/certificates")}
    if "system" not in anchors:
        fail("System trust store is not configured")
    if cleartext == "true" or base.get("cleartextTrafficPermitted") == "true":
        print("::warning::Cleartext HTTP is permitted globally; confirm each required endpoint and restrict it where possible")
    if "android.permission.RECORD_AUDIO" not in permissions:
        fail("RECORD_AUDIO is required for audio attachments and video capture with sound")
    print("::notice::RECORD_AUDIO is retained for audio attachments and video capture with sound")
    print("Android manifest and network-security XML validation passed.")


if __name__ == "__main__":
    main()
