# Lesson 01 — Introduction to NumPy

## 1. NumPy гэж юу вэ?

**NumPy (Numerical Python)** нь Python хэл дээр тоон өгөгдөлтэй хурдан, үр ашигтай ажиллахад зориулагдсан library юм.

NumPy-г дараах зүйлсэд ашигладаг:

- Тоон өгөгдөл боловсруулах
- Математик тооцоолол хийх
- Олон хэмжээст массив (Array) үүсгэх
- Matrix болон Vector дээр ажиллах
- Machine Learning-ийн өгөгдөл боловсруулах

## 2. NumPy суулгах

Terminal дээр дараах командыг ажиллуулна:

```bash
python3 -m pip install numpy
```

Суулгасан эсэхийг шалгах:

```python
import numpy

print(numpy.__version__)
```

## 3. NumPy-г коддоо оруулах

Ихэнхдээ NumPy-г `np` гэсэн богино нэрээр ашигладаг.

```python
import numpy as np
```

- `import` — Library-г коддоо оруулна.
- `numpy` — Ашиглах library-ийн нэр.
- `as np` — NumPy-г `np` гэсэн товчилсон нэрээр ашиглана.

## 4. NumPy Array үүсгэх

NumPy дээр өгөгдөл хадгалахад `array` ашигладаг.

```python
import numpy as np

numbers = np.array([10, 20, 30, 40, 50])

print(numbers)
```

Үр дүн:

```text
[10 20 30 40 50]
```

`np.array()` нь Python List-ийг NumPy Array болгон хувиргана.

## 5. Python List ба NumPy Array-ийн ялгаа

### Python List

```python
numbers = [10, 20, 30]

print(numbers * 2)
```

Үр дүн:

```text
[10, 20, 30, 10, 20, 30]
```

Python List дээр `* 2` хийхэд жагсаалтыг хоёр удаа давтана.

### NumPy Array

```python
import numpy as np

numbers = np.array([10, 20, 30])

print(numbers * 2)
```

Үр дүн:

```text
[20 40 60]
```

NumPy Array дээр `* 2` хийхэд элемент бүрийг 2-оор үржүүлнэ.

**Гол ялгаа:**

- Python List — Өгөгдөл хадгалах, жагсаалттай ажиллахад ашиглана.
- NumPy Array — Тоон өгөгдөл дээр математик үйлдэл хийхэд тохиромжтой.

## 6. NumPy-ийн давуу тал

1. Олон тоон өгөгдөлтэй хурдан ажиллана.
2. Математик үйлдлүүдийг хялбар гүйцэтгэнэ.
3. Vector болон Matrix тооцоолол хийнэ.
4. Machine Learning-д өргөн ашиглагддаг.
5. Pandas, Scikit-learn зэрэг library-тай хамтран ажиллана.

## 7. Дасгал ажил

### Дасгал 1

NumPy-г коддоо импортолж, хувилбарыг нь хэвлэ.

### Дасгал 2

Дараах Python List-ийг NumPy Array болго.

```python
numbers = [10, 20, 30, 40, 50]
```

### Дасгал 3

Дараах Array-ийн элемент бүрийг 3-аар үржүүл.

```python
numbers = np.array([5, 10, 15, 20])
```

### Дасгал 4

Python List болон NumPy Array-ийн ялгааг туршиж үз.

```python
numbers = [10, 20, 30]

print(numbers * 3)
```

Дараа нь:

```python
numbers = np.array([10, 20, 30])

print(numbers * 3)
```

Хоёр үр дүнгийн ялгааг тайлбарла.



