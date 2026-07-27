import os

path = '/Users/giris/skiris-build/element-x-ios/ElementX/SupportingFiles/target.yml'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace('- webcredentials:*.element.io', '- webcredentials:meet.airistech.ai\n        - applinks:meet.airistech.ai')

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
print('target.yml patched!')
