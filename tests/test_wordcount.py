from mapreduce_wordcount.wordcount import mapper, partitioner, reducer, top_words, wordcount


def test_mapper_emits_word_one_pairs():
    assert mapper('big data big') == [('big', 1), ('data', 1), ('big', 1)]


def test_partitioner_groups_by_word():
    assert dict(partitioner([('big', 1), ('data', 1), ('big', 1)])) == {
        'big': [1, 1],
        'data': [1],
    }


def test_reducer_sums_counts():
    assert reducer([('big', [1, 1]), ('data', [1])]) == [('big', 2), ('data', 1)]


def test_wordcount_end_to_end():
    assert dict(wordcount('a b a c b a')) == {'a': 3, 'b': 2, 'c': 1}


def test_top_words_sorted_descending():
    assert top_words([('a', 1), ('b', 5), ('c', 3)], limit=2) == [('b', 5), ('c', 3)]
