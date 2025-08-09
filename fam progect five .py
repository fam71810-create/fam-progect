
my_list =[]

my_list2 =[]


def  append_atask(x):

    my_list.append(x)
    return my_list

def remove_atask(x , num):

    if num == "1" :
         my_list.remove(x)
         return my_list
    elif num == "2":
        my_list2.remove(x)
        return my_list2
    else:
        return "please choose 1 or 2" 

    

def see_atask(x):
    

    if x == "1" :
        if len(my_list) == 0 :
            print("you not append task::")
        else:
            return my_list
    elif x == "2":
        if len(my_list2) == 0 :
            print("you not append task::")
        else:
            return my_list2
        
    else:
        return "please choose 1 or 2"        
    

def write_finish(x):

    if x in my_list:

        my_list.remove(x)
        my_list2.append(x)

        for one_items in my_list2:
            z = 1
            return f"{z} == {one_items} is finished :"
            z+=1
        
    else:
        my_list2.append(x)

        for one_items in my_list2:
            z = 1
            return f"{one_items} is finished :"
                

while  True :
    the_q = input ("choose 1 == append , 2 == remove , 3 ==see a task , 4 == write finish , 5 == closed ?")
    if the_q == "1":

        x = input("enter the task ::\n")
        print( append_atask(x))

    elif the_q == "2":

        x = input("enter the task ::\n")
        num =input("you need remove the task from (the task is not finish == 1) or(the task is  finish == 2)")

        print(remove_atask(x , num))

    elif the_q == "3" :
        x =input(" you need atask finish == 2 , atask not finish == 1 ::")
        print(see_atask(x)) 

    elif the_q == "4" :

        x = input("enter the task ::\n")
        print(write_finish(x))

    elif the_q == "5":
        break

    else:
        print("please choose from 1 to five ::")         

print(my_list)

print(my_list2)


folder = open("fam.txt" , "w")

folder.writelines(my_list)
folder.writelines(my_list2)
