# Lesson 02 — Creating NumPy Arrays

## 📌 Хичээлийн зорилго

Энэ хичээлээр NumPy ашиглан Array үүсгэх янз бүрийн аргуудыг сурна.

## 1. `np.array()`

Python List-ээс NumPy Array үүсгэнэ.

```python
import numpy as np

numbers = np.array([10, 20, 30, 40, 50])

print(numbers)
```

**Output:**
```text
[10 20 30 40 50]
```

## 2. `np.zeros()`

Бүх элемент нь 0 байх Array үүсгэнэ.

```python
numbers = np.zeros(5)

print(numbers)
```

**Output:**
```text
[0. 0. 0. 0. 0.]
```

Бүхэл тоогоор үүсгэх:

```python
numbers = np.zeros(5, dtype=int)

print(numbers)
```

## 3. `np.ones()`

Бүх элемент нь 1 байх Array үүсгэнэ.

```python
numbers = np.ones(5)

print(numbers)
```

**Output:**
```text
[1. 1. 1. 1. 1.]
```

Бүхэл тоогоор үүсгэх:

```python
numbers = np.ones(5, dtype=int)
```

## 4. `np.arange()`

Тодорхой эхлэл, төгсгөл болон алхмын хэмжээгээр Array үүсгэнэ.

**Syntax:**

```python
np.arange(start, stop, step)
```

Жишээ:

```python
numbers = np.arange(1, 10, 2)

print(numbers)
```

**Output:**
```text
[1 3 5 7 9]
```

- `start` — Эхлэх утга.
- `stop` — Дуусах хязгаар (энэ утга Array-д орохгүй).
- `step` — Алхамын хэмжээ.

## 5. `np.linspace()`

Эхлэл болон төгсгөлийн утгын хооронд тэнцүү зайтай тоонууд үүсгэнэ.

**Syntax:**

```python
np.linspace(start, stop, num)
```

Жишээ:

```python
numbers = np.linspace(0, 10, 5)

print(numbers)
```

**Output:**
```text
[ 0.   2.5  5.   7.5 10. ]
```

- `start` — Эхлэх утга.
- `stop` — Төгсгөлийн утга.
- `num` — Үүсгэх элементийн тоо.

## 6. `dtype`

Array-ийн өгөгдлийн төрлийг тодорхойлно.

Жишээ:

```python
numbers = np.array([1, 2, 3, 4], dtype=float)

print(numbers)
```

**Output:**
```text
[1. 2. 3. 4.]
```

Түгээмэл өгөгдлийн төрлүүд:

| Data type | Тайлбар |
|---|---|
| `int` | Бүхэл тоо |
| `float` | Бутархай тоо |
| `str` | Текст |
| `bool` | True / False |

## 7. `np.arange()` ба `np.linspace()` ялгаа

| Function | Үүрэг |
|---|---|
| `np.arange()` | Алхамын хэмжээгээр тоо үүсгэнэ |
| `np.linspace()` | Нийт элементийн тоогоор тоо үүсгэнэ |

## 8. Дасгал ажил

### Exercise 01
`np.zeros()` ашиглан 10 ширхэг 0 агуулсан Array үүсгэ.

### Exercise 02
`np.ones()` ашиглан 7 ширхэг 1 агуулсан Array үүсгэ.

### Exercise 03
`np.arange()` ашиглан 5-аас 50 хүртэлх сондгой тоонуудыг хэвлэ.

### Exercise 04
`np.linspace()` ашиглан 0-ээс 100 хүртэл нийт 11 тоо үүсгэ.

### Exercise 05
`np.array()` ашиглан дараах тоонуудыг Array болгоод бүх элементийг `float` төрөлд хувирга.

```python
[10, 20, 30, 40, 50]
```

## 9. Сурсан зүйлс

- `np.array()`
- `np.zeros()`
- `np.ones()`
- `np.arange()`
- `np.linspace()`
- `dtype`
- NumPy Array үүсгэх үндсэн аргууд

