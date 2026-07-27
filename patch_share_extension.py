import os

path = '/Users/giris/skiris-build/element-x-ios/ShareExtension/SupportingFiles/target.yml'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace('PRODUCT_BUNDLE_IDENTIFIER: ${BASE_BUNDLE_IDENTIFIER}.shareextension', 'PRODUCT_BUNDLE_IDENTIFIER: ${BASE_BUNDLE_IDENTIFIER}.share')

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
print('ShareExtension target.yml patched!')
