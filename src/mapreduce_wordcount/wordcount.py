from collections import defaultdict


def mapper(text):
    return [(word, 1) for word in text.split()]


def partitioner(mapped):
    grouped = defaultdict(list)
    for word, count in mapped:
        grouped[word].append(count)
    return list(grouped.items())


def reducer(partitioned):
    return [(word, sum(counts)) for word, counts in partitioned]


def wordcount(text):
    return reducer(partitioner(mapper(text)))


def top_words(counts, limit=20):
    return sorted(counts, key=lambda item: item[1], reverse=True)[:limit]
