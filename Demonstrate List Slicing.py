# 1. Creates a list of numbers from 1 to 10.
# range(1, 11) will generate numbers from 1 up to (but not including) 11.
original_list = list(range(1, 11))
print(f"Original list: {original_list}")

# 2. Extracts the first five elements from the list.
# Slicing [0:5] takes elements from index 0 up to (but not including) index 5.
extracted_elements = original_list[0:5]
print(f"Extracted first five elements: {extracted_elements}")

# 3. Reverses these extracted elements.
# The .reverse() method reverses the list in-place.
# Alternatively, you can use sliced[::-1] to create a new reversed list.
reversed_elements = extracted_elements[::-1] # This creates a new reversed list
# If you wanted to reverse in-place (modifying extracted_elements), you would do:
# extracted_elements.reverse()
# print(f"Reversed extracted elements (in-place): {extracted_elements}") # then print extracted_elements

# 4. Prints both the extracted list and the reversed list.
print(f"Reversed extracted elements: {reversed_elements}")
