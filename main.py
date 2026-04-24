# tools = ['Laptop', 'Monitor', 'Keyboard', 'Mouse']
# # goal print laptop out of our list
# print(tools[0])
# # grab mouse from tool kit
# print(tools[-1])

# # remove monitor and keyboard from my bag but save in a new list
# # stop index is not inclusive
# removed = tools [1:3]
# print(removed)

# tools[1] ='webcam'
# print(tools)

# tools.append('desk')
# print(tools)

# tools.insert(1, 'headphones')
# print(tools)

# tools.remove('Keyboard')

# numOfItems = len(tools)
# print(f'Tool Length:')

# # pass by reference

# og_list = [1, 2, 3]

# # this does not create a copy, its the same list

# new_reference = og_list

# new_reference.append(4)

# print('ref list:', new_reference)
# print('og list:', og_list)

# # part 3

# #lists and functions
# recent_first = [1989, 1991, 1997, 2000]
# recent_last = [2022, 2018, 2016, 2011]

# def reorder_years(recentfirst, recnentlast)
#     recentlast.reverse()

#     recentfirst.extend(recent_last)

#     return recentfirst
# print(recent_first)


car = {
    'door': 4,
    'horsepower': 40,
    'color': 'red',
    'make': 'honda',
    'model': 'civic',

}

print(car.get('model'))
print(car)

keys = ['a', 'b', 'c']
values = ['apple', 'banana', 'chocolate']

new_dict = (zip(keys, values))

print(new_dict)