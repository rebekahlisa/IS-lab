def encrypt(text,shift):
	result=""
	for ch in text:
		if ch.isalpha():
			if ch.isupper():
				result+=chr((ord(ch)-65+shift)%26+65)
			if ch.islower():
				result+=chr((ord(ch)-97+shift)%26+97)
		if ch.isspace():
			result+=" "
	return result
def decrypt(text,shift):
	result=""
	for ch in text:
		if ch.isalpha():
			if ch.isupper():
				result+=chr((ord(ch)-65-shift)%26+65)
			if ch.islower():
				result+=chr((ord(ch)-97-shift)%26+97)
		if ch.isspace():
			result+=" "
	return result
text=input("Enter text:")
shift=int(input("Enter shift:"))
ch=int(input("Choose Encryption/Decryption (1/2):"))
result=""
if ch==1:
	result=encrypt(text,shift)
elif ch==2:
	result=decrypt(text,shift)
else:
	print("Invalid choice")
print(result)
