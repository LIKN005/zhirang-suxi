import os

total = 0
for file in os.listdir('.'):
    if file.endswith('.py'):
        with open(file, 'r', encoding='utf-8') as f:
            lines = len(f.readlines())
            print(f'{file}: {lines} 行')
            total += lines
print(f'\n总计: {total} 行')