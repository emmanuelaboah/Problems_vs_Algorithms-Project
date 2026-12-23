# Algorithms in Python

Seven exercises from the Udacity Data Structures and Algorithms Nanodegree.

| Technique | Problems |
| --- | --- |
| Binary search | [Integer square root](Square%20Root%20of%20Integer/) · [Rotated array](Rotated%20Sorted%20Array/) |
| Partitioning and scanning | [Dutch national flag](Dutch%20National%20Flag/) · [Minimum and maximum](Unsorted%20Integer%20Array/) |
| Ordering | [Rearrange digits](Rearrange%20array%20digits/) |
| Prefix trees | [Autocomplete](Autocomplete%20with%20tries/) · [HTTP routing](HTTP%20Router/) |

## Check the boundary cases

```sh
python "Rotated Sorted Array/Rotated Sorted Array.py"
python "HTTP Router/HTTPRouter.py"
python "Unsorted Integer Array/Unsorted Integer Array.py"
```

The rotated search checks every rotation of sorted arrays of length 1 through 32 against a linear reference, plus empty input. The router checks exact matches, handler replacement and missing paths. The scan checks empty, singleton and mixed-sign inputs.
