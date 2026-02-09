from scipy.signal import convolve
import numpy as np
import matplotlib.pyplot as plt

def generate_signal(A, h, f0, phi, duration, sample_rate):
    
    #массив t
    t = np.linspace(0, duration, int(duration * sample_rate), endpoint=False)
    
    #массив нулей длиной с t
    s = np.zeros_like(t)
    
    #суммируем
    for Ai, hi in zip(A, h):
        s += Ai * np.sin(2 * np.pi * hi * f0 * t + phi)
    
    return t, s

def svertka(sx, sy):
    
    #массив t
    t = np.linspace(0, duration, int(duration * sample_rate), endpoint=False)
    
    #массив нулей длиной с t
    s = np.zeros_like(t)
    
    #суммируем
    for Ai, hi in zip(A, h):
        s += Ai * np.sin(2 * np.pi * hi * f0 + phi)
    
    return t, s

Ax = [1, 0.4, 0.2, 0.1]
fx = 440
hx = [1, 2, 3, 4]
phix=0

Ay = [1, 0.6, 0.3, 0.15]
fy = 440
hy = [1, 2, 3, 5]
phiy=0

duration = 0.1     
sample_rate = 44100
dt=1/sample_rate

tx, sx = generate_signal(Ax, hx, fx, phix, duration, sample_rate)
ty, sy = generate_signal(Ay, hy, fy, phiy, duration, sample_rate)

# Создаём фигуру
plt.figure(figsize=(16, 16))

# Первый график
plt.subplot(3, 3, 1)  # 2 строки, 1 столбец, график №1
plt.plot(tx, sx)                     # Строим s как функцию от t
plt.title("Скрипка пициикато")        # Заголовок
plt.xlabel("Время (с)")            # Подпись оси X
plt.ylabel("Амплитуда")            # Подпись оси Y
plt.grid(True, linestyle='--', alpha=0.7)  # Сетка

plt.subplot(3, 3, 2)  # 2 строки, 1 столбец, график №1
plt.plot(ty, sy)                     # Строим s как функцию от t
plt.title("Скрипка легато")        # Заголовок
plt.xlabel("Время (с)")            # Подпись оси X
plt.ylabel("Амплитуда")            # Подпись оси Y
plt.grid(True, linestyle='--', alpha=0.7)  # Сетка

#cвёртка
s = convolve(sx, sy, mode='full')
#временная ось для результата
ts = np.arange(len(s)) * dt

plt.subplot(3, 2, 3)
plt.plot(ts, s)
plt.title("Свёртка из библиотеки")
plt.xlabel("Время (с)")
plt.ylabel("Амплитуда")            # Подпись оси Y
plt.grid(True, linestyle='--', alpha=0.7)  # Сетка

plt.show()                         # Показать окно