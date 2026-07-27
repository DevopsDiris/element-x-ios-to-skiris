import os

app_settings_path = '/Users/giris/skiris-build/element-x-ios/ElementX/Sources/Application/Settings/AppSettings.swift'
with open(app_settings_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace all occurrences of skiris.airistech.ai with meet.airistech.ai
content = content.replace('skiris.airistech.ai', 'meet.airistech.ai')

# Replace the custom URL scheme with HTTPS
content = content.replace('air.airistech.skiris://oauth/callback', 'https://meet.airistech.ai/oidc/callback')

with open(app_settings_path, 'w', encoding='utf-8') as f:
    f.write(content)
print("AppSettings.swift updated with unified domain!")
