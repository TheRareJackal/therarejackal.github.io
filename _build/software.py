"""Homepage software entries in display order. Add a public URL when available."""
SOFTWARE = [
    {
        "name": "JStack",
        "description": "JStack gives each project its own group of browser cards. I can keep the docs open beside the page I’m building, then zoom out and find another project without losing my place.",
        "kind": "Browser workspace",
        "platform": "Windows 10/11",
        "status": "Preview 1.0.8 · Free",
        "url": "https://github.com/TheRareJackal/jstack-releases/releases/download/v1.0.8/JStack-Setup-x64.exe",
        "link_label": "Download for Windows",
        "notes_url": "https://github.com/TheRareJackal/jstack-releases/releases/tag/v1.0.8",
        "note": "135 MB installer. Run it to add JStack to your Start menu; it needs no administrator access, and updates install from inside the app. It isn’t code-signed yet, so if SmartScreen warns, choose More info, then Run anyway.",
        "mac": {
            "label": "Download for Mac",
            "platform": "Apple Silicon",
            "status": "Preview 1.0.8 · Free",
            "url": "https://github.com/TheRareJackal/therarejackal.github.io/releases/download/jstack-macos-v1.0.8/JStack-1.0.8-macOS-arm64.dmg",
            "notes_url": "https://github.com/TheRareJackal/therarejackal.github.io/releases/tag/jstack-macos-v1.0.8",
            "note": "macOS 13 or later on Apple Silicon. This preview isn’t notarized by Apple, so macOS may prevent it from opening.",
        },
        "icon": "assets/jstack.svg",
    },
]
