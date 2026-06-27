import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import math

# ==================== 1. ПОЛУЧЕНИЕ ДАННЫХ ====================
print("=" * 50)
print("ЗАДАНИЕ 1: ГЕНЕРАЦИЯ ДАННЫХ")
print("=" * 50)

# Фиксируем seed для воспроизводимости результатов
np.random.seed(42)

# Генерация 1000 случайных целых чисел от -10000 до 10000
data = np.random.randint(-10000, 10001, 1000)

# Формирование объекта Series
series = pd.Series(data, name="Исходные данные")

print(f"Сгенерировано {len(series)} случайных целых чисел")
print(f"Диапазон: от -10000 до 10000")
print(f"\nПервые 10 значений:")
print(series.head(10).tolist())
print(f"\nПоследние 10 значений:")
print(series.tail(10).tolist())

# ==================== 2. РАСЧЁТ ХАРАКТЕРИСТИК ====================
print("\n" + "=" * 50)
print("ЗАДАНИЕ 2: СТАНДАРТНЫЕ ЧИСЛОВЫЕ ХАРАКТЕРИСТИКИ")
print("=" * 50)

# 2.1 Минимальное значение
min_value = series.min()
print(f"1. Минимальное значение: {min_value}")

# 2.2 Количество повторяющихся значений
duplicate_count = series.duplicated().sum()
print(f"2. Количество повторяющихся значений: {duplicate_count}")

# 2.3 Максимальное значение
max_value = series.max()
print(f"3. Максимальное значение: {max_value}")

# 2.4 Сумма чисел
sum_value = series.sum()
print(f"4. Сумма всех чисел: {sum_value}")

# 2.5 Среднеквадратическое отклонение
std_value = series.std()
print(f"5. Среднеквадратическое отклонение: {std_value:.2f}")

# Дополнительная статистика для полноты картины
print(f"\nДополнительная статистика:")
print(f"   Среднее значение: {series.mean():.2f}")
print(f"   Медиана: {series.median():.2f}")
print(f"   Диапазон значений: от {min_value} до {max_value}")

# ==================== 3. ВИЗУАЛИЗАЦИЯ ====================
print("\n" + "=" * 50)
print("ЗАДАНИЕ 3: ПОСТРОЕНИЕ ГРАФИКОВ")
print("=" * 50)

# 3.1 Линейный график
plt.figure(figsize=(14, 5))
plt.plot(series.values, color='blue', linewidth=0.7)
plt.title('Линейный график исходных данных (1000 случайных чисел)', fontsize=14)
plt.xlabel('Индекс элемента', fontsize=12)
plt.ylabel('Значение', fontsize=12)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('linear_plot.png', dpi=150)
print("✓ Линейный график сохранён как 'linear_plot.png'")
plt.close()

# 3.2 Гистограмма с округлением до сотен
# Округление по математическому правилу (до сотен)
rounded_data = [int(round(x / 100.0) * 100) for x in series]

plt.figure(figsize=(14, 6))
plt.hist(rounded_data, bins=30, color='green', edgecolor='black', alpha=0.7)
plt.title('Гистограмма распределения значений (округление до сотен)', fontsize=14)
plt.xlabel('Диапазоны значений (сотни)', fontsize=12)
plt.ylabel('Частота', fontsize=12)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('histogram.png', dpi=150)
print("✓ Гистограмма сохранена как 'histogram.png'")
plt.close()

# ==================== 4. ФОРМИРОВАНИЕ DATAFRAME ====================
print("\n" + "=" * 50)
print("ЗАДАНИЕ 4: ФОРМИРОВАНИЕ DATAFRAME")
print("=" * 50)

# Создание DataFrame с дополнительными столбцами
df = pd.DataFrame({
    'Исходные данные': series.values,
    'Сортировка по возрастанию': series.sort_values().values,
    'Сортировка по убыванию': series.sort_values(ascending=False).values
})

print("DataFrame сформирован. Размер:", df.shape)
print("\nПервые 15 строк DataFrame:")
print(df.head(15))

print("\nПоследние 15 строк DataFrame:")
print(df.tail(15))

# Сохранение DataFrame в CSV (опционально)
df.to_csv('analysis_results.csv', index=True, encoding='utf-8')
print("\n✓ DataFrame сохранён в 'analysis_results.csv'")

# ==================== 5. ВИЗУАЛИЗАЦИЯ ОТСОРТИРОВАННЫХ ДАННЫХ ====================
print("\n" + "=" * 50)
print("ЗАДАНИЕ 5: ДВА ГРАФИКА НА ОДНОМ ПОЛЕ")
print("=" * 50)

plt.figure(figsize=(14, 6))
plt.plot(df['Сортировка по возрастанию'], color='red', linewidth=1,
         label='По возрастанию', alpha=0.8)
plt.plot(df['Сортировка по убыванию'], color='blue', linewidth=1,
         label='По убыванию', alpha=0.8)
plt.title('Линейные графики отсортированных данных', fontsize=14)
plt.xlabel('Индекс в отсортированном массиве', fontsize=12)
plt.ylabel('Значение', fontsize=12)
plt.legend(loc='best', fontsize=12)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('sorted_plots.png', dpi=150)
print("✓ График с двумя линиями сохранён как 'sorted_plots.png'")
plt.close()

# ==================== ИТОГОВЫЙ ВЫВОД ====================
print("\n" + "=" * 50)
print("ВЫПОЛНЕНИЕ ЗАДАНИЯ ЗАВЕРШЕНО")
print("=" * 50)
print("\nСозданные файлы:")
print("  1. linear_plot.png - линейный график исходных данных")
print("  2. histogram.png - гистограмма (округление до сотен)")
print("  3. sorted_plots.png - два графика (возрастание/убывание)")
print("  4. analysis_results.csv - DataFrame с результатами")
print("\nВсе результаты выведены в консоль выше.")