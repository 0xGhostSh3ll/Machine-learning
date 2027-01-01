# NumPy — Lesson 03: Array Dimensions

## 📌 Хичээлийн зорилго

Энэ хичээлээр NumPy array-ийн хэмжээс (Dimensions) гэж юу болох, 0-D, 1-D, 2-D, 3-D array хэрхэн үүсгэх талаар сурна.

Мөн `ndim`, `shape` property ашиглан array-ийн бүтцийг шалгаж сурна.

## 1. What is Dimension?

Dimension гэдэг нь array-ийн хэмжээс буюу өгөгдлийн бүтцийг илэрхийлдэг.

NumPy-д:

| Dimension | Тайлбар | Жишээ |
|---|---|---|
| 0-D | Ганц утга | `10` |
| 1-D | Нэг хэмжээст array | `[10, 20, 30]` |
| 2-D | Хоёр хэмжээст array | `[[1, 2], [3, 4]]` |
| 3-D | Гурван хэмжээст array | `[[[1, 2], [3, 4]]]` |

## 2. 0-D Array (Scalar)

0-D array нь ганц утга агуулдаг.

```python
import numpy as np

number = np.array(10)

print(number)
print(number.ndim)
```

Output:

```text
10
0
```

- `np.array(10)` — 0-D array үүсгэнэ.
- `ndim` — array-ийн dimension-ийг шалгана.

## 3. 1-D Array (One-Dimensional)

1-D array нь нэг хэмжээст array юм.

```python
import numpy as np

numbers = np.array([10, 20, 30, 40, 50])

print(numbers)
print(numbers.ndim)
```

Output:

```text
[10 20 30 40 50]
1
```

## 4. 2-D Array (Two-Dimensional)

2-D array нь мөр болон баганатай хүснэгт хэлбэрийн бүтэцтэй.

```python
import numpy as np

numbers = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print(numbers)
print(numbers.ndim)
```

Output:

```text
[[1 2 3]
 [4 5 6]]

2
```

- 2 rows
- 3 columns
- 2 dimensions

## 5. 3-D Array (Three-Dimensional)

3-D array нь олон 2-D array-г нэгтгэсэн бүтэцтэй.

```python
import numpy as np

numbers = np.array([
    [
        [1, 2, 3],
        [4, 5, 6]
    ],
    [
        [7, 8, 9],
        [10, 11, 12]
    ]
])

print(numbers)
print(numbers.ndim)
```

Output:

```text
[[[ 1  2  3]
  [ 4  5  6]]

 [[ 7  8  9]
  [10 11 12]]]

3
```

## 6. ndim Property

`ndim` нь array хэдэн dimension-тэй байгааг шалгана.

```python
import numpy as np

a = np.array(10)
b = np.array([1, 2, 3])
c = np.array([[1, 2], [3, 4]])
d = np.array([[[1, 2], [3, 4]]])

print(a.ndim)
print(b.ndim)
print(c.ndim)
print(d.ndim)
```

Output:

```text
0
1
2
3
```

## 7. shape Property

`shape` нь array-ийн хэмжээ болон бүтцийг харуулна.

```python
import numpy as np

numbers = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print(numbers.shape)
```

Output:

```text
(2, 3)
```

Тайлбар:

- `2` — rows буюу мөрийн тоо.
- `3` — columns буюу баганын тоо.

1-D array-ийн жишээ:

```python
numbers = np.array([10, 20, 30, 40])

print(numbers.shape)
```

Output:

```text
(4,)
```

Энэ нь 4 элементтэй нэг хэмжээст array гэсэн үг.

## 8. ndim vs shape

| Property | Үүрэг | Жишээ |
|---|---|---|
| `ndim` | Dimension-ийн тоог харуулна | `2` |
| `shape` | Dimension бүрийн хэмжээг харуулна | `(2, 3)` |

Жишээ:

```python
import numpy as np

numbers = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print("Dimension:", numbers.ndim)
print("Shape:", numbers.shape)
```

Output:

```text
Dimension: 2
Shape: (2, 3)
```

## 📝 Exercises

### Exercise 01 — 0-D Array

- `10` гэсэн утгатай NumPy array үүсгэ.
- Dimension-ийг хэвлэ.

### Exercise 02 — 1-D Array

Дараах утгуудтай array үүсгэ:

```python
[10, 20, 30, 40, 50]
```

Дараах зүйлсийг хэвлэ:

- Array
- Dimension
- Shape

### Exercise 03 — 2-D Array

Дараах хүснэгтийг NumPy array болго:

```text
1  2  3
4  5  6
7  8  9
```

Дараах зүйлсийг хэвлэ:

- Array
- Dimension
- Shape

### Exercise 04 — 3-D Array

Дараах өгөгдлийг ашиглан 3-D array үүсгэ:

```python
[
    [
        [1, 2],
        [3, 4]
    ],
    [
        [5, 6],
        [7, 8]
    ]
]
```

Dimension болон shape-ийг хэвлэ.

### Exercise 05 — Challenge

Дараах array-уудыг үүсгээд dimension-ийг хэвлэ:

```python
import numpy as np

a = np.array(100)
b = np.array([10, 20, 30])

c = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

d = np.array([
    [[1, 2], [3, 4]],
    [[5, 6], [7, 8]]
])
```

Хүлээгдэж буй output:

```text
a dimension: 0
b dimension: 1
c dimension: 2
d dimension: 3
```

