import time
import json
from concurrent.futures import ThreadPoolExecutor

def process_chunk(chunk_id):
    time.sleep(0.2)
    return {"chunk": chunk_id, "status": "processed", "anomalies_detected": 0}

def main():
    print("Starting Multi-threaded Data Pipeline on AMD Target")
    chunks = range(1, 50)
    
    start = time.time()
    with ThreadPoolExecutor(max_workers=16) as executor:
        results = list(executor.map(process_chunk, chunks))
        
    print(f"Processed {len(results)} chunks in {time.time()-start:.2f} seconds.")

if __name__ == '__main__':
    main()
