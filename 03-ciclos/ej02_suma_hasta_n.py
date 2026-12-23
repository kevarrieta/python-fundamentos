#? Case 1: n = 5
#* Expected result: 15

#? Case 2: n = 10
#* Expected result: 55

#? Case 3: n = 1
#* Expected result: 1

# Ask the user to enter a number
n = int(input("Ingresa un número: "))
suma = 0
for i in range (1,n + 1): # Repeat the loop from 1 to n
    suma = suma + i # Add the current number to the total sum
print(f"{suma}")