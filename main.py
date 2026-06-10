import time
import random
import sys
from hll_core import HyperLogLog

def demo():

    N_UNIQUE = 1_000_000  # Діапазон ID
    N_TOTAL = 3_000_000   # Всього завантажень (з повторами)
    
    hll = HyperLogLog(p=16) 
    exact_set = set()       
    
    print(f"Початок аналізу: {N_TOTAL} подій...")
    
    start_time = time.time()
    for i in range(N_TOTAL):
        user_id = f"user_{random.randint(1, N_UNIQUE)}"
        hll.add(user_id)
        exact_set.add(user_id)
        
        if i % 5_000_000 == 0 and i > 0: print(f"Оброблено {i} записів...")
    
    hll_res = hll.count()
    exact_res = len(exact_set)
    end_time = time.time()
    
    rel_error = (abs(hll_res - exact_res) / exact_res) * 100
    abs_diff = abs(hll_res - exact_res)
    
    print("\n" + "="*40)
    print(f"РЕЗУЛЬТАТИ ТЕСТУВАННЯ")
    print("-" * 40)
    print(f"Реальна кількість унікальних: {exact_res}")
    print(f"Оцінка HyperLogLog:           {hll_res}")
    print(f"Абсолютна різниця:            {abs_diff} чол.")
    print(f"Відносна похибка:             {rel_error:.4f}%")
    print(f"Час виконання:                {end_time - start_time:.2f} сек")
    print("-" * 40)
    
    print(f"Витрати пам'яті Set:          ~{sys.getsizeof(exact_set)/1024/1024:.2f} MB")
    print(f"Витрати пам'яті HLL:          ~{sys.getsizeof(hll.registers)/1024:.2f} KB")
    print(f"Економія пам'яті в:            {int(sys.getsizeof(exact_set) / sys.getsizeof(hll.registers))} разів")
    print("="*40)

if __name__ == "__main__":
    demo()