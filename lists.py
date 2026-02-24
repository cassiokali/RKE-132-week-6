import random

item1 = 'apples'
item2 = 'bread'
item3 = 'milk'
item4 = 'eggs'

shopping_list = [item1, item2, item3, item4]

apple_index = shopping_list.index('apples')
shopping_list[apple_index] = 'bananas'

# found = False

# for item in shopping_list:
#     if item == 'milk':
#         found = True
#         break

found = 'milk' in shopping_list

if found:
    print('Milk is already on the list.')
else:
    print('There is no milk on the list.')

shopping_list.sort(reverse=True)
print(shopping_list)

shopping_list.reverse()
print(shopping_list)

# shopping_list.append(input('Insert a request: '))

# shopping_list.extend(['flour', 'sugar', 'baking powder' ])

# shopping_list.remove('apples')

# for item in shopping_list.copy():
#     if item == 'apples':
#         shopping_list.remove(item)

print(f'There are {shopping_list.count('apples')} times apples on the list.')

for item in shopping_list:
    print(item)

print(f'We have {len(shopping_list)} items on the list.')

random_item = random.choice(shopping_list)
print(random_item)