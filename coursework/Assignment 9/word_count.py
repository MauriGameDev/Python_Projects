"""Read a text file and count each distinct whitespace-separated word."""


def main():
    filename = input('Enter the name of the input file: ').strip()

    try:
        with open(filename, 'r', encoding='utf-8') as input_file:
            words = input_file.read().split()
    except FileNotFoundError:
        print('The file was not found.')
        return
    except (OSError, UnicodeError):
        print('The file could not be read as a text file.')
        return

    # A set keeps just one copy of each word.
    unique_words = set(words)
    word_counts = {}
    for word in unique_words:
        word_counts[word] = 0

    for word in words:
        word_counts[word] += 1

    print('\nWord                     Occurrences')
    print('------------------------------------')
    for word in sorted(word_counts):
        print(f'{word:25} {word_counts[word]}')


if __name__ == '__main__':
    main()
