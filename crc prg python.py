def divide(g, temp):
    n = len(g)
    temp = list(temp)

    for i in range(len(temp) - n + 1):
        if temp[i] == '1':
            for j in range(n):
                temp[i+j] = str(int(temp[i+j]) ^ int(g[j]))

    return "".join(temp[-(n-1):])


g = input("Enter generator: ")
n = len(g)

m = input("Enter message: ")

# Append n-1 zeros
t = m + (n-1) * "0"

# Calculate CRC
crc = divide(g, t)

print("CRC:", crc)
print("Transmitted message:", m + crc)

# Verify received message
mcrc = input("Enter received message: ")
r = divide(g, mcrc)

if int(r) == 0:
    print("No error detected")
else:
    print("Error detected")

# Toggle LSB to introduce an error
msg = list(m + crc)

if msg[-1] == '0':
    msg[-1] = '1'
else:
    msg[-1] = '0'

msg = "".join(msg)

print("Message after toggling LSB:", msg)

r = divide(g, msg)

if int(r) == 0:
    print("No error detected")
else:
    print("Error detected")