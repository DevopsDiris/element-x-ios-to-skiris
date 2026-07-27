import os

path = '/Users/giris/skiris-build/element-x-ios/ElementX/Sources/Screens/Authentication/StartScreen/View/AuthenticationStartLogo.swift'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

old_code = '''        } else {
            appLogoImage
                .modifier(AuthenticationBrandLogoModifier(scale: 1,
                                                          hideBrandChrome: hideBrandChrome,
                                                          isOnGradient: isOnGradient))
        }'''

new_code = '''        } else {
            appLogoImage
                .resizable()
                .scaledToFit()
                .frame(width: 100, height: 100)
                .modifier(AuthenticationBrandLogoModifier(scale: 1,
                                                          hideBrandChrome: hideBrandChrome,
                                                          isOnGradient: isOnGradient))
        }'''

content = content.replace(old_code, new_code)

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
print('Logo size patched!')
