import re

PLATFORM_PATTERNS = {
    "WhatsApp": r"WhatsApp|Image\s\d{4}-\d{2}-\d{2}\sat\s\d{1,2}\.\d{2}\.\d{2}", # Detects text name OR standard timestamp format
    "LinkedIn": r"LinkedIn",
    "Snapchat": r"Snapchat",
    "TikTok": r"TikTok",
    "Instagram": r"Instagram",
    "Facebook": r"Facebook|FB_",
    "YouTube": r"YouTube|ytimg|yt_",
    "X (Twitter)": r"Twitter|Twitter_|X_",
    "Reddit": r"Reddit|R_",
    "Pinterest": r"Pinterest|pin_"
}

def detect_platform_source(filename):
    """
    Detect likely platform source using filename patterns and timestamp layouts.
    """
    for platform, pattern in PLATFORM_PATTERNS.items():
        if re.search(pattern, filename, re.IGNORECASE):
            return platform

    # 32-character cache hash matching
    if re.match(r"^[a-fA-F0-9]{32}$", filename.split('.')[0]):
        return "Cached Social Media Asset"

    # Large CDN numeric asset IDs
    if re.search(r"\d{18,20}", filename):
        return "CDN Export Asset"

    return "Unknown/Native"