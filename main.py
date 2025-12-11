import threading
import time
from matrix import matrix_power
from collections import deque

lock = threading.Lock()
tasks: deque = deque()
end: bool = False

produced_outputs = []

def producer():
  global end, tasks, lock
  for size in range(2, 100):
    lock.acquire()
    tasks.append((size, size / 100, size % 5))
    lock.release()

  lock.acquire()
  end = True
  lock.release()


def consumer():
  global end, tasks, produced_outputs, lock
  elem_sum = 0
  while not end or tasks:
    lock.acquire()
    if not tasks:
      lock.release()
      continue
    size, value, power = tasks.popleft()
    lock.release()
    matrix = []
    for i in range(size):
      row = []
      for j in range(size):
        row.append(value ** (i + j))
      matrix.append(row)

    result = matrix_power(matrix, power)
    for row in result:
      elem_sum += sum(row)

  lock.acquire()
  produced_outputs.append(elem_sum)
  lock.release()

times = []
for CONSUMERS in range(1, 9):
  start = time.time()
  producer_thread = threading.Thread(target=producer)

  print(f"\nRunning with {CONSUMERS} consumers:")

  consumers = []
  for _ in range(CONSUMERS):
    consumer_thread = threading.Thread(target=consumer)
    consumers.append(consumer_thread)

  producer_thread.start()
  for consumer_thread in consumers:
    consumer_thread.start()

  producer_thread.join()
  for consumer_thread in consumers:
    consumer_thread.join()

  end_time = time.time()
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
