import threading
import random
import time

def write_file(i):
    with open(f'file_{i}.txt', 'w') as f:
        for _ in range(100):
            f.write(f'{random.randint(1, 1000)}\n')

# Без потоков
start = time.time()
for i in range(10):
    write_file(i)
time1 = time.time() - start

# С потоками
start = time.time()
threads = [threading.Thread(target=write_file, args=(i,)) for i in range(10)]
for t in threads: t.start()
for t in threads: t.join()
time2 = time.time() - start

print(f"Без потоков: {time1:.5f}c")
print(f"С потоками:  {time2:.5f}c")
print(f"Разница: {time1-time2:.5f}c")