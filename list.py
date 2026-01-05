lst1=[1,2,3,4,5,6] #in list string are always [] this backet
lst2=["red","green","blue"]
print(lst1)
print(lst2)

# if i want to put string and integer in 1 list this is posible.(different data type)
details=["soumen",20,"cse",8.9]
print (details)
#list index(here we print element which present in list by their index)
marks=[3,4,5,"soumen","true"]
print(len(marks))
print(marks)
print(marks[0])
print(marks[1])
print(marks[2])
print(marks[3])
print(marks[4]) # here list length is 5 but index always start from 0,if we put 5 index there it prints error

#accessing list items(here we can access any element or item by their index )
color=["red","green","blue","yellow"]
print(color)
print(color[1])
print(color[3])

#positive indexing (here we access element by  positive index no)
color=["red","green","blue","yellow"]#(here element index like start from 0,1,2,3 for 4 length)
print(color)
print(color[0])
print(color[3])

#negative indexing (here we access element by negative index no)(here for 5 length our index is -5)
color=["red","green","blue","yellow","purple"]#(here element index like start from last element "purple"index is -1,"yellow"-2,..)
print(color)
print(color[-1])
print(color[-3])

# for understaing easily negative index we can flow this
marks=[3,4,5,"soumen","true",6,7]
print(marks[-4])#negative index
#simple process to solve negative index make it first positive like this (all are same )
print(marks[len(marks)-4])#we make positive from negative like this
#or
print(marks[7-4])#here we subtract element index from total length
#or
print(marks[3]) #all are same

# we can check by "in" any item are present in list or not like this 
color=["red","green","blue","yellow","purple"]
if "purple" in color :
    print("purple is present in the list")
else:
    print("purple is not present in the list")
#if here anything i write which not present in the list it prints else statement
if "white" in color:
    print("white is present in the list")
else:
    print("white is not present in the list")
#2nd example(here we can access any part of any item by in like this)
marks=[2,3,4,"soumen",7]
if "men" in "soumen":
    print("yes")
else:
    print("no")
if "omen" in "soumen":#omen is not presnt so no if here we give oumen then print yes
    print("yes")
else:
    print("no")

#range of index (here we can print any index to any index)
animals=["cat","dog","bat","mouse","pig","horse","donkey","goat","cow"]
print(animals[3:7])#positive here we want print from index 3 to length 7 
print(animals[-7:-2])#negative here we want print from index -7to length -2

animals=["cat","dog","bat","mouse","pig","horse","donkey","goat","cow"]
print(animals[4:])#positive here we want print from index 4 to end 
print(animals[-4:])#negative here we want print from index -4to end

animals=["cat","dog","bat","mouse","pig","horse","donkey","goat","cow"]
print(animals[:7])#positive here we want print from start to length 7 
print(animals[:-2])#negative here we want print from start to length -2

animals=["cat","dog","bat","mouse","pig","horse","donkey","goat","cow"]
print(animals[3:7:2])#positive here we want print from index 3 to length 7 with 2 step jump
print(animals[-7:-2:2])#negative here we want print from index -7to length -2 with 2 step jump

#condition checks (if the item should be added to the new list or not)
names=["milo","shyam","soumen","lob","ram"]
nameswith_o=[item for item in names if "o" in item]
print(nameswith_o)
#second ex
names=["milo","shyam","soumen","lob","ram"]
nameswith_o=[item for item in names if (len(item)>4)]
print(nameswith_o)


