# Get the range from the user
start = int(input("Enter the starting number: "))
end = int(input("Enter the ending number: "))

# Create empty lists to store the squares
all_squares = []
even_squares = []
odd_squares = []

# Loop through the range (end + 1 so the ending number is included)
for num in range(start, end + 1):
    square = num ** 2
    all_squares.append(square)
    
    # Separate even and odd values
    if square % 2 == 0:
        even_squares.append(square)
    else:
        odd_squares.append(square)

# Display the results
print("\nAll squares:", all_squares)
print("Even squares:", even_squares)
print("Odd squares:", odd_squares)