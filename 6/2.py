import multiprocessing
import random

def generate_random_text():
    chars = 'abcdefghijklmnopqrstuvwxyz0123456789 '
    length = random.randint(10, 50)
    return ''.join(random.choice(chars) for _ in range(length))

def worker_process(process_id, lock):
    for i in range(3):  
        text = generate_random_text()
        
        with lock: 
            with open('output.txt', 'a', encoding='utf-8') as f:
                f.write(f"Процесс {process_id}: {text}\n")

def main():
    lock = multiprocessing.Lock()
    processes = []
    
    open('output.txt', 'w').close()
    
    for i in range(5):
        p = multiprocessing.Process(target=worker_process, args=(i+1, lock))
        processes.append(p)
        p.start()
    
    for p in processes:
        p.join()
    
    print("Готово! Результат в файле 'output.txt'")

if __name__ == "__main__":
    main()