def second_largest(arr):
    # Remove duplicates using set
    unique_values = list(set(arr))
    
    # If less than 2 distinct elements
    if len(unique_values) < 2:
        return -1
    
    # Find the second largest
    unique_values.sort(reverse=True)
    return unique_values[1]

# Example test cases
print(second_largest([3,1,4,1,5,9,2,6]))  
print(second_largest([10,10,10]))              
print(second_largest([5, 3]))                    
print(second_largest([-1,-2,-3]))          



