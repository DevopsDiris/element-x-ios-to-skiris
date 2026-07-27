import os
import re

path = '/Users/giris/skiris-build/element-x-ios/ElementX/Sources/Application/Settings/AppSettings.swift'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace all element.io with skiris.airistech.ai in URL definitions
content = re.sub(r'\"https://element\.io([^\"]*)\"', r'"https://skiris.airistech.ai\1"', content)

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
print("AppSettings.swift URLs successfully patched.")
