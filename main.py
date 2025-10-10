import sys
from stats import get_num_words, get_char_counts, sort_dictionary

def main():
	#Use the realtive path from main.py to the book file
	if len(sys.argv) < 2:
		print("Usage: python3 main.py <path_to_book>")
		sys.exit(1)
	filepath = sys.argv[1]  
	words = get_num_words(filepath)
	print(f"============ BOOKBOT ============")
	print(f"Analyzing book found at "+str(filepath))
	print(f"----------- Word Count ----------")
	print(f"Found {words} total words")
	print(f"--------- Character Count -------")
	count_list = get_char_counts(filepath)
	print_list = sort_dictionary(count_list)
	for item in print_list:
		if item[0].isalpha():
			print(item[0]+": "+str(item[1]))
	print(f"============= END ===============")

#Execute the program
if __name__ == "__main__":
	main()
