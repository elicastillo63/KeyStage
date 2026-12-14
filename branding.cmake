# The product's name and identity: the ONE place to change it.
#
# Everything the user sees comes from here: window titles, the splash
# screen, messages, the Windows settings and log folders, the setlist file
# extension, the executable's name and the name other apps see for our MIDI
# and audio connections. Edit, rebuild, done.
#
# Internal code names (the C++ namespace `gigchain`, target and folder
# names) are not branding and do not change with it.

set(PRODUCT_BRAND "KeyStage")                  # the family name
set(PRODUCT_EDITION "")                    # this product in the family
set(PRODUCT_NAME "KeyStage")
set(PRODUCT_VERSION "0.14.0")

# Windows settings live under HKCU\Software\<ORGANIZATION>\<PRODUCT_NAME>,
# logs and caches under %LOCALAPPDATA%\<ORGANIZATION>\<PRODUCT_NAME>.
set(PRODUCT_ORGANIZATION "${PRODUCT_BRAND}")

set(PRODUCT_EXECUTABLE "KeyStage")             # KeyStage.exe
set(PRODUCT_BUNDLE_ID "us.elicastillo.keystage") # the Mac's app id: never changes after the first release
set(PRODUCT_FILE_EXTENSION "keystage")         # setlists: <name>.keystage
set(PRODUCT_WEBSITE "https://github.com/elicastillo63/KeyStage")
set(PRODUCT_HOMEPAGE "https://github.com/elicastillo63/KeyStage") # the download site (its Support page: support.html)

# The splash screen picture. The name is part of this picture, so a rename
# needs a new picture too. Rounded corners should be transparent.
set(PRODUCT_SPLASH_IMAGE "${CMAKE_CURRENT_LIST_DIR}/branding/splash.png")
set(PRODUCT_BRAND_DIR "${CMAKE_CURRENT_LIST_DIR}/branding") # images and the Mac's Info.plist

# The app's icon (the .exe in Explorer, the taskbar, its windows), made from
# branding/gigchain-icon.png (the KeyStage logo) by tools/make-icon.ps1.
set(PRODUCT_ICON "${CMAKE_CURRENT_LIST_DIR}/branding/app.ico")

# What Windows shows in the .exe's Properties and in Apps & Features, and the
# installer's wording.
set(PRODUCT_DESCRIPTION "${PRODUCT_NAME} - live keyboard rig host")
set(PRODUCT_PUBLISHER "${PRODUCT_BRAND}")
set(PRODUCT_COPYRIGHT "Copyright (C) 2026 KeyStage contributors. Based on GigChain Keys, Copyright (C) 2026 GigChain contributors. GPL-3.0-or-later.")
# The installer's identity: upgrades find the installed copy by it. Never change it.
set(PRODUCT_INSTALLER_ID "79B0094F-1199-4A0E-BBEC-F924996C4503")

# Earlier names. Settings saved under them are carried over on first start,
# and a test checks the source never mentions them. On a rename, add the
# current values here.
set(PRODUCT_PREVIOUS_SETTINGS "OpenStage/OpenStage;GigChain/GigChain Keys")   # organization/application
set(PRODUCT_PREVIOUS_FILE_EXTENSIONS "openstage;gigchain")      # old setlists: <name>.openstage.json
