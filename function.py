def first_last_elemnts(lst):
    
    if len(lst) < 1:
        return[] 
    return[lst[0], lst[-1]]

# test the function
a = [5,10,15,20,25]
result = first_last_elemnts(a)
print("original list:",a)
print("new list with first and last elements:",result)