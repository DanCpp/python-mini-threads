import threading
import time
from matrix import matrix_power
from collections import deque

lock: threading.Lock = threading.Lock()
output_lock: threading.Lock = threading.Lock()
tasks: deque[tuple[int, float, int]] = deque()
end: bool = False
size: int = 20
MOD: int = 10**9 + 7

produced_outputs: list[float] = []

def producer():
  global end, tasks, lock
  for task in range(500):
    with lock:
      tasks.append((size, 5, task % 4 + 1))
      tasks.append((size, 5, task % 4 + 1))
      tasks.append((size, 5, task % 4 + 1))
      tasks.append((size, 5, task % 4 + 1))

  with lock:
    end = True


def consumer():
  global end, tasks, produced_outputs, lock, output_lock
  elem_sum: float = 0
  while True:
    with lock:
      if end and not tasks:
        break
      if not tasks:
        continue
      size: int
      value: float
      power: int
      size, value, power = tasks.popleft()

    matrix: list[list[float]] = []
    for i in range(size):
      row: list[float] = []
      for j in range(size):
        row.append(value ** (i + j))
      matrix.append(row)

    result: list[list[float]] = matrix_power(matrix, power)
    for row in result:
      elem_sum += sum(row) % MOD

  with output_lock:
    produced_outputs.append(elem_sum)


times: list[float] = []
for CONSUMERS in range(1, 10):
  producer_thread: threading.Thread = threading.Thread(target=producer)

  print(f"\nRunning with {CONSUMERS} consumers:")

  consumers: list[threading.Thread] = []
  for _ in range(CONSUMERS):
    consumer_thread: threading.Thread = threading.Thread(target=consumer)
    consumers.append(consumer_thread)

  start: float = time.time()
  with lock:
    producer_thread.start()
    for consumer_thread in consumers:
      consumer_thread.start()

  producer_thread.join()
  for consumer_thread in consumers:
    consumer_thread.join()

  end_time: float = time.time()
  times.append(end_time - start)
  print(f"Total time taken: {end_time - start} seconds")
  print(f"Sum of all elements in produced matrices: {sum(produced_outputs)}")


  print("--------------------------------------------------")
  print("clear all")
  tasks.clear()
  produced_outputs.clear()
  end = False
  print("--------------------------------------------------")


print("\nThe best time was with ", times.index(min(times)) + 1, " consumers.")
print("Time: ", min(times), " seconds.")
