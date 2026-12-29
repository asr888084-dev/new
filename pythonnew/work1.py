letter='''dear<|name|>,
your are selected!
<|date|>'''

print(letter.replace("<|name|>","abcd").replace("<|date|>","12 sep 2025"))

print(letter.replace("name","abcd").replace("date","12 sep 2025"))