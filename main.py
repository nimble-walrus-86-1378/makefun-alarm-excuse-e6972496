import os
text = "I rang at seven, seven-oh-five, and seven-ten—at some point, loyalty becomes enabling."
print(text)
os.makedirs('/output', exist_ok=True)
open('/output/entry.txt', 'w').write(text)





