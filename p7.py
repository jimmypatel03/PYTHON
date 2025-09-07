#Create a list on python and perform operations:

list=['abcd',786,2.23,'john',70.2]

print(len(list))        #Print length of list

list.append(60)         #Append an item to the list
print(list)

list.insert(0,50)      #Insert an item to the list
print(list)

print(list.index(786))   #Find index number of an item

list.remove(786)        #Remove an item from list
print(list)

del list[1]             #Delete an item with specified index
print(list)
