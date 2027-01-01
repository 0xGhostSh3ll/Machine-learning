# NumPy — Lesson 04: Array Indexing

## 📌 Хичээлийн зорилго

Энэ хичээлээр NumPy array доторх тодорхой элементүүдэд `index` ашиглан хандах, тэдгээрийн утгыг өөрчлөх талаар сурна.

## 1. What is Indexing?

Index гэдэг нь array доторх элементийн байрлалыг заадаг дугаар юм.

Python болон NumPy-д index `0`-ээс эхэлдэг.

```python
import numpy as np

numbers = np.array([10, 20, 30, 40, 50])

print(numbers[0])
print(numbers[1])
print(numbers[2])
```

Output:

```text
10
20
30
```

Index болон Value:

| Index | Value |
|---|---|
| 0 | 10 |
| 1 | 20 |
| 2 | 30 |
| 3 | 40 |
| 4 | 50 |

## 2. 1-D Array Indexing

Нэг хэмжээст array-аас элемент авахдаа:

```python
array[index]
```

гэсэн хэлбэр ашиглана.

Example:

```python
import numpy as np

arr = np.array([100, 200, 300, 400, 500])

print(arr[0])
print(arr[2])
print(arr[4])
```

Output:

```text
100
300
500
```

## 3. Negative Indexing

Negative Indexing нь array-ийн төгсгөлөөс эхлэн элемент авах боломж олгодог.

```python
import numpy as np

arr = np.array([10, 20, 30, 40, 50])

print(arr[-1])
print(arr[-2])
print(arr[-3])
```

Output:

```text
50
40
30
```

Index:

| Positive Index | Negative Index | Value |
|---|---|---|
| 0 | -5 | 10 |
| 1 | -4 | 20 |
| 2 | -3 | 30 |
| 3 | -2 | 40 |
| 4 | -1 | 50 |

## 4. 2-D Array Indexing

2-D array нь rows болон columns гэсэн бүтэцтэй.

Элемент авахдаа:

```python
array[row_index, column_index]
```

гэж бичнэ.

Example:

```python
import numpy as np

arr = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print(arr[0, 0])
print(arr[0, 1])
print(arr[1, 2])
print(arr[2, 1])
```

Output:

```text
10
20
60
80
```

Тайлбар:

- Эхний index нь мөрийг заана.
- Хоёр дахь index нь баганыг заана.

## 5. 3-D Array Indexing

3-D array-аас элемент авахдаа гурван index ашиглана.

```python
array[index_1, index_2, index_3]
```

Example:

```python
import numpy as np

arr = np.array([
    [
        [1, 2, 3],
        [4, 5, 6]
    ],
    [
        [7, 8, 9],
        [10, 11, 12]
    ]
])

print(arr[0, 0, 0])
print(arr[0, 1, 2])
print(arr[1, 0, 1])
print(arr[1, 1, 2])
```

Output:

```text
1
6
8
12
```

Тайлбар:

- Эхний index — аль 2-D array-г сонгох.
- Хоёр дахь index — мөрийг сонгох.
- Гурав дахь index — баганыг сонгох.

## 6. Changing Array Elements

Index ашиглан array доторх элементийн утгыг өөрчилж болно.

### 1-D Array

```python
import numpy as np

arr = np.array([10, 20, 30, 40, 50])

arr[0] = 100

print(arr)
```

Output:

```text
[100  20  30  40  50]
```

### 2-D Array

```python
import numpy as np

arr = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

arr[1, 2] = 999

print(arr)
```

Output:

```text
[[ 10  20  30]
 [ 40  50 999]]
```

## 7. Important Concepts

| Concept | Description |
|---|---|
| `arr[0]` | Эхний элемент авах |
| `arr[-1]` | Сүүлийн элемент авах |
| `arr[1, 2]` | 2-D array-аас элемент авах |
| `arr[1, 0, 1]` | 3-D array-аас элемент авах |
| `arr[0] = 100` | Элементийн утга өөрчлөх |

## 📝 Exercises

### Exercise 01 — 1-D Indexing

Дараах array-г үүсгэ:

```python
arr = np.array([15, 25, 35, 45, 55, 65])
```

Даалгавар:

1. Эхний элементийг хэвлэх.
2. Гурав дахь элементийг хэвлэх.
3. Сүүлийн элементийг хэвлэх.
4. Сүүлийн хоёр дахь элементийг хэвлэх.

### Exercise 02 — Negative Indexing

```python
arr = np.array([100, 200, 300, 400, 500, 600])
```

Дараах index-үүдийн утгыг хэвлэ:

1. `arr[-1]`
2. `arr[-2]`
3. `arr[-4]`
4. `arr[-6]`

### Exercise 03 — 2-D Indexing

```python
arr = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])
```

Дараах утгуудыг index ашиглан хэвлэ:

1. `10`
2. `50`
3. `90`
4. `60`

### Exercise 04 — 3-D Indexing

```python
arr = np.array([
    [
        [1, 2, 3],
        [4, 5, 6]
    ],
    [
        [7, 8, 9],
        [10, 11, 12]
    ]
])
```

Дараах утгуудыг index ашиглан хэвлэ:

1. `3`
2. `5`
3. `8`
4. `12`

### Exercise 05 — Array Modification

```python
arr = np.array([10, 20, 30, 40, 50])
```

Даалгавар:

1. Эхний элементийг `100` болго.
2. Гурав дахь элементийг `300` болго.
3. Сүүлийн элементийг `500` болго.
4. Эцсийн array-г хэвлэ.

### Exercise 06 — Challenge

```python
arr = np.array([
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12]
])
```

Даалгавар:

1. `6` гэсэн утгыг хэвлэ.
2. `12` гэсэн утгыг хэвлэ.
3. `1` гэсэн утгыг `100` болго.
4. `11` гэсэн утгыг `999` болго.
5. Эцсийн array-г хэвлэ.


