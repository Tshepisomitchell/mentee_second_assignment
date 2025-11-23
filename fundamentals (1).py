# TODO: return shape from user input (it can't be blank and must be a valid shape!)     
def get_shape()-> str:
    shape = ("triangle","square","rectangle","circle")

    while True:
        user_shape = input("Type your shape!").strip().lower()

        if not shape:
            print("Error, shape cannot be blank")
            continue

        if user_shape not in shape:
            print("invalid shape! please enter a valid shape")
            continue

        return user_shape
    
#print(get_shape())
# TODO: return height from user input (it must be int!)
#       The maximum possible height must be 80
def get_height()->int:
    max_height = 80

    while True:

        user_input = input("Enter the height!").strip()

        if not user_input.isdigit():
            print("Please enter an integer!")

        height = int(user_input)

        if height > max_height:
            print("Height must be less than 80!")

        elif height <= 0:
            print("Height must be greater than zero")

        return height

print(get_height())


# TODO: Complete the required shapes below
#       with reference to the unittests
def draw_square(height:int)->None:
    if height <= 0:
        print("height must be a positive integer")
        return

    for i in range(height):
        print(height * "*")
#height = 3
#draw_square(height)
    
"""
    Draws a square pattern of asterisks (*) with the given height and width.
    
    Parameters:
        height (int): The height and width of the square. Must be a positive integer.
        
    Returns:
        None: Prints the square pattern directly to console.
        
    """
    

def draw_pyramid(height:int)->None:
    
    """
    Draws a centered pyramid pattern of asterisks (*) with the given height.
    
    Parameters:
        height (int): The height of the pyramid. Must be a positive integer.
        
    Returns:
        None: Prints the pyramid pattern directly to console.
        
    """
    if height <= 0:
        raise ValueError("height must be a positive integer")
    
    for i in range(1, height + 1):
        space = " " * (height - i)
        star = "*" * (2 * i - 1)
        print(space + star)
height = 4
draw_pyramid(height)

def draw_triangle(height:int)->None:
    
    """
    Draws a number triangle where each row contains sequential numbers from 1 to the row number.
    
    Parameters:
        height (int): The height of the triangle. Must be a positive integer.
        
    Returns:
        None: Prints the triangle pattern directly to console.
    
        
    """
    if height <= 0:
        raise ValueError("the height must be a positive integer")
    
    for i in range(1, height + 1):
        row = ""
        for num in range(1,i + 1):
            row = row + str(num)
        print(row)

#height = 5
#draw_triangle(height)

def draw_triangle_reversed(height:int)->None:
    
    """
    Draw an inverted number triangle where each row begins with its position number, 
    with the top row having the most repeated numbers and each row below having one fewer repetition.
    
    Parameters:
        height (int): The height of the triangle. Must be a positive integer.
        
    Returns:
        None: Prints the inverted triangle pattern directly to console.
        

    """
    if height <= 0:
        raise ValueError("Height must be a positive integer")
    
    for i in range(height,0, -1):
        row = ""
        for num in range(1,i + 1):
            row = row + str(num)
        print(row)

#height = 5
#draw_triangle_reversed(height)
    

def draw_triangle_multiplication(height:int)->None:
    
    """
    Draws a multiplication triangle where each row shows products of the row number.
    
    Parameters:
        height (int): The height of the triangle. Must be a positive integer.
        
    Returns:
        None: Prints the multiplication triangle pattern directly to console.
        
    """
    if height <= 0:
        raise ValueError("height must a positive integer")
    for i in range(1,height + 1):
        row_number = ""
        for num in range(1, i + 1):
            product = i * num
            row_number += str(product) + " "
        print(row_number)
height = 3
draw_triangle_multiplication(height)


def draw_triangle_prime(height:int)->None:
    
    """
    Draws a triangle of prime numbers where each row contains the first n primes
    that fit the row width.
    
    Parameters:
        height (int): The height of the triangle. Must be a positive integer.
        
    Returns:
        None: Prints the prime number triangle pattern directly to console.
        
    """
    if height <= 0:
        raise ValueError("height must be a positive number")
    
    def is_prime(n: int) -> bool:
        if n < 2:
            return False
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                return False
        return True
    primes = []
    num = 2
    while len(primes) < height * (height + 1) // 2: 
        if is_prime(num):
            primes.append(num)
        num += 1

    index = 0
    for i in range(1, height + 1):
        row_primes = primes[index:index + i]
        print(" ".join(str(p) for p in row_primes))
#height = 5
#draw_triangle_prime(height)
                
# TODO: add support for other shapes
def draw(shape:str, height:int)->None:
    
    """
    Main drawing function that calls the appropriate shape-specific drawing function
    based on the requested shape type.
    
    Parameters:
        shape (str): The type of shape to draw. Must be one of:
            - "square": A square of asterisks
            - "triangle_reversed": Inverted triangle of repeated row numbers
            - "triangle": Triangle of sequential numbers
            - "triangle_multiplication": Triangle of multiplication products
            - "pyramid": Centered pyramid of asterisks
            - "triangle_prime": Triangle of prime numbers
        height (int): The height of the shape. Must be a positive integer.
        
    Returns:
        None: Prints the requested shape pattern directly to console.
    """
    if height <= 0:
        raise ValueError("Height must be a positive integer.")
    
    shape = shape.lower()
    
    if shape == "square":
        square = draw_square(height)
        print(square)

    elif shape == "triangle":
        triangle = draw_triangle(height)
        print(triangle)

    elif shape == "triangle_reversed":
        triangle_reversed = draw_triangle_reversed(height)
        print(triangle_reversed)

    elif shape == "triangle_multiplication":
        triangle_multiplication = draw_triangle_multiplication(height)
        print(triangle_multiplication)

    elif shape == "pyramid":
        pyramid = draw_pyramid(height)
        print(pyramid)
    
    elif shape == "triangle_prime":
        triangle_prime = draw_triangle_prime(height)
        print(triangle_prime)

    else:
        raise ValueError("Uknown shape")
shape = square
height = 8
draw(shape,height)


# TODO: (standalone function) - Solve Pascal's Triangle
def pascal_triangle(n):
    """
    Generates Pascal's triangle and returns the final row as a list.

    Parameters:
    n (int): The row number of Pascal's triangle to generate (0-based index).

    Returns:
    list: The final row of Pascal's triangle as a list.

    Formula for Pascal's Triangle:
    Each element in Pascal's triangle can be calculated using the following formula:

    C(n, k) = n! / (k! * (n-k)!)

    Where:
    - n is the row number (0-based index)
    - k is the column number (0-based index)
    - C(n, k) represents the value at row n and column k in Pascal's triangle
    - n! represents the factorial of n

    To generate a row of Pascal's triangle, iterate over the columns from 0 to n.
    Calculate each element using the formula and store them in a list to form the row.
    Repeat this process for each row up to the desired row number.

    Example:
     * Input: n = 6
     * Output:
     *           1
     *         1   1
     *       1   2   1
     *     1   3   3   1
     *   1   4   6   4   1
     * 1   5  10   10  5   1
    """
    if n < 0:
        raise ValueError("Row number must be non-negative.")

    row = [1]
    for k in range(1, n + 1):
        next_val = row[-1] * (n - k + 1) // k
        row.append(next_val)

    return row



if __name__ == "__main__":
    shape_param = get_shape()
    height_param = get_height()
    draw(shape_param, height_param)
    