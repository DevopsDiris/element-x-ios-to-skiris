import os

path = '/Users/giris/skiris-build/element-x-ios/ElementX/Sources/Application/Settings/AppSettings.swift'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace default server
old_server = 'private(set) var accountProviders = ["matrix.org"]'
new_server = 'private(set) var accountProviders = ["skiris-server.airistech.ai"]'
content = content.replace(old_server, new_server)

# Replace OAuth Redirect URL
old_redirect = 'private(set) nonisolated(unsafe) var oAuthRedirectURL: URL! = URL(string: "https://element.io/oauth/ios/\\(InfoPlistReader.main.bundleIdentifier)")'
new_redirect = 'private(set) nonisolated(unsafe) var oAuthRedirectURL: URL! = URL(string: "https://meet.airistech.ai/oidc/callback")'
content = content.replace(old_redirect, new_redirect)

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
print("AppSettings.swift successfully patched.")
