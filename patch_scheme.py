import os
import plistlib

# 1. Modify AppSettings.swift
app_settings_path = '/Users/giris/skiris-build/element-x-ios/ElementX/Sources/Application/Settings/AppSettings.swift'
with open(app_settings_path, 'r', encoding='utf-8') as f:
    content = f.read()

old_redirect = 'private(set) nonisolated(unsafe) var oAuthRedirectURL: URL! = URL(string: "https://meet.airistech.ai/oidc/callback")'
new_redirect = 'private(set) nonisolated(unsafe) var oAuthRedirectURL: URL! = URL(string: "air.airistech.skiris://oauth/callback")'
content = content.replace(old_redirect, new_redirect)

old_redirect2 = 'private(set) nonisolated(unsafe) var oAuthRedirectURL: URL! = URL(string: "https://element.io/oauth/ios/\\(InfoPlistReader.main.bundleIdentifier)")'
content = content.replace(old_redirect2, new_redirect)

with open(app_settings_path, 'w', encoding='utf-8') as f:
    f.write(content)
print("AppSettings.swift updated with custom scheme.")

# 2. Modify Info.plist
info_plist_path = '/Users/giris/skiris-build/element-x-ios/ElementX/SupportingFiles/Info.plist'
try:
    with open(info_plist_path, 'rb') as fp:
        plist = plistlib.load(fp)
    
    url_types = plist.get('CFBundleURLTypes', [])
    scheme_exists = False
    for ut in url_types:
        if 'air.airistech.skiris' in ut.get('CFBundleURLSchemes', []):
            scheme_exists = True
            break
    
    if not scheme_exists:
        url_types.append({
            'CFBundleTypeRole': 'Editor',
            'CFBundleURLName': 'Skiris',
            'CFBundleURLSchemes': ['air.airistech.skiris']
        })
        plist['CFBundleURLTypes'] = url_types
        with open(info_plist_path, 'wb') as fp:
            plistlib.dump(plist, fp)
        print("Info.plist updated with custom URL scheme.")
    else:
        print("Scheme already exists in Info.plist.")
except Exception as e:
    print("Error modifying Info.plist:", e)
