#numbers = ["40", "16", "30"]

#result = list(sorted(map(lambda x:int(x)*2,numbers)))

#print(result)

def prime(n):
    result=[]
    for i in range(2,n+1):
        for divisor in range(2,i):
            if i%divisor==0:
                break
        else:
            result.append(i)
    return result
print(prime(8))
prime(7)

flavors = ["Vanilla", "Caramel", "Hazelnut", "Mocha"]

# 1. Pop by index: Remove slot 1 and save the bottle
popped_bottle = flavors.pop(2) # Removes "Caramel"
print(popped_bottle) 
print(flavors)# Output: Caramel
# 2. Remove by name: Find "Mocha" and discard it
flavors.remove("Vanilla")
print(flavors) # Output: ['Vanilla', 'Hazelnut']
signature_blend = ("Vanilla", "Caramel", "Hazelnut")

# We read the recipes without modifying the parent tuple
print(f"To make the House Blend, use: {signature_blend[0]} and {signature_blend[1]}")