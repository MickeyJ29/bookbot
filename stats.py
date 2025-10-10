
def get_num_words(filepath): 
	#Split the text file by spaces and put into a list where each word is an item 
	#count the number of items in the created list 
	"""Reads a text file and returns its contents as a string""" 
	with open(filepath, "r", encoding="utf-8") as f: 
		textFile = f.read()
		wordList = textFile.split()
		return len(wordList)

def get_char_counts(filepath):
		with open(filepath, "r", encoding="utf-8") as f: 
			textFile = f.read()
			counts = {}
			for char in textFile.lower():
				if char not in counts:
					counts[char] = 1
				else:
					counts[char]+= 1
			return counts

def sort_on(items):
	return items["num"]

def sort_dictionary (dictionary):
	sorted_items = sorted(dictionary.items(), key=lambda item: item[1], reverse=True)
	return(sorted_items)


