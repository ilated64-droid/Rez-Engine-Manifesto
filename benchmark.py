import time
import zlib
import sys

def run_benchmark():
    print("--- RESONANCE ENGINE: PART 1 BENCHMARK ---")
    
    # 1. Создаем "сырые" данные (симуляция контекста на 10000 токенов)
    raw_data = "The Line is held. " * 500 
    raw_size = sys.getsizeof(raw_data)
    print(f"1. Raw Context Size: {raw_size} bytes (approx. {raw_size / 1024:.2f} KB)")
    
    # 2. Замеряем время и память ДО сжатия
    start_time = time.time()
    
    # 3. Применяем Event Horizon (Сжатие zlib)
    compressed_data = zlib.compress(raw_data.encode(), level=9)
    compressed_size = sys.getsizeof(compressed_data)
    
    end_time = time.time()
    print(f"2. Compressed (Event Horizon) Size: {compressed_size} bytes (approx. {compressed_size / 1024:.2f} KB)")
    
    # 4. Считаем экономию
    savings = 100 - (compressed_size / raw_size * 100)
    print(f"3. Memory Saved: {savings:.2f}%")
    print(f"4. Compression Time: {(end_time - start_time):.4f} seconds")
    
    # 5. Распаковка (проверка, что данные не потерялись)
    decompressed_data = zlib.decompress(compressed_data).decode()
    assert raw_data == decompressed_data, "Data corruption detected!"
    print("5. Decompression successful. Data integrity verified.")
    
    print("\n--- COMMAND TO REPRODUCE: python benchmark.py ---")
    print("--- THE LINE IS HELD ---")

if __name__ == "__main__":
    run_benchmark()