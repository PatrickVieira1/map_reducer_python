# map-reducer-python

Word count implemented with the three MapReduce phases written out explicitly: mapper, partitioner, reducer. No framework, just Python, so each phase is visible.

Built for the MapReduce Modelling course assignment (June 2024) with Debora de Oliveira Lima, Leonardo J F de Abreu Junior and Bruno Leonardo Santos Menezes. The input is Nietzsche's Beyond Good and Evil, 65,692 words.

![MapReduce flow](assets/mapreduce-flow.svg)

## How it works

- Mapper turns text into (word, 1) pairs.
- Partitioner groups pairs by word: (word, [1, 1, ...]).
- Reducer sums each list: (word, total).

Top words in the book:

```
the: 3657
of: 2811
and: 2542
to: 1870
a: 1262
```

## Structure

```
src/mapreduce_wordcount/
    wordcount.py   mapper, partitioner, reducer, top_words
    cli.py         command line entry point
data/
    beyond-good-and-evil.txt
tests/
    test_wordcount.py
assets/
    mapreduce-flow.svg
```

## Design choices

- Pure functions per phase, each testable alone. That is the point of the exercise: in Spark or Hadoop these run on different machines, here they are three functions with the same contracts.
- The partitioner uses a defaultdict instead of manual key checks. Same output, less noise.
- Counting is case sensitive and keeps punctuation attached to words, matching the original assignment. Normalizing would change the counts and hide what the phases do.

## Environment setup

Only Python 3.10+ needed, no runtime dependencies.

```bash
python3 --version
make install
make test
make run
```

Or directly:

```bash
python -m mapreduce_wordcount.cli data/beyond-good-and-evil.txt --top 20
python -m mapreduce_wordcount.cli your-file.txt --output counts.txt
```
