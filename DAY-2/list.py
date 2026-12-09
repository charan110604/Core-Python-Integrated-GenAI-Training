# Python list methods demonstration

fruits = [1, 2.5, "apple", True]
print("Original list:", fruits)

# append() - add one item at the end
fruits.append("orange")
print("append():", fruits)

# extend() - add items from another iterable
fruits.extend(["mango", "banana"])
print("extend():", fruits)

# insert() - add an item at a specific position
fruits.insert(1, "grape")
print("insert():", fruits)

# remove() - remove the first matching item
fruits.remove("banana")
print("remove():", fruits)

# pop() - remove and return an item by index
removed_item = fruits.pop(2)
print("pop():", fruits, "| Removed:", removed_item)

# index() - find the first position of an item
print("index():", fruits.index("grape"))

# count() - count how many times an item occurs
print("count():", fruits.count("banana"))

# sort() - arrange items in ascending order
fruits.sort(key=str)
print("sort():", fruits)

# reverse() - reverse the list order
fruits.reverse()
print("reverse():", fruits)

# copy() - create a separate copy of the list
fruits_copy = fruits.copy()
print("copy():", fruits_copy)

# clear() - remove all items
fruits_copy.clear()
print("clear():", fruits_copy)
