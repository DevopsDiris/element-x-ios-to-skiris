import os

path = '/Users/giris/skiris-build/element-x-ios/app.yml'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace('APP_DISPLAY_NAME: Element X', 'APP_DISPLAY_NAME: Skiris')
content = content.replace('PRODUCTION_APP_NAME: Element', 'PRODUCTION_APP_NAME: Skiris')
content = content.replace('APP_GROUP_IDENTIFIER: group.io.element', 'APP_GROUP_IDENTIFIER: group.air.airistech.skiris')
content = content.replace('BASE_BUNDLE_IDENTIFIER: io.element.elementx', 'BASE_BUNDLE_IDENTIFIER: air.airistech.skiris')
content = content.replace('DEVELOPMENT_TEAM: 7J4U792NQT', 'DEVELOPMENT_TEAM: 6DW9V9V9BA')
content = content.replace('CLASSIC_APP_GROUP_IDENTIFIER: group.im.vector', 'CLASSIC_APP_GROUP_IDENTIFIER: group.air.airistech.classic')

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
print('app.yml patched!')
