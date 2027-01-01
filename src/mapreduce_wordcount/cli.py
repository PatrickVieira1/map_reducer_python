import argparse
from pathlib import Path

from mapreduce_wordcount.wordcount import top_words, wordcount


def main():
    parser = argparse.ArgumentParser(description='Word count with MapReduce phases.')
    parser.add_argument('input', help='Text file to count')
    parser.add_argument('--top', type=int, default=20, help='How many top words to print')
    parser.add_argument('--output', help='Optional file with the full counts')
    args = parser.parse_args()

    text = Path(args.input).read_text(encoding='utf-8-sig')
    counts = wordcount(text)

    for word, count in top_words(counts, args.top):
        print(f'{word}: {count}')

    if args.output:
        lines = [f'{word}: {count}' for word, count in counts]
        Path(args.output).write_text('\n'.join(lines) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
